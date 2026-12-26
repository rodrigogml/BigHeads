<?php

declare(strict_types=1);

namespace BigHeads\Executor\Execution;

use stdClass;

/** @internal Conserva o formato dos objetos JSON e separa os snapshots das cópias entregues à aplicação. */
final class JsonData
{
    public static function encode(mixed $value): string
    {
        return json_encode($value, JSON_THROW_ON_ERROR | JSON_UNESCAPED_UNICODE
            | JSON_UNESCAPED_SLASHES | JSON_PRESERVE_ZERO_FRACTION);
    }

    public static function snapshot(mixed $value): string
    {
        $json = self::encode($value);
        self::check($value);
        return $json;
    }

    private static function check(mixed $value): void
    {
        if (is_object($value) && !$value instanceof stdClass) {
            throw new \InvalidArgumentException('Objeto incompatível com JSON.');
        }
        if (is_array($value) || $value instanceof stdClass) {
            $map = is_array($value) && !array_is_list($value);
            foreach ($value as $key => $field) {
                if ($map && !is_string($key)) {
                    throw new \InvalidArgumentException('Use stdClass para propriedades com nomes numéricos.');
                }
                self::check($field);
            }
        }
    }

    public static function copy(string $json): mixed
    {
        return json_decode($json, false, 512, JSON_THROW_ON_ERROR);
    }

    /** Os registros persistidos usam os nomes do contrato entre linguagens. */
    public static function arguments(array $record, array $keys): array
    {
        if (array_diff(array_keys($record), $keys)) {
            throw new \InvalidArgumentException('Campo de retomada desconhecido.');
        }
        $args = [];
        foreach ($record as $key => $value) {
            $args[lcfirst(str_replace('_', '', ucwords($key, '_')))] = $value;
        }
        return $args;
    }
}
