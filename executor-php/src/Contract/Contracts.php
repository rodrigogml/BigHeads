<?php

declare(strict_types=1);

namespace BigHeads\Executor\Contract;

use BigHeads\Executor\Exception\CatalogError;
use BigHeads\Executor\Exception\InputValidationError;
use BigHeads\Executor\Exception\OutputValidationError;
use InvalidArgumentException;
use JsonException;
use Opis\JsonSchema\SchemaLoader;
use Opis\JsonSchema\Validator;
use stdClass;
use Throwable;

/** @internal Contratos do pacote e da chamada, sem expor os dados nos diagnósticos. */
final class Contracts
{
    private const FIELDS = [
        'continue' => ['status'],
        'failed' => ['status', 'reason'],
        'completed' => ['status', 'outcome', 'outputs'],
        'needs_creator' => ['status', 'message_to_creator'],
    ];

    /** Lê JSON UTF-8 preservando a diferença entre objetos e listas, inclusive vazios. */
    public static function decode(string $raw): mixed
    {
        if (str_starts_with($raw, "\xEF\xBB\xBF")) {
            $raw = substr($raw, 3);
        }
        try {
            $value = json_decode($raw, flags: JSON_THROW_ON_ERROR);
        } catch (JsonException) {
            throw new InvalidArgumentException('Documento JSON inválido.');
        }

        // Em JSON válido há um ':' fora de strings para cada propriedade. Se o decodificador
        // sobrescreveu uma chave, inclusive com escapes equivalentes, essa contagem diminui.
        $members = 0;
        $quoted = false;
        for ($i = 0, $n = strlen($raw); $i < $n; ++$i) {
            if ($raw[$i] === '\\') {
                ++$i;
            } elseif ($raw[$i] === '"') {
                $quoted = !$quoted;
            } elseif (!$quoted && $raw[$i] === ':') {
                ++$members;
            }
        }
        if ($members !== self::countMembers($value)) {
            throw new InvalidArgumentException('Objeto JSON com chaves repetidas.');
        }
        return $value;
    }

    private static function countMembers(mixed $value): int
    {
        if (is_float($value) && !is_finite($value)) {
            throw new InvalidArgumentException('Número JSON não finito.');
        }
        if (!is_array($value) && !$value instanceof stdClass) {
            return 0;
        }
        $members = is_object($value) ? count((array) $value) : 0;
        foreach ($value as $child) {
            $members += self::countMembers($child);
        }
        return $members;
    }

    /** O metasschema e os vocabulários são locais e compartilhados apenas para conferir os pacotes. */
    public static function parseSchema(string $raw): stdClass
    {
        static $meta = null;
        try {
            $schema = self::decode($raw);
            if (!$meta) {
                $validator = new Validator();
                $validator->parser()->setOption('allowDefaults', false);
                foreach (glob(__DIR__ . '/Draft202012/*.json') as $file) {
                    $validator->resolver()->registerRaw(file_get_contents($file));
                }
                $meta = $validator;
            }
            if ($schema instanceof stdClass
                && $meta->uriValidation($schema, 'https://json-schema.org/draft/2020-12/schema') === null) {
                return $schema;
            }
        } catch (Throwable) {
            // Não propagar o trecho inválido do catálogo em erros do analisador.
        }
        throw new CatalogError('Schema JSON inválido para o Draft 2020-12.');
    }

    /** @return array{stdClass, list<string>} Cópia de saída e tipos selecionados na ordem do pacote. */
    public static function effectiveSchema(stdClass $schema, array $supported, ?array $allowed): array
    {
        return BlockSelection::apply($schema, $supported, $allowed);
    }

    public static function validateInputs(stdClass $schema, stdClass $inputs): void
    {
        try {
            json_encode($inputs, JSON_THROW_ON_ERROR);
        } catch (JsonException) {
            throw new InputValidationError('As entradas precisam ser serializáveis em JSON UTF-8.');
        }
        self::validate($schema, $inputs, InputValidationError::class);
    }

    /** Cada documento tem seu próprio registro de referências, sem resolvedor externo. */
    private static function validate(stdClass $schema, mixed $value, string $exception): void
    {
        try {
            $validator = new Validator(new SchemaLoader(new LocalSchemaParser()));
            $error = $validator->dataValidation($value, $schema);
        } catch (Throwable) {
            throw new $exception('Não foi possível validar o documento com o schema local.');
        }
        if ($error !== null) {
            throw new $exception('Documento incompatível com a regra do schema em ' . $error->keyword() . '.');
        }
    }

    /** Além do schema efetivo, o resultado deve respeitar as declarações do trabalho selecionado. */
    public static function validateOutput(stdClass $schema, string $raw, array $outcomes, array $outputs): stdClass
    {
        try {
            $response = self::decode($raw);
        } catch (InvalidArgumentException) {
            throw new OutputValidationError('A resposta precisa ser um documento JSON UTF-8 válido.');
        }
        self::validate($schema, $response, OutputValidationError::class);
        if (!$response instanceof stdClass || count((array) $response) !== 2
            || !self::hasText($response->summary ?? null) || !(($response->result ?? null) instanceof stdClass)) {
            throw new OutputValidationError('Esperados result e um summary preenchido.');
        }

        $result = $response->result;
        $status = $result->status ?? null;
        if (!is_string($status) || !isset(self::FIELDS[$status])) {
            throw new OutputValidationError('Estado de trabalho desconhecido.');
        }
        if (array_diff(array_keys((array) $result), self::FIELDS[$status])) {
            throw new OutputValidationError('Campo incompatível com o estado de trabalho.');
        }
        if ($status === 'completed') {
            $variables = property_exists($result, 'outputs') ? $result->outputs : new stdClass();
            if (!in_array($result->outcome ?? null, $outcomes, true)) {
                throw new OutputValidationError('Outcome não declarado pelo trabalho.');
            }
            if (!$variables instanceof stdClass || array_diff(array_keys((array) $variables), $outputs)) {
                throw new OutputValidationError('Variáveis de saída não declaradas pelo trabalho.');
            }
        } elseif ($status === 'needs_creator') {
            $message = $result->message_to_creator ?? null;
            $structured = $message instanceof stdClass && property_exists($message, 'version')
                && is_array($message->blocks ?? null) && $message->blocks !== [];
            if (!$structured && !self::hasText($message)) {
                throw new OutputValidationError('Solicitação ao criador vazia ou não admitida pelo trabalho.');
            }
        } elseif ($status === 'failed' && !self::hasText($result->reason ?? null)) {
            throw new OutputValidationError('Uma falha exige um motivo.');
        }
        return $response;
    }

    private static function hasText(mixed $value): bool
    {
        return is_string($value) && preg_match('/\S/u', $value) === 1;
    }
}
