<?php

declare(strict_types=1);

namespace BigHeads\Executor;

/** Evento de acompanhamento. A resposta final é validada separadamente. */
final readonly class ExecutionEvent
{
    public function __construct(
        public string $type,
        public string $callId,
        public array $data = [],
    ) {
    }
}
