<?php

declare(strict_types=1);

namespace BigHeads\Executor\Tests;

use BigHeads\Executor\Contract\Contracts;
use BigHeads\Executor\Exception\CatalogError;
use BigHeads\Executor\Exception\ConfigurationError;
use BigHeads\Executor\Exception\InputValidationError;
use BigHeads\Executor\Exception\OutputValidationError;
use InvalidArgumentException;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;
use stdClass;

final class ContractsTest extends TestCase
{
    private static function contract(): stdClass
    {
        return Contracts::parseSchema(<<<'JSON'
        {
          "type":"object",
          "properties":{
            "result":{"anyOf":[
              {"properties":{"status":{"const":"continue"}}},
              {"properties":{
                "status":{"enum":["needs_creator"]},
                "message_to_creator":{
                  "type":"object",
                  "description":"text, question, html",
                  "properties":{
                    "version":{"const":1},
                    "blocks":{
                      "type":"array", "minItems":1, "maxItems":2,
                      "examples":[[{"type":"html"}]],
                      "items":{"anyOf":[
                        {"properties":{"type":{"const":"text"}},"required":["type"]},
                        {"properties":{"type":{"enum":["question"]}},"required":["type"]},
                        {"properties":{"type":{"const":"html"}},"required":["type"]}
                      ]}
                    }
                  },
                  "required":["version","blocks"]
                }
              }},
              {"properties":{"status":{"const":"completed"},"outputs":{"type":"object"}}},
              {"properties":{"status":{"const":"failed"}}}
            ]},
            "summary":{"type":"string"}
          },
          "required":["result","summary"]
        }
        JSON);
    }

    private static function message(stdClass $schema): stdClass
    {
        return $schema->properties->result->anyOf[1]->properties->message_to_creator;
    }

    private static function pause(string ...$names): string
    {
        $blocks = array_map(fn ($name) => ['type' => $name], $names);
        return json_encode([
            'result' => ['status' => 'needs_creator', 'message_to_creator' => ['version' => 1, 'blocks' => $blocks]],
            'summary' => 'Pergunta.',
        ], JSON_THROW_ON_ERROR);
    }

    public function testUtf8BomEscapesNumericalKeysAndEmptyObjects(): void
    {
        $doc = Contracts::decode("\xEF\xBB\xBF" . <<<'JSON'
        {"a":{},"obj":{"0":false},"list":[],"ação":[{"a":0},{"a":"\\\":\u003a"}]}
        JSON);
        self::assertEquals(new stdClass(), $doc->a);
        self::assertFalse($doc->obj->{'0'});
        self::assertSame([], $doc->list);
        self::assertSame(0, $doc->ação[0]->a);
        self::assertSame('\"::', $doc->ação[1]->a);
    }

    public static function malformedJson(): iterable
    {
        foreach ([
            '', "\xFF", '[] {}', 'NaN', '-Infinity', '1e400', '{"a":[-1e400]}', '"\ud800"',
            '[{"x":0,"\u0078":1}]', '{"a":{"a":1,"a":2}}', '{"a":{"lost":1},"a":2}',
            str_repeat('[', 10000) . str_repeat(']', 10000), "\xEF\xBB\xBF\xEF\xBB\xBF{}",
        ] as $item) {
            yield [$item];
        }
    }

    #[DataProvider('malformedJson')]
    public function testRejectsMalformedJson(string $item): void
    {
        $this->expectException(InvalidArgumentException::class);
        Contracts::decode($item);
    }

    public static function badSchemas(): iterable
    {
        foreach ([
            '[]', 'false', '{}{}', '{"type":"number","type":"string"}',
            '{"type":"unknown"}', '{"properties":{"x":{"type":"unknown"}}}',
            '{"required":["x","x"]}', '{"$defs":{"value":{"type":[]}}}', '{"allOf":[]}',
        ] as $json) {
            yield [$json];
        }
    }

    #[DataProvider('badSchemas')]
    public function testDraftChecksNestedSchemas(string $json): void
    {
        $this->expectException(CatalogError::class);
        Contracts::parseSchema($json);
    }

