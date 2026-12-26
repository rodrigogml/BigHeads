<?php

declare(strict_types=1);

namespace BigHeads\Executor;

use BigHeads\Executor\Exception\WorkNotFoundError;
use stdClass;

/** Retrato de uma leitura do pacote. A imagem de perfil pode faltar em catálogos antigos. */
final readonly class Specialist
{
    /** @param array<string, Work> $works */
    public function __construct(
        public string $id,
        public string $name,
        public string $description,
        public int $version,
        public string $directory,
        public string $profilePath,
        public string $instructions,
        public stdClass $outputSchema,
        public array $works,
    ) {
    }

    /** @throws WorkNotFoundError Se o trabalho não estiver declarado neste pacote. */
    public function getWork(string $id): Work
    {
        return $this->works[$id] ?? throw new WorkNotFoundError("Trabalho {$id} não encontrado em {$this->id}.");
    }

    public function __debugInfo(): array
    {
        return ['id' => $this->id, 'name' => $this->name, 'version' => $this->version, 'works' => array_keys($this->works)];
    }
}
