<?php

declare(strict_types=1);

namespace BigHeads\Executor\Tests;

use BigHeads\Executor\BackendResult;
use BigHeads\Executor\BigHeadsExecutor;
use BigHeads\Executor\Exception\ConfigurationError;
use BigHeads\Executor\Exception\ExecutionCancelledError;
use BigHeads\Executor\Exception\ExecutionError;
use BigHeads\Executor\Exception\InputValidationError;
use BigHeads\Executor\Exception\OutputValidationError;
use BigHeads\Executor\Exception\SessionMismatchError;
use BigHeads\Executor\Exception\SessionNotFoundError;
use BigHeads\Executor\ExecutionBackend;
use BigHeads\Executor\ExecutionContinuation;
use BigHeads\Executor\ExecutionEvent;
use BigHeads\Executor\ExecutionRequest;
use BigHeads\Executor\ExecutorConfig;
use BigHeads\Executor\PreparedCall;
use BigHeads\Executor\SpecialistCatalog;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;

final class ExecutorTest extends TestCase
{
    private const ROOT = __DIR__ . '/../..';
    private const ID = 'tlf-sdd-1-discovery-briefing';
    private const WORK = 'discovery-briefing';
    private const INPUTS = ['project_root' => '.', 'request' => 'Organizar o atendimento na loja.'];
    private const PAUSE = '{"result":{"status":"needs_creator","message_to_creator":"Qual canal?"},"summary":"Pausa."}';
    private const MORE = '{"result":{"status":"continue"},"summary":"Em análise."}';
    private const DONE = '{"result":{"status":"completed","outcome":"briefing_saved","outputs":'
        . '{"briefing_path":"docs-tlf/discovery/20260401-briefing.md","dimensions_covered":8,'
        . '"open_item_count":0,"curation_file_created":false}},"summary":"Pronto."}';

    private BigHeadsExecutor $executor;
    private ExecutionBackend $backend;

    protected function setUp(): void
    {
        $this->backend = new class implements ExecutionBackend {
            public array $calls = [];
            public array $responses = [];

            public function run(
                PreparedCall $call,
                ExecutorConfig $config,
                ?callable $onEvent = null,
                ?callable $isCancelled = null,
            ): BackendResult {
                $this->calls[] = $call;
                $raw = array_shift($this->responses);
                return $raw instanceof BackendResult ? $raw : new BackendResult($raw, 'original', usage: ['tokens' => 9]);
            }
        };
        $this->executor = new BigHeadsExecutor(new ExecutorConfig(
            catalogPaths: [self::ROOT . '/catalog'], supportedBlockTypes: ['text', 'question'],
            model: 'modelo', reasoningEffort: 'low', developerInstructions: ['Converse em português.'],
            environment: ['TOKEN' => 'segredo'],
        ), $this->backend);
    }

    private function request(array $options = []): ExecutionRequest
    {
        return new ExecutionRequest(...($options + [
            'specialistId' => self::ID, 'workId' => self::WORK,
            'inputs' => self::INPUTS, 'workingDirectory' => self::ROOT,
        ]));
    }

    public function testSharedDiscoveryContract(): void
    {
        $data = json_decode(file_get_contents(self::ROOT . '/compatibility-tests/discovery.json'), flags: JSON_THROW_ON_ERROR);
        $call = $this->executor->prepare(new ExecutionRequest(
            workId: $data->work_id, specialistId: $data->specialist_id, inputs: $data->inputs,
        ));
        self::assertSame($data->specialist_version, $call->specialistVersion);
        foreach ($data->cases as $case) {
            try {
                $actual = $call->validate($case->raw_response)->result->status;
            } catch (OutputValidationError) {
                $actual = 'OutputValidationError';
            }
            self::assertSame($case->expected, $actual, $case->id);
        }
        self::assertSame([], $this->backend->calls);
    }

