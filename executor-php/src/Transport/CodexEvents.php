<?php

declare(strict_types=1);

namespace BigHeads\Executor\Transport;

use BigHeads\Executor\Exception\ExecutionError;
use BigHeads\Executor\Exception\SessionMismatchError;
use BigHeads\Executor\Exception\SessionNotFoundError;
use BigHeads\Executor\ExecutionEvent;
use BigHeads\Executor\PreparedCall;

/** @internal Converte o fluxo JSONL em notificações, mantendo a resposta final separada. */
final class CodexEvents
{
    public const SESSION = '/^[0-9a-f]{8}-(?:[0-9a-f]{4}-){3}[0-9a-f]{12}$/D';
    private const TOOLS = ['command_execution', 'mcp_tool_call', 'file_change', 'web_search'];

    private readonly ?\Closure $onEvent;
    private ?string $sessionId = null;
    private ?array $usage = null;
    private bool $failed = false;
    private bool $missingSession = false;

    public function __construct(private readonly PreparedCall $call, ?callable $onEvent)
    {
        $this->onEvent = $onEvent === null ? null : $onEvent(...);
    }

    public function sessionId(): ?string
    {
        return $this->sessionId;
    }

    public function usage(): ?array
    {
        return $this->usage;
    }

    public function emit(string $type, array $data): void
    {
        if ($this->onEvent !== null) {
            ($this->onEvent)(new ExecutionEvent($type, $this->call->callId, $data));
        }
    }

    public function accept(string $line): void
    {
        $event = json_decode($line);
        $type = $event->type ?? null;
        if ($type === 'thread.started') {
            $id = $event->thread_id ?? null;
            $expected = $this->call->sessionId ?? $this->sessionId;
            if (!is_string($id) || !preg_match(self::SESSION, $id) || ($expected !== null && $id !== $expected)) {
                throw new SessionMismatchError('O Codex retornou uma sessão inválida ou diferente da esperada.');
            }
            if ($this->sessionId === null) {
                $this->sessionId = $id;
                $this->emit($expected === null ? 'session.started' : 'session.resumed', ['session_id' => $id]);
            }
        } elseif ($type === 'error' || $type === 'turn.failed') {
            // Durante uma reconexão, o CLI pode enviar erros transitórios e concluir normalmente.
            $this->failed = $this->failed || $type === 'turn.failed';
            $error = $event->error ?? $event;
            $message = is_string($error) ? $error : ($error->message ?? '');
            if (is_string($message) && self::missing($message)) {
                $this->missingSession = true;
            }
        } elseif ($type === 'turn.completed' && is_object($event->usage ?? null)) {
            $this->usage = (array) $event->usage;
            $this->emit('usage.updated', $this->usage);
        } elseif (($type === 'item.started' || $type === 'item.completed') && is_object($event->item ?? null)) {
            $item = (array) $event->item;
            $kind = $item['type'] ?? null;
            if (in_array($kind, self::TOOLS, true)) {
                $this->emit($type === 'item.started' ? 'tool.started' : 'tool.completed', $item);
            } elseif ($type === 'item.completed' && $kind === 'agent_message') {
                $this->emit('agent.message', $item);
            }
        }
    }

    private static function missing(string $text): bool
    {
        return preg_match('/session not found|thread not found|no saved session found/i', $text) === 1;
    }

    public function confirm(int $exitCode, string $stderrTail): void
    {
        if ($exitCode !== 0 || $this->failed) {
            if ($this->call->sessionId !== null && ($this->missingSession || self::missing($stderrTail))) {
                throw new SessionNotFoundError('A sessão solicitada não foi encontrada.');
            }
            throw new ExecutionError("O Codex informou falha na execução (código $exitCode).");
        }
        if ($this->call->sessionId !== null && $this->sessionId === null) {
            throw new SessionMismatchError('A sessão retomada não foi confirmada pelo Codex.');
        }
    }
}
