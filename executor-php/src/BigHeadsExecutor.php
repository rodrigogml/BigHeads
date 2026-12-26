<?php

declare(strict_types=1);

namespace BigHeads\Executor;

use BigHeads\Executor\Exception\ConfigurationError;
use BigHeads\Executor\Exception\ExecutionCancelledError;
use BigHeads\Executor\Exception\ExecutionError;
use BigHeads\Executor\Exception\SessionMismatchError;
use BigHeads\Executor\Execution\CallBuilder;
use DateTimeImmutable;
use DateTimeZone;

/** Executa um turno por vez. A aplicação escolhe quando e como responder a uma pausa. */
final readonly class BigHeadsExecutor
{
    public SpecialistCatalog $catalog;
    private ExecutionBackend $backend;
    private CallBuilder $builder;
    private object $owner;

    public function __construct(
        public ExecutorConfig $config,
        ?ExecutionBackend $backend = null,
        ?SpecialistCatalog $catalog = null,
    ) {
        $this->catalog = $catalog ?? new SpecialistCatalog($config->catalogPaths);
        $this->backend = $backend ?? new CodexCli();
        $this->owner = new \stdClass();
        $this->builder = new CallBuilder($config, $this->catalog, $this->owner);
    }

    /** Use recovery apenas para importar uma pergunta e uma resposta externas em inputs. */
    public function prepare(ExecutionRequest $request, bool $recovery = false): PreparedCall
    {
        return $this->builder->build($request, recovery: $recovery);
    }

    public function prepareResume(
        ExecutionContinuation $continuation,
        ?string $creatorResponse = null,
        bool $reconstruct = false,
        ?array $allowedBlockTypes = null,
        array $attachments = [],
    ): PreparedCall {
        $request = $continuation->request;
        if ($allowedBlockTypes !== null) {
            $request = ExecutionRequest::fromArray(array_replace(
                $request->toArray(), ['allowed_block_types' => $allowedBlockTypes],
            ));
        }
        return $this->builder->build(
            $request, $continuation, $creatorResponse, $reconstruct, attachments: $attachments,
        );
    }

    public function resume(
        ExecutionContinuation $continuation,
        ?string $creatorResponse = null,
        bool $reconstruct = false,
        ?array $allowedBlockTypes = null,
        array $attachments = [],
        ?callable $onEvent = null,
        ?callable $isCancelled = null,
    ): ExecutionResult {
        $call = $this->prepareResume(
            $continuation, $creatorResponse, $reconstruct, $allowedBlockTypes, $attachments,
        );
        return $this->execute($call, $onEvent, $isCancelled);
    }

    /**
     * @param null|callable(ExecutionEvent):void $onEvent
     * @param null|callable():bool $isCancelled
     * @throws ConfigurationError Se o plano pertencer a outra instância.
     * @throws ExecutionError Se o transporte não entregar uma resposta confiável.
     * @throws Exception\OutputValidationError Se a resposta violar o contrato efetivo da chamada.
     */
    public function execute(
        ExecutionRequest|PreparedCall $call,
        ?callable $onEvent = null,
        ?callable $isCancelled = null,
    ): ExecutionResult {
        if ($call instanceof ExecutionRequest) {
            $call = $this->prepare($call);
        }
        if (!$call->belongsTo($this->owner)) {
            throw new ConfigurationError('Use o executor que preparou a chamada.');
        }
        if ($onEvent !== null) {
            $onEvent(new ExecutionEvent('call.prepared', $call->callId, ['execution_id' => $call->executionId]));
        }
        $utc = new DateTimeZone('UTC');
        $started = new DateTimeImmutable('now', $utc);
        $start = hrtime(true);
        try {
            if ($isCancelled !== null && $isCancelled()) {
                throw new ExecutionCancelledError('Chamada cancelada antes da execução.');
            }
            $raw = $this->backend->run($call, $this->config, $onEvent, $isCancelled);
            if ($raw->exitCode !== 0) {
                throw new ExecutionError("O transporte encerrou com código {$raw->exitCode}.");
            }
            if ($call->sessionId !== null && $raw->sessionId !== $call->sessionId) {
                throw new SessionMismatchError('O transporte não confirmou a sessão esperada.');
            }
            $response = $call->validate($raw->rawResponse);
            $result = new ExecutionResult(
                $call, $raw, $response, $started, new DateTimeImmutable('now', $utc), (hrtime(true) - $start) / 1e9,
            );
        } catch (\Throwable $error) {
            if ($onEvent !== null) {
                $onEvent(new ExecutionEvent('call.failed', $call->callId, [
                    'error' => (new \ReflectionClass($error))->getShortName(),
                ]));
            }
            throw $error;
        }
        if ($onEvent !== null) {
            $onEvent(new ExecutionEvent('call.completed', $call->callId, ['status' => $result->status]));
        }
        return $result;
    }
}