    public function testPreparedCallIsIndependentOfCatalogAndCaller(): void
    {
        $call = $this->executor->prepare($this->request([
            'model' => 'outro', 'timeoutSeconds' => 8, 'developerInstructions' => ['Uma pergunta por vez.'],
        ]));
        self::assertSame('outro', $call->model);
        self::assertSame('low', $call->reasoningEffort);
        self::assertSame(8.0, $call->timeoutSeconds);
        self::assertSame([], $call->allowedBlockTypes);
        self::assertSame(self::INPUTS, json_decode($call->prompt, true));
        self::assertStringContainsString('Converse em português.', $call->developerInstructions);
        self::assertStringContainsString('Uma pergunta por vez.', $call->developerInstructions);
        self::assertStringNotContainsString(self::INPUTS['request'], $call->developerInstructions);
        self::assertStringContainsString('A raiz do BigHeads', $call->developerInstructions);
        $call->inputSchema()->required = [];
        $call->outputSchema()->type = 'null';
        self::assertSame(['project_root'], $call->inputSchema()->required);
        self::assertSame('completed', $call->validate(self::DONE)->result->status);
        $this->expectException(ConfigurationError::class);
        (new BigHeadsExecutor($this->executor->config, $this->backend))->execute($call);
    }

    public function testPromptAndInputsWithBothOutputModesAndExplicitDirectory(): void
    {
        $directory = $this->executor->catalog->getSpecialist(self::ID)->directory;
        foreach ([false, true] as $structured) {
            foreach ([false, true] as $prompt) {
                $call = $this->executor->prepare($this->request([
                    'specialistId' => null, 'specialistPath' => $directory,
                    'inputs' => $prompt ? null : self::INPUTS, 'prompt' => $prompt ? 'Olá!' : null,
                    'structuredOutput' => $structured,
                ]));
                self::assertSame($structured, $call->outputSchema() !== null);
                self::assertSame($prompt ? 'Olá!' : self::INPUTS, $prompt ? $call->prompt : json_decode($call->prompt, true));
                $this->backend->responses[] = self::PAUSE;
                $result = $this->executor->execute($call);
                self::assertSame($structured ? 'needs_creator' : null, $result->status);
                self::assertSame($structured, $result->continuation !== null);
                if (!$structured) {
                    self::assertSame(self::PAUSE, $result->response);
                }
            }
        }
        $free = $this->executor->prepare($this->request(['structuredOutput' => false]));
        $this->expectException(OutputValidationError::class);
        $free->validate("\xff");
    }

    public function testRestoreInNewExecutorThenContinueAndFinish(): void
    {
        $this->backend->responses = [self::PAUSE, self::MORE, self::DONE];
        $first = $this->executor->execute($this->request());
        self::assertSame(self::PAUSE, $first->rawResponse);
        self::assertSame(['tokens' => 9], $first->usage);
        self::assertGreaterThanOrEqual(0, $first->durationSeconds);
        self::assertSame('UTC', $first->startedAt->getTimezone()->getName());
        $snapshot = $first->continuation->toJson();
        self::assertStringNotContainsString('segredo', $snapshot);
        $restored = ExecutionContinuation::fromJson($snapshot);
        $next = new BigHeadsExecutor($this->executor->config, $this->backend);
        $second = $next->resume($restored, 'Telefone.');
        self::assertSame('Telefone.', $this->backend->calls[1]->prompt);
        self::assertSame('original', $this->backend->calls[1]->sessionId);
        self::assertSame([], $this->backend->calls[1]->history());
        self::assertSame($first->executionId, $second->executionId);
        self::assertNotSame($first->callId, $second->callId);
        self::assertSame('continue', $second->status);
        $third = $next->resume($second->continuation, reconstruct: true);
        $finalCall = $this->backend->calls[2];
        self::assertSame(self::INPUTS, json_decode($finalCall->prompt, true));
        self::assertSame('Telefone.', $finalCall->history()[0]->creator_response);
        self::assertSame('continue', $finalCall->history()[1]->status);
        self::assertSame('briefing_saved', $third->outcome);
        self::assertSame(8, $third->outputs->dimensions_covered);
        self::assertNull($third->continuation);
    }

