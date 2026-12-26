<?php

declare(strict_types=1);

namespace BigHeads\Executor\Tests;

use BigHeads\Executor\Exception\ConfigurationError;
use BigHeads\Executor\Exception\InputValidationError;
use BigHeads\Executor\Exception\SessionError;
use BigHeads\Executor\ExecutionContinuation;
use BigHeads\Executor\ExecutionRequest;
use BigHeads\Executor\ExecutorConfig;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;

final class ModelsTest extends TestCase
{
    public function testConservativeDefaults(): void
    {
        $config = new ExecutorConfig();
        self::assertSame(['text'], $config->supportedBlockTypes);
        self::assertSame('read-only', $config->sandbox);
        self::assertTrue($config->structuredOutput);
        self::assertFalse($config->keepTemporaryFiles);
        self::assertFalse($config->skipGitRepoCheck);
    }

    public function testConfigurationKeepsItsOwnOptionsAndHidesSecrets(): void
    {
        $environment = ['TOKEN' => 'sigiloso'];
        $servers = ['local' => ['command' => 'servidor', 'args' => ['sigiloso']]];
        $types = ['text', 'table'];
        $config = new ExecutorConfig(
            catalogPaths: ['catalog'],
            temporaryDirectory: 'tmp',
            model: 'modelo',
            reasoningEffort: 'medium',
            sandbox: 'workspace-write',
            timeoutSeconds: 0.5,
            environment: $environment,
            mcpServers: $servers,
            supportedBlockTypes: $types,
            developerInstructions: ['sigiloso'],
        );
        $servers['local']['args'] = [];
        $environment['TOKEN'] = 'alterado';
        $types[] = 'html';

        self::assertSame([getcwd() . DIRECTORY_SEPARATOR . 'catalog'], $config->catalogPaths);
        self::assertSame(getcwd() . DIRECTORY_SEPARATOR . 'tmp', $config->temporaryDirectory);
        self::assertSame(['text', 'table'], $config->supportedBlockTypes);
        self::assertSame('sigiloso', $config->environment['TOKEN']);
        self::assertSame(['sigiloso'], $config->mcpServers['local']['args']);
        self::assertStringNotContainsString('sigiloso', print_r($config, true));
    }

    public static function invalidOptions(): iterable
    {
        yield 'tempo zero' => [['timeoutSeconds' => 0]];
        yield 'tempo infinito' => [['timeoutSeconds' => INF]];
        yield 'tempo indefinido' => [['timeoutSeconds' => NAN]];
        yield 'modelo em branco' => [['model' => ' ']];
        yield 'UTF-8 inválido' => [['model' => "\xff"]];
        yield 'esforço vazio' => [['reasoningEffort' => '']];
        yield 'permissão indevida' => [['sandbox' => 'unrestricted']];
        yield 'caminho vazio' => [['catalogPaths' => ['']]];
        yield 'temporários sem caminho' => [['temporaryDirectory' => ' ']];
        yield 'tipos fora de lista' => [['supportedBlockTypes' => ['type' => 'text']]];
        yield 'instrução vazia' => [['developerInstructions' => ['']]];
        yield 'executável inválido' => [['executable' => "codex\0"]];
        yield 'variável sem nome' => [['environment' => ['' => 'valor']]];
        yield 'atribuição no nome' => [['environment' => ['A=B' => 'valor']]];
        yield 'variável com NUL' => [['environment' => ['A' => "x\0"]]];
        yield 'variável numérica' => [['environment' => ['A' => 1]]];
        yield 'servidor sem opções' => [['mcpServers' => ['local' => 'texto']]];
        yield 'opções sem nomes' => [['mcpServers' => ['local' => ['texto']]]];
        yield 'objeto mutável no ambiente MCP' => [
            ['mcpServers' => ['local' => ['env' => (object) ['TOKEN' => 'sigiloso']]]],
        ];
    }

    #[DataProvider('invalidOptions')]
    public function testInvalidConfiguration(array $options): void
    {
        $this->expectException(ConfigurationError::class);
        new ExecutorConfig(...$options);
    }