    public function testInputNeverMutatedOrExposed(): void
    {
        $schema = Contracts::parseSchema(<<<'JSON'
        {"properties":{"x":{"type":"string","default":"novo"},"y":{"format":"email"}},"dependentRequired":{"x":["y"]}}
        JSON);
        $input = (object) ['y' => 'livre'];
        Contracts::validateInputs($schema, $input);
        self::assertFalse(property_exists($input, 'x'));
        foreach ([(object) ['x' => 'sigiloso'], (object) ['x' => ['sigiloso']], (object) ['x' => NAN]] as $bad) {
            try {
                Contracts::validateInputs($schema, $bad);
                self::fail('Uma entrada inválida foi aceita.');
            } catch (InputValidationError $error) {
                self::assertStringNotContainsString('sigiloso', $error->getMessage());
            }
        }
    }

    public function testReferencesMustBeResolvableLocally(): void
    {
        foreach (['#/$defs/absent', 'file:///absent/schema', 'https://example.invalid/schema'] as $ref) {
            try {
                Contracts::validateInputs((object) ['$ref' => $ref], new stdClass());
                self::fail('Referência ausente aceita.');
            } catch (InputValidationError $error) {
                self::assertStringNotContainsString($ref, $error->getMessage());
            }
        }
    }

    public function testRecursiveDefinitionsCanDescendButCannotRevisitTheSameValue(): void
    {
        $tree = Contracts::parseSchema('{"type":"object","properties":{"child":{"$ref":"#"}}}');
        Contracts::validateInputs($tree, Contracts::decode('{"child":{"child":{}}}'));
        $this->expectException(InputValidationError::class);
        $cycle = Contracts::parseSchema('{"$defs":{"a":{"$ref":"#/$defs/a"}},"$ref":"#/$defs/a"}');
        Contracts::validateInputs($cycle, new stdClass());
    }

    public function testLegacyAndNoPause(): void
    {
        $schema = self::contract();
        $schema->properties->result->anyOf[1]->properties->message_to_creator = (object) ['type' => 'string'];
        [$legacy, $kinds] = Contracts::effectiveSchema($schema, [], null);
        self::assertSame([], $kinds);
        self::assertEquals($schema, $legacy);
        $raw = '{"result":{"status":"needs_creator","message_to_creator":"Continuar?"},"summary":"Pergunta."}';
        self::assertSame('Continuar?', Contracts::validateOutput($legacy, $raw, [], [])->result->message_to_creator);
        array_splice($legacy->properties->result->anyOf, 1, 1);
        self::assertCount(4, $schema->properties->result->anyOf);
        self::assertEquals([$legacy, []], Contracts::effectiveSchema($legacy, [], []));
        $this->expectException(OutputValidationError::class);
        Contracts::validateOutput($legacy, $raw, [], []);
    }

    public function testBlockSelectionKeepsInputAndOtherCallsIntact(): void
    {
        $schema = self::contract();
        $channel = ['question', 'text'];
        [$wide, $kinds] = Contracts::effectiveSchema($schema, $channel, null);
        self::assertSame(['text', 'question'], $kinds);
        [$narrow, $kinds] = Contracts::effectiveSchema($schema, $channel, ['text', 'html', 'new']);
        self::assertSame(['text'], $kinds);
        self::assertStringNotContainsString('html', json_encode($narrow));
        $previous = Contracts::validateOutput($wide, self::pause('text', 'question'), [], []);
        Contracts::validateInputs(self::message($schema), $previous->result->message_to_creator);
        self::assertSame('needs_creator', Contracts::validateOutput($narrow, self::pause('text'), [], [])->result->status);
        foreach ([self::pause('text', 'question'), self::pause('text', 'html'), self::pause(),
                     self::pause('text', 'text', 'text')] as $invalid) {
            try {
                Contracts::validateOutput($narrow, $invalid, [], []);
                self::fail('Lista de blocos inválida aceita.');
            } catch (OutputValidationError $error) {
                self::assertNotEmpty($error->getMessage());
            }
        }
        self::assertEquals(self::contract(), $schema);
        self::assertEquals($schema, Contracts::effectiveSchema($schema, ['text', 'question', 'html'], null)[0]);
    }