    public function testReconstructionIncludesOriginalInputsAndAllImages(): void
    {
        $image = $this->executor->catalog->getSpecialist(self::ID)->profilePath;
        $this->backend->responses = [self::PAUSE, self::PAUSE];
        $first = $this->executor->execute($this->request(['attachments' => [$image]]));
        $second = $this->executor->resume($first->continuation, 'Telefone.');
        self::assertSame([], $this->backend->calls[1]->attachments);
        $lost = ExecutionContinuation::fromArray(['session_id' => null] + $second->continuation->toArray());
        $call = $this->executor->prepareResume($lost, 'E-mail.', reconstruct: true, attachments: [$image]);
        self::assertSame([$image, $image], $call->attachments);
        self::assertNull($call->sessionId);
        self::assertSame(self::INPUTS + [
            'message_to_creator' => 'Qual canal?', 'creator_response' => 'E-mail.',
        ], json_decode($call->prompt, true));
        self::assertSame('Telefone.', $call->history()[0]->creator_response);
        $this->expectException(SessionNotFoundError::class);
        $this->executor->resume($lost, 'E-mail.');
    }

    public function testPromptReconstructionAndExplicitImportOfPair(): void
    {
        $this->backend->responses = [self::PAUSE];
        $state = $this->executor->execute($this->request(['inputs' => null, 'prompt' => 'Uma loja.']))->continuation;
        $call = $this->executor->prepareResume($state, 'Telefone.', reconstruct: true);
        foreach (['Uma loja.', 'Qual canal?', 'Telefone.'] as $content) {
            self::assertStringContainsString($content, $call->prompt);
        }
        $pair = ['message_to_creator' => 'Qual canal?', 'creator_response' => 'Telefone.'];
        $import = $this->executor->prepare($this->request(['inputs' => self::INPUTS + $pair]), recovery: true);
        self::assertSame(self::INPUTS + $pair, json_decode($import->prompt, true));
        self::assertSame(self::INPUTS, (array) $import->request->inputs());
        self::assertSame($pair, (array) $import->priorTurns()[0]);
    }

    public function testSessionOnlyWorkCannotReconstructQuestion(): void
    {
        $this->backend->responses = [self::PAUSE];
        $state = $this->executor->execute($this->request([
            'specialistId' => 'tlf-sdd-10-implementation-execute-task', 'workId' => 'implementation-execute-task',
            'inputs' => ['project_root' => '.', 'task_id' => '1.2'],
        ]))->continuation;
        self::assertSame('Sim.', $this->executor->prepareResume($state, 'Sim.')->prompt);
        $this->expectException(InputValidationError::class);
        $this->executor->prepareResume($state, 'Sim.', reconstruct: true);
    }

    public function testRestrictedChannelPreservesPreviousQuestionAndInput(): void
    {
        $package = $this->executor->catalog->getSpecialist(self::ID);
        $variants = [];
        foreach (['text', 'question', 'html'] as $kind) {
            $variants[] = ['type' => 'object', 'additionalProperties' => false, 'required' => ['type', 'body'],
                'properties' => ['type' => ['const' => $kind], 'body' => ['type' => 'string']]];
        }
        $schema = json_decode(json_encode([
            'type' => 'object', 'additionalProperties' => false, 'required' => ['version', 'blocks'],
            'properties' => ['version' => ['const' => 1], 'blocks' => ['type' => 'array', 'items' => ['anyOf' => $variants]]],
        ]));
        foreach ($package->outputSchema->properties->result->anyOf as $variant) {
            if (isset($variant->properties->message_to_creator)) {
                $variant->properties->message_to_creator = $schema;
            }
        }
        $package->getWork(self::WORK)->inputSchema->properties->message_to_creator = $schema;
        $catalog = $this->createStub(SpecialistCatalog::class);
        $catalog->method('getSpecialist')->willReturn($package);
        $executor = new BigHeadsExecutor($this->executor->config, $this->backend, $catalog);
        $this->backend->responses = [
            '{"result":{"status":"needs_creator","message_to_creator":{"version":1,"blocks":'
                . '[{"type":"question","body":"Qual canal?"}]}},"summary":"Pausa."}', self::MORE,
        ];
        $first = $executor->execute($this->request());
        $first->messageToCreator->blocks = [];
        $restored = ExecutionContinuation::fromJson($first->continuation->toJson());
        $next = $executor->prepareResume($restored, 'Telefone.', true, ['text', 'html']);
        self::assertSame(['text', 'question'], $this->backend->calls[0]->allowedBlockTypes);
        self::assertSame(['text'], $next->allowedBlockTypes);
        self::assertSame('question', json_decode($next->prompt)->message_to_creator->blocks[0]->type);
        self::assertCount(3, $next->inputSchema()->properties->message_to_creator->properties->blocks->items->anyOf);
        $second = $executor->execute($next);
        self::assertSame(['text'], $executor->prepareResume($second->continuation)->allowedBlockTypes);
        $this->expectException(OutputValidationError::class);
        $next->validate($first->rawResponse);
    }

