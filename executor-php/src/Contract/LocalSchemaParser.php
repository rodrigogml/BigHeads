<?php

declare(strict_types=1);

namespace BigHeads\Executor\Contract;

use InvalidArgumentException;
use Opis\JsonSchema\Errors\ValidationError;
use Opis\JsonSchema\Info\SchemaInfo;
use Opis\JsonSchema\Parsers\SchemaParser;
use Opis\JsonSchema\Schema;
use Opis\JsonSchema\Schemas\AbstractSchema;
use Opis\JsonSchema\ValidationContext;

/** @internal Validação sem transformação dos insumos nem extensões de execução do Opis. */
final class LocalSchemaParser extends SchemaParser
{
    public function __construct()
    {
        parent::__construct(options: [
            'allowDefaults' => false,
            'allowFormats' => false,
            'allowFilters' => false,
            'allowTemplates' => false,
            'allowPragmas' => false,
            'allowGlobals' => false,
            'allowSlots' => false,
            'allowMappers' => false,
            'allowDataKeyword' => false,
            'allowRelativeJsonPointerInRef' => false,
            'keepDependenciesKeyword' => false,
            'keepAdditionalItemsKeyword' => false,
        ]);
    }

    protected function parseSchemaObject(SchemaInfo $info): Schema
    {
        $schema = parent::parseSchemaObject($info);
        $data = $info->data();
        if (!isset($data->{'$ref'}) && !isset($data->{'$dynamicRef'}) && !isset($data->{'$recursiveRef'})) {
            return $schema;
        }
        // A mesma referência pode reaparecer em filhos dos dados, mas o retorno ao mesmo
        // ponto antes de avançar é um ciclo que o resolvedor tentaria seguir indefinidamente.
        return new class ($schema) extends AbstractSchema {
            public function __construct(private readonly Schema $inner)
            {
                parent::__construct($inner->info());
            }

            public function validate(ValidationContext $context): ?ValidationError
            {
                for ($p = $context; $p !== null && !$p->currentDataPath(); $p = $p->parent()) {
                    if ($p->sender() === $this->inner) {
                        throw new InvalidArgumentException('Referência circular sem avanço no documento.');
                    }
                }
                return $this->inner->validate($context);
            }
        };
    }
}
