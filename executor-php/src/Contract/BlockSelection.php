<?php

declare(strict_types=1);

namespace BigHeads\Executor\Contract;

use BigHeads\Executor\Exception\ConfigurationError;
use JsonException;
use stdClass;

/** @internal Restringe apenas os blocos geráveis por uma chamada, sem editar definições compartilhadas. */
final class BlockSelection
{
    public static function apply(stdClass $schema, array $supported, ?array $allowed): array
    {
        $root = self::copy($schema);
        $result = self::resolve($root, $root->properties->result ?? null);
        $index = null;
        foreach (self::alternatives($result) as $i => $variant) {
            if (self::discriminator($root, $variant, 'status') === 'needs_creator') {
                if ($index !== null) {
                    throw new ConfigurationError('O pacote deve ter uma única variante needs_creator.');
                }
                $index = $i;
            }
        }
        if ($index === null) {
            return [$root, []];
        }
        $branch = self::resolve($root, $result->anyOf[$index]);
        $message = self::resolve($root, $branch->properties->message_to_creator ?? null);
        if (($message->type ?? null) === 'string') {
            return [$root, []];
        }

        $root->properties->result = $result;
        $result->anyOf[$index] = $branch;
        $branch->properties->message_to_creator = $message;
        $blocks = self::resolve($root, $message->properties->blocks ?? null);
        $items = self::resolve($root, $blocks->items ?? null);
        $message->properties->blocks = $blocks;
        $blocks->items = $items;

        $possible = self::types($supported);
        if ($allowed !== null) {
            $possible = array_intersect($possible, self::types($allowed));
        }
        $selected = [];
        $names = [];
        foreach (self::alternatives($items) as $variant) {
            $name = self::discriminator($root, $variant, 'type');
            if (!in_array($name, $possible, true)) {
                continue;
            }
            if (in_array($name, $names, true)) {
                throw new ConfigurationError('O catálogo repete um tipo de bloco.');
            }
            $names[] = $name;
            $selected[] = $variant;
        }
        if (!$selected) {
            throw new ConfigurationError('Nenhum tipo de bloco disponível para a chamada.');
        }
        if (count($selected) !== count($items->anyOf)) {
            $items->anyOf = $selected;
            foreach ([$message, $blocks, $items] as $node) {
                unset($node->description, $node->examples);
            }
            $message->description = 'Organize os blocos na ordem de leitura. Os tipos disponíveis são '
                . implode(', ', $names) . '.';
        }
        return [$root, $names];
    }

    private static function types(array $names): array
    {
        if (!array_is_list($names)) {
            throw new ConfigurationError('Tipos de bloco devem formar uma lista.');
        }
        foreach ($names as $name) {
            if (!is_string($name) || !preg_match('/\S/u', $name)) {
                throw new ConfigurationError('Cada tipo de bloco exige um nome.');
            }
        }
        return $names;
    }

    private static function alternatives(stdClass $node): array
    {
        if (!is_array($node->anyOf ?? null) || !array_is_list($node->anyOf) || !$node->anyOf) {
            throw new ConfigurationError('Alternativas anyOf ausentes ou inválidas.');
        }
        return $node->anyOf;
    }

    private static function discriminator(stdClass $root, mixed $variant, string $name): string
    {
        $variant = self::resolve($root, $variant);
        $prop = self::resolve($root, $variant->properties->{$name} ?? null);
        $value = $prop->const ?? null;
        if ($value === null && is_array($prop->enum ?? null) && count($prop->enum) === 1) {
            $value = $prop->enum[0] ?? null;
        }
        if (!is_string($value) || !preg_match('/\S/u', $value)) {
            throw new ConfigurationError("Cada alternativa deve identificar um único $name.");
        }
        return $value;
    }

    /** Materializa referências locais apenas no caminho que será alterado. */
    private static function resolve(stdClass $root, mixed $node): stdClass
    {
        if (!$node instanceof stdClass) {
            throw new ConfigurationError('Schema de saída incompatível com a estrutura do trabalho.');
        }
        $seen = [];
        while (property_exists($node, '$ref')) {
            $ref = $node->{'$ref'};
            if (!is_string($ref) || !str_starts_with($ref, '#/') || isset($seen[$ref])) {
                throw new ConfigurationError('A seleção exige referências locais sem ciclos.');
            }
            $seen[$ref] = true;
            $target = $root;
            foreach (explode('/', rawurldecode(substr($ref, 2))) as $part) {
                $key = str_replace(['~1', '~0'], ['/', '~'], $part);
                $target = is_array($target) ? ($target[$key] ?? null) : ($target->{$key} ?? null);
            }
            if (!$target instanceof stdClass) {
                throw new ConfigurationError('A referência local não identifica um schema válido.');
            }
            $extra = (array) $node;
            unset($extra['$ref']);
            $overlap = array_intersect_key($extra, (array) $target);
            unset($overlap['title'], $overlap['description']);
            if ($overlap) {
                throw new ConfigurationError('Referência local com restrições sobrepostas.');
            }
            $node = (object) ($extra + (array) self::copy($target));
        }
        return $node;
    }

    private static function copy(stdClass $node): stdClass
    {
        try {
            return json_decode(json_encode($node, JSON_THROW_ON_ERROR | JSON_PRESERVE_ZERO_FRACTION),
                flags: JSON_THROW_ON_ERROR);
        } catch (JsonException) {
            throw new ConfigurationError('O schema de saída precisa ser serializável em JSON UTF-8.');
        }
    }
}