    public static function invalidCalls(): iterable
    {
        yield 'diretório' => [['additionalDirectories' => ['ausente']], false, ConfigurationError::class];
        yield 'anexo' => [['attachments' => ['ausente.png']], false, ConfigurationError::class];
        yield 'modo livre' => [['structuredOutput' => false, 'allowedBlockTypes' => ['text']], false, ConfigurationError::class];
        yield 'schema de entrada' => [['inputs' => []], false, InputValidationError::class];
        $pair = ['message_to_creator' => 'Qual?', 'creator_response' => 'Sim.'];
        yield 'dupla sem importação' => [['inputs' => self::INPUTS + $pair], false, InputValidationError::class];
        yield 'importação órfã' => [['inputs' => self::INPUTS + ['creator_response' => 'Sim.']], true, InputValidationError::class];
    }

    #[DataProvider('invalidCalls')]
    public function testRefuseInvalidCallBeforeTransport(array $options, bool $recovery, string $error): void
    {
        $this->expectException($error);
        $this->executor->prepare($this->request($options), $recovery);
    }

    public function testDifferentSessionOrVersionMustStop(): void
    {
        $this->backend->responses = [self::PAUSE, new BackendResult(self::MORE, 'outra')];
        $state = $this->executor->execute($this->request())->continuation;
        $changed = ExecutionContinuation::fromArray(['specialist_version' => 99] + $state->toArray());
        try {
            $this->executor->resume($changed, 'Telefone.');
            self::fail('A versão mudou.');
        } catch (SessionMismatchError) {
            self::assertCount(1, $this->backend->calls);
        }
        $this->expectException(SessionMismatchError::class);
        $this->executor->resume($state, 'Telefone.');
    }

    public static function invalidAnswers(): iterable
    {
        yield [self::MORE, 'Resposta indevida'];
        yield [self::PAUSE, null];
        yield [self::PAUSE, '  '];
        yield [self::PAUSE, "\0"];
        yield [self::PAUSE, "\xff"];
    }

    #[DataProvider('invalidAnswers')]
    public function testInvalidAnswer(string $raw, ?string $answer): void
    {
        $this->backend->responses = [$raw];
        $state = $this->executor->execute($this->request())->continuation;
        $this->expectException(InputValidationError::class);
        $this->executor->resume($state, $answer);
    }

    public function testDomainFailureAndTechnicalErrorsHaveDistinctEvents(): void
    {
        $this->backend->responses = [
            '{"result":{"status":"failed","reason":"Sem autorização."},"summary":"Fim."}',
            new BackendResult('', exitCode: 1), 'inválido',
        ];
        $events = [];
        $listener = static function (ExecutionEvent $event) use (&$events): void {
            $events[] = $event->type;
        };
        $failure = $this->executor->execute($this->request(), $listener);
        self::assertSame('Sem autorização.', $failure->reason);
        self::assertSame(['call.prepared', 'call.completed'], $events);
        foreach ([ExecutionError::class, OutputValidationError::class, ExecutionCancelledError::class] as $expected) {
            try {
                $this->executor->execute($this->request(), $listener, fn() => $expected === ExecutionCancelledError::class);
                self::fail('A chamada deveria falhar.');
            } catch (ExecutionError|OutputValidationError $error) {
                self::assertInstanceOf($expected, $error);
                self::assertSame('call.failed', end($events));
            }
        }
        self::assertCount(3, $this->backend->calls);
    }
}
