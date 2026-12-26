<?php

declare(strict_types=1);

namespace BigHeads\Executor;

/** Retorno bruto do transporte, antes da validação do contrato pelo executor. */
final readonly class BackendResult
{
    public function __construct(
        public string $rawResponse,
        public ?string $sessionId = null,
        public int $exitCode = 0,
        public ?array $usage = null,
        public ?string $temporaryDirectory = null,
    ) {
    }
}