    public function testSharedDefinitionsRemainIntact(): void
    {
        $schema = self::contract();
        $message = self::message($schema);
        $blocks = $message->properties->blocks;
        $schema->{'$defs'} = (object) ['msg/1' => $message, 'alternatives' => [$blocks->items]];
        $blocks->items = (object) ['$ref' => '#/$defs/alternatives/0'];
        $ref = (object) ['$ref' => '#/$defs/msg~11'];
        $schema->properties->result->anyOf[1]->properties->message_to_creator = $ref;
        $schema->properties->result->anyOf[2]->properties->outputs = $ref;
        [$text, $names] = Contracts::effectiveSchema($schema, ['text'], null);
        self::assertSame(['text'], $names);
        self::assertEquals($schema->{'$defs'}, $text->{'$defs'});
        $completed = '{"result":{"status":"completed","outcome":"saved","outputs":{"version":1,"blocks":[{"type":"question"}]}},"summary":"OK"}';
        Contracts::validateOutput($text, $completed, ['saved'], ['version', 'blocks']);
        $this->expectException(OutputValidationError::class);
        Contracts::validateOutput($text, self::pause('question'), [], []);
    }

    public static function disallowedPolicies(): iterable
    {
        yield [[], null];
        yield [['text'], []];
        yield [['text'], ['html']];
        yield [['future'], null];
        yield [['text'], [' ']];
        yield [['text'], [1]];
        yield [['name' => 'text'], null];
    }

    #[DataProvider('disallowedPolicies')]
    public function testNoImplicitFallback(array $supported, ?array $allowed): void
    {
        $this->expectException(ConfigurationError::class);
        Contracts::effectiveSchema(self::contract(), $supported, $allowed);
    }

    public static function incompatibleChoices(): iterable
    {
        yield [new stdClass()];
        foreach ([
            ['$ref' => '#/missing'], ['$ref' => '#/$defs/msg', 'type' => 'string'],
            ['$ref' => '#/$defs/cycle'], ['$ref' => 'https://example.invalid/schema'],
        ] as $ref) {
            $schema = self::contract();
            $schema->{'$defs'} = (object) ['msg' => self::message($schema), 'cycle' => (object) ['$ref' => '#/$defs/cycle']];
            $schema->properties->result->anyOf[1]->properties->message_to_creator = (object) $ref;
            yield [$schema];
        }
        $schema = self::contract();
        $schema->properties->result->anyOf[] = $schema->properties->result->anyOf[1];
        yield [$schema];
        $schema = self::contract();
        $items = self::message($schema)->properties->blocks->items;
        $items->anyOf[] = $items->anyOf[0];
        yield [$schema];
        $schema = self::contract();
        self::message($schema)->properties->blocks->items->anyOf[0]->properties->type = (object) ['enum' => ['x', 'y']];
        yield [$schema];
        $schema = self::contract();
        self::message($schema)->properties->blocks->items->anyOf = [];
        yield [$schema];
        $schema = self::contract();
        $schema->cycle = $schema;
        yield [$schema];
    }

    #[DataProvider('incompatibleChoices')]
    public function testRejectsAmbiguityAndBadReferences(stdClass $schema): void
    {
        $this->expectException(ConfigurationError::class);
        Contracts::effectiveSchema($schema, ['text'], null);
    }

    public static function invalidReplies(): iterable
    {
        foreach ([
            "\xFF", '[]', '{"result":{},"summary":" "}', '{"result":{},"summary":"oi","extra":0}',
            '{"status":"unknown"}', '{"status":"continue","outcome":"saved"}', '{"status":"failed","reason":" "}',
            '{"status":"completed","outcome":"other"}', '{"status":"completed","outcome":"saved","outputs":null}',
            '{"status":"completed","outcome":"saved","outputs":{"other":"sigiloso"}}',
            '{"status":"needs_creator","message_to_creator":{"blocks":[{}]}}',
            '{"status":"needs_creator","message_to_creator":" "}',
            '{"status":"needs_creator","message_to_creator":{"version":1,"blocks":[]}}',
        ] as $json) {
            yield [str_starts_with($json, '{"status"') ? '{"result":' . $json . ',"summary":"etapa"}' : $json];
        }
    }

    #[DataProvider('invalidReplies')]
    public function testProtocolEvenWhenSchemaPermitsEverything(string $json): void
    {
        try {
            Contracts::validateOutput(new stdClass(), $json, ['saved'], ['path']);
            self::fail('Resposta inválida aceita.');
        } catch (OutputValidationError $error) {
            self::assertStringNotContainsString('sigiloso', $error->getMessage());
        }
    }
}
