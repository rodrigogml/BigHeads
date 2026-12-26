<?php

declare(strict_types=1);

namespace BigHeads\Executor\Execution;

use BigHeads\Executor\Contract\Contracts;
use BigHeads\Executor\Exception\ConfigurationError;
use BigHeads\Executor\Exception\InputValidationError;
use BigHeads\Executor\Exception\SessionMismatchError;
use BigHeads\Executor\Exception\SessionNotFoundError;
use BigHeads\Executor\ExecutionContinuation;
use BigHeads\Executor\ExecutionRequest;
use BigHeads\Executor\ExecutorConfig;
use BigHeads\Executor\PreparedCall;
use BigHeads\Executor\Specialist;
use BigHeads\Executor\SpecialistCatalog;
use BigHeads\Executor\Work;

/** @internal Prepara tanto a primeira chamada quanto o próximo turno de uma pausa. */
final readonly class CallBuilder
{
    private const PAIR = ['message_to_creator', 'creator_response'];

    public function __construct(
        private ExecutorConfig $config,
        private SpecialistCatalog $catalog,
        private object $owner,
    ) {
    }

    public function build(
        ExecutionRequest $request,
        ?ExecutionContinuation $state = null,
        ?string $creatorResponse = null,
        bool $reconstruct = false,
        bool $recovery = false,
        array $attachments = [],
    ): PreparedCall {
        $specialist = $request->specialistId !== null
            ? $this->catalog->getSpecialist($request->specialistId)
            : $this->catalog->loadDirectory($request->specialistPath);
        if ($state && ($state->specialistId !== $specialist->id
            || $state->specialistVersion !== $specialist->version
            || $state->specialistDirectory !== $specialist->directory)) {
            throw new SessionMismatchError('O pacote original do especialista mudou desde a pausa.');
        }
        $work = $specialist->getWork($request->workId);
        $acceptsPair = !array_diff(self::PAIR, array_keys((array) ($work->inputSchema->properties ?? [])));
        $structured = $request->structuredOutput ?? $this->config->structuredOutput;
        $schema = null;
        $blocks = [];
        if ($structured) {
            [$schema, $blocks] = Contracts::effectiveSchema(
                $specialist->outputSchema, $this->config->supportedBlockTypes, $request->allowedBlockTypes,
            );
        } elseif ($state || $request->allowedBlockTypes !== null) {
            throw new ConfigurationError('Retomada e seleção de blocos exigem saída estruturada.');
        }

        $history = $prior = [];
        $session = null;
        if ($state === null) {
            $inputs = (array) $request->inputs();
            $pair = array_intersect_key($inputs, array_flip(self::PAIR));
            if ($pair && !($recovery && count($pair) === 2 && $acceptsPair)) {
                throw new InputValidationError('Use a retomada para responder a uma pergunta.');
            }
            $prompt = self::prompt($request, $work);
            if ($pair) {
                $prior[] = (object) $pair;
                $request = ExecutionRequest::fromArray(array_replace($request->toArray(), [
                    'inputs' => (object) array_diff_key($inputs, $pair),
                ]));
            }
            $attachments = $request->attachments;
        } else {
            $pair = self::answer($state, $creatorResponse);
            $prior = [...$state->history(), (object) ([
                'status' => $state->status, 'summary' => $state->summary,
            ] + $pair)];
            if ($reconstruct) {
                if ($pair && $request->inputs() !== null && !$acceptsPair) {
                    throw new InputValidationError('O trabalho exige a sessão original para responder ao criador.');
                }
                $prompt = self::prompt($request, $work, $pair);
                $history = $pair ? $state->history() : $prior;
            } else {
                $session = $state->sessionId
                    ?? throw new SessionNotFoundError('Sessão ausente. Solicite reconstrução explícita.');
                $prompt = $creatorResponse ?? 'Continue a execução a partir do ponto informado no último resumo.';
            }

            // Na sessão original só as imagens novas voltam ao transporte.
            $attachments = Options::paths($attachments, $request->workingDirectory);
            $request = ExecutionRequest::fromArray(array_replace($request->toArray(), [
                'attachments' => [...$request->attachments, ...$attachments],
            ]));
            if ($reconstruct) {
                $attachments = $request->attachments;
            }
        }
        foreach ([$request->workingDirectory, ...$request->additionalDirectories] as $path) {
            if (!is_dir($path)) {
                throw new ConfigurationError("Diretório inacessível: $path");
            }
        }
        foreach ($attachments as $path) {
            if (!is_file($path)) {
                throw new ConfigurationError("Anexo inacessível: $path");
            }
        }
        return new PreparedCall(
            $this->owner, $this->config, $specialist, $work, $request,
            $state?->executionId, $session, $attachments, $blocks,
            $this->instructions($request, $specialist, $work, $structured, $blocks),
            $prompt, $history, $prior, $schema,
        );
    }

    private static function answer(ExecutionContinuation $state, ?string $answer): array
    {
        if ($state->status === 'continue') {
            if ($answer !== null) {
                throw new InputValidationError('continue não espera resposta do criador.');
            }
            return [];
        }
        if ($answer === null || str_contains($answer, "\0") || preg_match('/\S/u', $answer) !== 1) {
            throw new InputValidationError('needs_creator exige uma resposta em UTF-8.');
        }
        return ['message_to_creator' => $state->messageToCreator(), 'creator_response' => $answer];
    }

    private static function prompt(ExecutionRequest $request, Work $work, array $pair = []): string
    {
        if ($request->prompt !== null) {
            return $request->prompt . ($pair ? "\n\nRetomada do trabalho:\n" . JsonData::encode($pair) : '');
        }
        $inputs = (object) array_replace((array) $request->inputs(), $pair);
        Contracts::validateInputs($work->inputSchema, $inputs);
        return JsonData::encode($inputs);
    }

    private function instructions(
        ExecutionRequest $request,
        Specialist $specialist,
        Work $work,
        bool $structured,
        array $blocks,
    ): string {
        $lines = [
            ...$this->config->developerInstructions, ...$request->developerInstructions,
            $specialist->instructions, "Execute o trabalho `{$work->id}`. {$work->description}",
            "Resolva referências do especialista a partir de `{$specialist->directory}`.",
            "Diretório de trabalho do consumidor: `{$request->workingDirectory}`.",
        ];
        foreach ($this->config->catalogPaths as $path) {
            $root = realpath($path);
            if ($root && basename($root) === 'catalog'
                && str_starts_with($specialist->directory, $root . DIRECTORY_SEPARATOR)) {
                $lines[] = 'A raiz do BigHeads fica em `' . dirname($root) . '`.';
                break;
            }
        }
        if ($structured) {
            $lines[] = 'Entregue o JSON final conforme o schema de saída desta chamada.';
            $lines[] = 'Outcomes deste trabalho: ' . implode(', ', array_keys($work->outcomes)) . '.';
            $lines[] = 'Variáveis de saída deste trabalho: '
                . ($work->outputs ? implode(', ', array_keys($work->outputs)) : 'nenhuma') . '.';
            if ($blocks) {
                $lines[] = 'Blocos disponíveis em message_to_creator: ' . implode(', ', $blocks) . '.';
            }
        } else {
            $lines[] = 'Responda em linguagem natural conforme as instruções do trabalho.';
        }
        return implode("\n\n", $lines);
    }
}
