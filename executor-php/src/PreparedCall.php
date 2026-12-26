<?php

declare(strict_types=1);

namespace BigHeads\Executor;

use BigHeads\Executor\Contract\Contracts;
use BigHeads\Executor\Exception\OutputValidationError;
use BigHeads\Executor\Execution\JsonData;
use stdClass;

/** Um plano preparado não depende de releitura do catálogo. Os schemas são entregues por cópia. */
final readonly class PreparedCall
{
    public string $executionId;
    public string $callId;
    public string $specialistId;
    public string $specialistName;
    public string $specialistDirectory;
    public int $specialistVersion;
    public string $workId;
    public string $workingDirectory;
    public array $additionalDirectories;
    public ?string $model;
    public ?string $reasoningEffort;
    public float $timeoutSeconds;
    private string $inputJson;
    private ?string $outputJson;
    private string $historyJson;
    private string $priorJson;
    private array $outcomes;
    private array $outputs;

    /** @internal Emitido pelo executor que verificou a solicitação. */
    public function __construct(
        private object $owner,
        ExecutorConfig $config,
        Specialist $specialist,
        Work $work,
        public ExecutionRequest $request,
        ?string $executionId,
        public ?string $sessionId,
        public array $attachments,
        public array $allowedBlockTypes,
        public string $developerInstructions,
        public string $prompt,
        array $history,
        array $priorTurns,
        ?stdClass $outputSchema,
    ) {
        $this->executionId = $executionId ?? self::uuid();
        $this->callId = self::uuid();
        $this->specialistId = $specialist->id;
        $this->specialistName = $specialist->name;
        $this->specialistDirectory = $specialist->directory;
        $this->specialistVersion = $specialist->version;
        $this->workId = $work->id;
        $this->workingDirectory = $request->workingDirectory;
        $this->additionalDirectories = $request->additionalDirectories;
        $this->model = $request->model ?? $config->model;
        $this->reasoningEffort = $request->reasoningEffort ?? $config->reasoningEffort;
        $this->timeoutSeconds = $request->timeoutSeconds ?? $config->timeoutSeconds;
        $this->outcomes = array_map('strval', array_keys($work->outcomes));
        $this->outputs = array_map('strval', array_keys($work->outputs));
        $this->inputJson = JsonData::encode($work->inputSchema);
        $this->outputJson = $outputSchema === null ? null : JsonData::encode($outputSchema);
        $this->historyJson = JsonData::encode($history);
        $this->priorJson = JsonData::encode($priorTurns);
    }

    private static function uuid(): string
    {
        $bytes = random_bytes(16);
        $bytes[6] = chr((ord($bytes[6]) & 0x0f) | 0x40);
        $bytes[8] = chr((ord($bytes[8]) & 0x3f) | 0x80);
        return vsprintf('%s%s-%s-%s-%s-%s%s%s', str_split(bin2hex($bytes), 4));
    }

    public function belongsTo(object $owner): bool
    {
        return $this->owner === $owner;
    }

    public function history(): array
    {
        return JsonData::copy($this->historyJson);
    }

    /** @internal Inclui o turno que está sendo respondido na sessão original. */
    public function priorTurns(): array
    {
        return JsonData::copy($this->priorJson);
    }

    public function inputSchema(): stdClass
    {
        return JsonData::copy($this->inputJson);
    }

    public function outputSchema(): ?stdClass
    {
        return $this->outputJson === null ? null : JsonData::copy($this->outputJson);
    }

    /** @throws OutputValidationError Se a resposta não atender ao contrato efetivo desta chamada. */
    public function validate(string $rawResponse): string|stdClass
    {
        $schema = $this->outputSchema();
        if ($schema !== null) {
            return Contracts::validateOutput($schema, $rawResponse, $this->outcomes, $this->outputs);
        }
        if (preg_match('/\S/u', $rawResponse) !== 1) {
            throw new OutputValidationError('Resposta textual vazia ou inválida.');
        }
        return $rawResponse;
    }

    public function __debugInfo(): array
    {
        return ['callId' => $this->callId, 'specialistId' => $this->specialistId, 'workId' => $this->workId];
    }
}