    public function testRoundTripOfStructuredRequestPreservesObjectsAndLists(): void
    {
        $items = (object) ['valor' => 'sigiloso'];
        $inputs = (object) ['itens' => [$items, false, null], 'vazio' => (object) [], 'lista' => [], '0' => 'zero'];
        $request = new ExecutionRequest(
            workId: 'briefing',
            specialistId: 'autor',
            inputs: $inputs,
            workingDirectory: 'projeto',
            additionalDirectories: ['docs'],
            attachments: ['imagem.png'],
            allowedBlockTypes: ['text'],
            developerInstructions: ['sigiloso'],
        );
        $items->valor = 'alterado';
        $inputs->itens = [];
        $cwd = getcwd() . DIRECTORY_SEPARATOR . 'projeto';
        self::assertSame([$cwd . DIRECTORY_SEPARATOR . 'docs'], $request->additionalDirectories);
        self::assertSame([$cwd . DIRECTORY_SEPARATOR . 'imagem.png'], $request->attachments);
        self::assertSame(['text'], $request->allowedBlockTypes);
        self::assertStringNotContainsString('sigiloso', print_r($request, true));
        $record = $request->toArray();
        $restored = ExecutionRequest::fromArray((array) json_decode(json_encode($record, JSON_THROW_ON_ERROR)));
        self::assertEquals($request, $restored);
        $record['inputs']->itens[0]->valor = 'alterado na cópia';
        self::assertSame('sigiloso', $request->inputs()->itens[0]->valor);
        self::assertEquals((object) [], $restored->inputs()->vazio);
        self::assertSame([], $restored->inputs()->lista);
        self::assertSame('zero', $restored->inputs()->{'0'});
    }

    public function testPromptAndExplicitDirectory(): void
    {
        $request = new ExecutionRequest(
            workId: 'briefing',
            specialistPath: 'pacote',
            prompt: 'sigiloso',
            structuredOutput: false,
            timeoutSeconds: 1,
        );
        self::assertStringNotContainsString('sigiloso', print_r($request, true));
        self::assertSame(getcwd() . DIRECTORY_SEPARATOR . 'pacote', $request->specialistPath);
        self::assertNull($request->inputs());
        self::assertEquals($request, ExecutionRequest::fromArray($request->toArray()));
    }

    public static function invalidRequests(): iterable
    {
        yield 'sem especialista' => [['specialistId' => null]];
        yield 'dois especialistas' => [['specialistPath' => 'pacote']];
        yield 'ID vazio' => [['specialistId' => '']];
        yield 'trabalho vazio' => [['workId' => ' ']];
        yield 'anexo nulo' => [['attachments' => [null]]];
        yield 'sem diretório' => [['workingDirectory' => '']];
        yield 'tempo negativo' => [['timeoutSeconds' => -1]];
        yield 'prompt vazio' => [['inputs' => null, 'prompt' => ' ']];
        yield 'bloco sem tipo' => [['allowedBlockTypes' => ['']]];
    }

    #[DataProvider('invalidRequests')]
    public function testInvalidSelection(array $changes): void
    {
        $this->expectException(ConfigurationError::class);
        new ExecutionRequest(...($changes + ['workId' => 'briefing', 'specialistId' => 'autor', 'inputs' => []]));
    }

    public static function invalidInputs(): iterable
    {
        yield 'sem fonte' => [[]];
        yield 'duas fontes' => [['inputs' => [], 'prompt' => 'também']];
        yield 'lista na raiz' => [['inputs' => ['item']]];
        yield 'índices esparsos na raiz' => [['inputs' => [1 => 'item']]];
        yield 'índices esparsos dentro de lista' => [['inputs' => ['itens' => [[1 => 'item']]]]];
        yield 'objeto arbitrário' => [['inputs' => ['objeto' => new \DateTimeImmutable()]]];
        yield 'número inválido' => [['inputs' => ['valor' => NAN]]];
        yield 'texto inválido' => [['inputs' => ['valor' => "\xff"]]];
    }

    #[DataProvider('invalidInputs')]
    public function testRequiresOneJsonCompatibleInputSource(array $options): void
    {
        $this->expectException(InputValidationError::class);
        new ExecutionRequest(...($options + ['workId' => 'briefing', 'specialistId' => 'autor']));
    }

    public function testCyclicInputsAreRejected(): void
    {
        $cycle = new \stdClass();
        $cycle->self = $cycle;
        $this->expectException(InputValidationError::class);
        new ExecutionRequest('briefing', 'autor', inputs: $cycle);
    }

    private function pause(): ExecutionContinuation
    {
        return new ExecutionContinuation(
            executionId: 'execucao',
            callId: 'turno',
            sessionId: 'sessao',
            specialistId: 'autor',
            specialistVersion: 1,
            specialistDirectory: getcwd(),
            request: new ExecutionRequest('briefing', 'autor', inputs: []),
            status: 'needs_creator',
            summary: 'sigiloso',
            messageToCreator: 'Onde salvar?',
            history: [['role' => 'user', 'content' => 'sigiloso']],
        );
    }

