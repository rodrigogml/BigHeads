<?php

declare(strict_types=1);

namespace BigHeads\Executor;

use BigHeads\Executor\Exception\ConfigurationError;
use BigHeads\Executor\Execution\Options;

/** Padrões do ambiente de confiança. O registro de retomada não contém esta configuração. */
final readonly class ExecutorConfig
{
    public array $catalogPaths;
    public ?string $temporaryDirectory;

    public function __construct(
        array $catalogPaths = [],
        public string $executable = 'codex',
        public ?string $model = null,
        public ?string $reasoningEffort = null,
        public string $sandbox = 'read-only',
        public float $timeoutSeconds = 1800,
        ?string $temporaryDirectory = null,
        public bool $structuredOutput = true,
        public array $supportedBlockTypes = ['text'],
        public array $developerInstructions = [],
        public array $environment = [],
        public array $mcpServers = [],
        public bool $keepTemporaryFiles = false,
        public bool $skipGitRepoCheck = false,
    ) {
        Options::settings($model, $reasoningEffort, $timeoutSeconds);
        Options::text($executable, 'executable');
        Options::strings($supportedBlockTypes, 'supportedBlockTypes');
        Options::strings($developerInstructions, 'developerInstructions');
        if (!in_array($sandbox, ['read-only', 'workspace-write'], true)) {
            throw new ConfigurationError('sandbox deve ser read-only ou workspace-write.');
        }
        $this->catalogPaths = Options::paths($catalogPaths);
        $this->temporaryDirectory = $temporaryDirectory === null ? null : Options::path($temporaryDirectory);
        foreach ($environment as $name => $value) {
            if (!is_string($name) || $name === '' || strpbrk($name, "=\0") !== false
                || !is_string($value) || str_contains($value, "\0")) {
                throw new ConfigurationError('Nome ou valor de ambiente inválido.');
            }
        }
        foreach ($mcpServers as $name => $server) {
            if (!is_string($name) || $name === '' || !is_array($server) || ($server && array_is_list($server))) {
                throw new ConfigurationError('Cada servidor MCP exige um nome e uma configuração.');
            }
            self::checkServer($server);
        }
    }

    private static function checkServer(array $values, int $depth = 0): void
    {
        if ($depth > 512) {
            throw new ConfigurationError('Aninhamento excessivo na configuração MCP.');
        }
        foreach ($values as $value) {
            if (is_array($value)) {
                self::checkServer($value, $depth + 1);
            } elseif (!is_scalar($value) || (is_float($value) && !is_finite($value))) {
                throw new ConfigurationError('A configuração MCP admite apenas arrays e escalares finitos.');
            }
        }
    }

    public function __debugInfo(): array
    {
        return ['sandbox' => $this->sandbox, 'structuredOutput' => $this->structuredOutput, 'model' => $this->model];
    }
}
