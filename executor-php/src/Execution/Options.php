<?php

declare(strict_types=1);

namespace BigHeads\Executor\Execution;

use BigHeads\Executor\Exception\ConfigurationError;

/** @internal Restrições comuns à configuração e às opções de cada chamada. */
final class Options
{
    public static function text(string $text, string $field): string
    {
        if (str_contains($text, "\0") || preg_match('/\S/u', $text) !== 1) {
            throw new ConfigurationError("$field exige texto UTF-8 não vazio.");
        }
        return $text;
    }

    public static function strings(array $items, string $field): void
    {
        if (!array_is_list($items)) {
            throw new ConfigurationError("$field exige uma lista.");
        }
        foreach ($items as $item) {
            if (!is_string($item)) {
                throw new ConfigurationError("$field exige uma lista de textos.");
            }
            self::text($item, $field);
        }
    }

    public static function settings(?string $model, ?string $effort, ?float $timeout): void
    {
        if ($model !== null) {
            self::text($model, 'model');
        }
        if ($effort !== null) {
            self::text($effort, 'reasoningEffort');
        }
        if ($timeout !== null && (!is_finite($timeout) || $timeout <= 0)) {
            throw new ConfigurationError('timeoutSeconds deve ser positivo e finito.');
        }
    }

    /** Só resolve links para diretórios de trabalho e anexos. O catálogo inspeciona os vínculos originais. */
    public static function path(string $path, ?string $base = null, bool $resolve = false): string
    {
        self::text($path, 'path');
        $windows = DIRECTORY_SEPARATOR === '\\';
        if ($windows) {
            $path = str_replace('/', '\\', $path);
        }
        if ($path === '~' || str_starts_with($path, '~' . DIRECTORY_SEPARATOR)) {
            $home = getenv($windows ? 'USERPROFILE' : 'HOME');
            if (!$home) {
                throw new ConfigurationError('Não foi possível determinar o diretório pessoal.');
            }
            $path = $home . substr($path, 1);
        }
        $base ??= getcwd() ?: throw new ConfigurationError('Diretório atual indisponível.');
        if ($windows && preg_match('/^[a-z]:/i', $path)) {
            if (($path[2] ?? '') !== '\\') {
                throw new ConfigurationError('Use um caminho absoluto para especificar outra unidade.');
            }
        } elseif ($windows && str_starts_with($path, '\\') && !str_starts_with($path, '\\\\')) {
            $path = substr($base, 0, 2) . $path;
        } elseif (!str_starts_with($path, DIRECTORY_SEPARATOR)) {
            $path = rtrim($base, DIRECTORY_SEPARATOR) . DIRECTORY_SEPARATOR . $path;
        }
        return $resolve ? (realpath($path) ?: $path) : $path;
    }

    public static function paths(array $paths, ?string $base = null): array
    {
        self::strings($paths, 'paths');
        return array_map(static fn(string $path) => self::path($path, $base, $base !== null), $paths);
    }
}
