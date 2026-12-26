<?php

declare(strict_types=1);

namespace BigHeads\Executor;

use stdClass;

/** Contrato de um trabalho, com resultados e variáveis indexados pelo identificador. */
final readonly class Work
{
    /**
     * @param array<string, string> $outcomes
     * @param array<string, string> $outputs
     */
    public function __construct(
        public string $id,
        public string $category,
        public string $description,
        public string $startupPrompt,
        public stdClass $inputSchema,
        public array $outcomes,
        public array $outputs,
    ) {
    }

    public function __debugInfo(): array
    {
        return ['id' => $this->id, 'category' => $this->category, 'description' => $this->description];
    }
}