    public function testPersistLegacyStructuredAndProgressRecords(): void
    {
        $pending = $this->pause();
        $block = (object) ['type' => 'text', 'text' => 'Onde salvar?'];
        $rich = ExecutionContinuation::fromArray([
            'message_to_creator' => ['version' => 1, 'blocks' => [$block]],
        ] + $pending->toArray());
        $block->text = 'nova pergunta';
        $progress = ExecutionContinuation::fromArray([
            'status' => 'continue', 'message_to_creator' => null, 'session_id' => null,
        ] + $pending->toArray());

        foreach ([$pending, $rich, $progress] as $pause) {
            $snapshot = $pause->toArray();
            self::assertSame(1, $snapshot['version']);
            self::assertSame('briefing', $snapshot['request']['work_id']);
            self::assertStringNotContainsString('sigiloso', print_r($pause, true));
            self::assertEquals($pause, ExecutionContinuation::fromJson($pause->toJson()));
            $snapshot['history'][0]->content = 'novo conteúdo';
            self::assertSame('sigiloso', $pause->history()[0]->content);
        }
        $rich->messageToCreator()->blocks[0]->text = 'rascunho';
        self::assertSame('Onde salvar?', $rich->messageToCreator()->blocks[0]->text);
    }

    public static function invalidSnapshots(): iterable
    {
        yield 'versão futura' => [['version' => 2]];
        yield 'versão booleana' => [['version' => true]];
        yield 'campo estranho' => [['extra' => 1]];
        yield 'sem solicitação' => [['request' => null]];
        yield 'concluído' => [['status' => 'completed']];
        yield 'falhou' => [['status' => 'failed']];
        yield 'mensagem órfã' => [['status' => 'continue']];
        yield 'sem mensagem' => [['message_to_creator' => null]];
        yield 'mensagem vazia' => [['message_to_creator' => ' ']];
        yield 'mensagem booleana' => [['message_to_creator' => true]];
        yield 'sem versão do bloco' => [['message_to_creator' => ['blocks' => [['type' => 'text', 'text' => 'Oi']]]]];
        yield 'sem blocos' => [['message_to_creator' => ['version' => 1, 'blocks' => []]]];
        yield 'sessão vazia' => [['session_id' => ' ']];
        yield 'resumo vazio' => [['summary' => '']];
        yield 'versão do pacote booleana' => [['specialist_version' => true]];
        yield 'versão do pacote inválida' => [['specialist_version' => 0]];
        yield 'histórico sem objetos' => [['history' => ['texto']]];
        yield 'histórico inválido' => [['history' => [['n' => NAN]]]];
        yield 'diretório vazio' => [['specialist_directory' => '']];
        yield 'campo estranho na solicitação' => [[], ['extra' => true]];
        yield 'especialista ausente' => [[], ['specialist_id' => '']];
        yield 'solicitação sem fonte' => [[], ['inputs' => null]];
    }

    #[DataProvider('invalidSnapshots')]
    public function testInvalidSnapshot(array $changes, array $requestChanges = []): void
    {
        $snapshot = $this->pause()->toArray();
        $snapshot['request'] = $requestChanges + $snapshot['request'];
        $this->expectException(SessionError::class);
        ExecutionContinuation::fromArray($changes + $snapshot);
    }

    public function testSnapshotMissingCallId(): void
    {
        $snapshot = $this->pause()->toArray();
        unset($snapshot['call_id']);
        $this->expectException(SessionError::class);
        ExecutionContinuation::fromArray($snapshot);
    }

    public static function invalidJson(): iterable
    {
        yield 'formato inválido' => ['{'];
        yield 'sem objeto' => ['[]'];
        yield 'sem solicitação' => ['{}'];
    }

    #[DataProvider('invalidJson')]
    public function testInvalidJsonSnapshot(string $json): void
    {
        $this->expectException(SessionError::class);
        ExecutionContinuation::fromJson($json);
    }

    public function testRepeatedVersionDoesNotOverwritePreviousValue(): void
    {
        $json = '{"version":2,' . substr($this->pause()->toJson(), 1);
        $this->expectException(SessionError::class);
        ExecutionContinuation::fromJson($json);
    }

    public function testRequestWithListInsteadOfObjectInJson(): void
    {
        $record = $this->pause()->toArray();
        $record['request']['inputs'] = [];
        $this->expectException(SessionError::class);
        ExecutionContinuation::fromJson(json_encode($record, JSON_THROW_ON_ERROR));
    }
}
