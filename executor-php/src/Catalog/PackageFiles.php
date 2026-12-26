<?php

declare(strict_types=1);

namespace BigHeads\Executor\Catalog;

use BigHeads\Executor\Contract\Contracts;
use BigHeads\Executor\Exception\CatalogError;
use stdClass;

/** @internal A leitura se restringe a diretórios locais e arquivos regulares sem vínculos. */
final class PackageFiles
{
    private const DIRECTORY = 0040000;
    private const REGULAR = 0100000;

    public static function directory(string $path): string
    {
        // Resolver antes de inspecionar a entrada ocultaria links simbólicos e junções.
        $entry = rtrim($path, DIRECTORY_SEPARATOR);
        if ($entry === '' || (DIRECTORY_SEPARATOR === '\\' && strlen($entry) === 2 && $entry[1] === ':')) {
            $entry .= DIRECTORY_SEPARATOR;
        }
        if (self::type($entry) !== self::DIRECTORY || ($resolved = realpath($entry)) === false) {
            throw new CatalogError("Diretório de catálogo inacessível em {$path}.");
        }
        return $resolved;
    }

    /** @return iterable<string> */
    public static function directories(string $root): iterable
    {
        $items = @scandir($root, SCANDIR_SORT_NONE);
        if ($items === false) {
            throw new CatalogError("Falha ao consultar o catálogo em {$root}.");
        }
        foreach ($items as $name) {
            if ($name === '.' || $name === '..') {
                continue;
            }
            $path = $root . DIRECTORY_SEPARATOR . $name;
            if (self::type($path) === self::DIRECTORY) {
                yield $path;
            }
        }
    }

    public static function hasFile(string $path): bool
    {
        $type = self::type($path, file: true, optional: true);
        if ($type === self::DIRECTORY) {
            throw new CatalogError("Esperado um arquivo regular em {$path}.");
        }
        return $type === self::REGULAR;
    }

    public static function text(string $path): string
    {
        $data = self::read($path);
        if (!preg_match('//u', $data)) {
            throw new CatalogError("Esperado arquivo UTF-8 em {$path}.");
        }
        return str_starts_with($data, "\xef\xbb\xbf") ? substr($data, 3) : $data;
    }

    public static function schema(string $path): stdClass
    {
        $text = self::read($path);
        try {
            return Contracts::parseSchema($text);
        } catch (CatalogError) {
            throw new CatalogError("Schema inválido em {$path}.");
        }
    }

    private static function read(string $path): string
    {
        if (self::type($path, file: true) !== self::REGULAR || ($data = @file_get_contents($path)) === false) {
            throw new CatalogError("Falha ao ler o arquivo do pacote em {$path}.");
        }
        return $data;
    }

    private static function type(string $path, bool $file = false, bool $optional = false): ?int
    {
        $info = @lstat($path);
        if ($info === false) {
            if ($optional) {
                return null;
            }
            throw new CatalogError("Entrada do catálogo inacessível em {$path}.");
        }

        // Uma junção do Windows pode ter modo zero e is_link() falso.
        $type = $info['mode'] & 0170000;
        if ($type !== self::DIRECTORY && $type !== self::REGULAR) {
            throw new CatalogError("Entrada especial ou redirecionamento no catálogo em {$path}.");
        }
        if ($file && $type === self::REGULAR && $info['nlink'] !== 1) {
            throw new CatalogError("O arquivo do pacote deve ser regular e sem vínculos em {$path}.");
        }
        return $type;
    }
}
