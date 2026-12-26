<?php

declare(strict_types=1);

namespace BigHeads\Executor;

use DateTimeImmutable;
use stdClass;

/** Resultado de um único turno. Uma falha declarada pelo especialista é uma resposta válida. */
final readonly class ExecutionResult
{
    public string $executionId;
    public string $callId;
    public ?string $sessionId;
    public ?string $model;
    public ?string $reasoningEffort;
    public ?array $usage;
    public int $exitCode;
    public string $rawResponse;
    public ?string $temporaryDirectory;
    public ?ExecutionContinuation $continuation;
    public ?string $status;
    public ?string $summary;
    public ?string $outcome;
    public ?stdClass $outputs;
    public string|stdClass|null $messageToCreator;
    public ?string $reason;

    /** @internal A continuação conserva a pergunta original independentemente da apresentação. */
    public function __construct(
        PreparedCall $call,
        BackendResult $raw,
        public stdClass|string $response,
        public DateTimeImmutable $startedAt,
        public DateTimeImmutable $finishedAt,
        public float $durationSeconds,
    ) {
        $this->executionId = $call->executionId;
        $this->callId = $call->callId;
        $this->model = $call->model;
        $this->reasoningEffort = $call->reasoningEffort;
        $this->sessionId = $raw->sessionId;
        $this->usage = $raw->usage;
        $this->exitCode = $raw->exitCode;
        $this->rawResponse = $raw->rawResponse;
        $this->temporaryDirectory = $raw->temporaryDirectory;
        $this->status = $response->result->status ?? null;
        $this->summary = $response->summary ?? null;
        $this->messageToCreator = $response->result->message_to_creator ?? null;
        $this->reason = $response->result->reason ?? null;
        $this->outcome = $response->result->outcome ?? null;
        $this->outputs = $response->result->outputs ?? null;
        $this->continuation = in_array($this->status, ['continue', 'needs_creator'], true)
            ? new ExecutionContinuation(
                $this->executionId, $this->callId, $this->sessionId, $call->specialistId,
                $call->specialistVersion, $call->specialistDirectory, $call->request,
                $this->status, $this->summary, $this->messageToCreator, $call->priorTurns(),
            )
            : null;
    }

    public function __debugInfo(): array
    {
        return ['executionId' => $this->executionId, 'callId' => $this->callId, 'status' => $this->status];
    }
}
