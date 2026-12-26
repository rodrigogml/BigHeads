<?php

declare(strict_types=1);

namespace BigHeads\Executor;

use BigHeads\Executor\Contract\Contracts;
use BigHeads\Executor\Exception\BigHeadsError;
use BigHeads\Executor\Exception\SessionError;
use BigHeads\Executor\Execution\JsonData;
use BigHeads\Executor\Execution\Options;
use stdClass;

/** Registro privado de uma pausa. Inclui caminhos, instruções e dados da conversa. */
final readonly class ExecutionContinuation
{
    private string $messageJson;
    private string $historyJson;

    public function __construct(
        public string $executionId,
        public string $callId,
        public ?string $sessionId,
        public string $specialistId,
        public int $specialistVersion,
        public string $specialistDirectory,
        public ExecutionRequest $request,
        public string $status,
        public string $summary,
        string|stdClass|array|null $messageToCreator = null,
        array $history = [],
    ) {
        if (is_array($messageToCreator)) {
            $messageToCreator = (object) $messageToCreator;
        }
        $validMessage = is_string($messageToCreator) && preg_match('/\S/u', $messageToCreator)
            || $messageToCreator instanceof stdClass && property_exists($messageToCreator, 'version')
            && is_array($messageToCreator->blocks ?? null) && array_is_list($messageToCreator->blocks)
            && count($messageToCreator->blocks) > 0;
        if (!match ($status) {
            'needs_creator' => $validMessage,
            'continue' => $messageToCreator === null,
            default => false,
        }) {
            throw new SessionError('Mensagem incompatível com o estado de retomada.');
        }
        if ($specialistVersion < 1 || !array_is_list($history)) {
            throw new SessionError('Registro de retomada incompleto.');
        }
        foreach ($history as $turn) {
            if (!$turn instanceof stdClass && !(is_array($turn) && !array_is_list($turn))) {
                throw new SessionError('Cada turno do histórico exige um objeto.');
            }
        }
        try {
            foreach ([$executionId, $callId, $specialistId, $specialistDirectory, $summary, $sessionId ?? '-'] as $field) {
                Options::text($field, 'continuação');
            }
            $this->messageJson = JsonData::snapshot($messageToCreator);
            $this->historyJson = JsonData::snapshot($history);
        } catch (BigHeadsError|\JsonException|\InvalidArgumentException) {
            throw new SessionError('Dados de retomada inválidos.');
        }
    }

    public function messageToCreator(): string|stdClass|null
    {
        return JsonData::copy($this->messageJson);
    }

    public function history(): array
    {
        return JsonData::copy($this->historyJson);
    }

    public function toArray(): array
    {
        return [
            'version' => 1, 'execution_id' => $this->executionId, 'call_id' => $this->callId,
            'session_id' => $this->sessionId, 'specialist_id' => $this->specialistId,
            'specialist_version' => $this->specialistVersion, 'specialist_directory' => $this->specialistDirectory,
            'request' => $this->request->toArray(), 'status' => $this->status, 'summary' => $this->summary,
            'message_to_creator' => $this->messageToCreator(), 'history' => $this->history(),
        ];
    }

    public function toJson(): string
    {
        return JsonData::encode($this->toArray());
    }

    public static function fromJson(string $json): self
    {
        try {
            $record = Contracts::decode($json);
        } catch (\InvalidArgumentException) {
            throw new SessionError('JSON de retomada inválido.');
        }
        if (!$record instanceof stdClass || !($record->request ?? null) instanceof stdClass
            || (isset($record->request->inputs) && !$record->request->inputs instanceof stdClass)) {
            throw new SessionError('Estrutura do registro de retomada inválida.');
        }
        return self::fromArray((array) $record);
    }

    public static function fromArray(array $record): self
    {
        if (($record['version'] ?? null) !== 1 || !isset($record['request'])) {
            throw new SessionError('Versão ou solicitação inválida no registro de retomada.');
        }
        unset($record['version']);
        try {
            $record['request'] = ExecutionRequest::fromArray((array) $record['request']);
            return new self(...JsonData::arguments($record, [
                'execution_id', 'call_id', 'session_id', 'specialist_id', 'specialist_version',
                'specialist_directory', 'request', 'status', 'summary', 'message_to_creator', 'history',
            ]));
        } catch (\InvalidArgumentException|BigHeadsError|\TypeError) {
            throw new SessionError('Registro de retomada incompleto ou inválido.');
        }
    }

    public function __debugInfo(): array
    {
        return ['executionId' => $this->executionId, 'callId' => $this->callId, 'status' => $this->status];
    }
}
