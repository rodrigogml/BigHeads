<?php

declare(strict_types=1);

namespace BigHeads\Executor\Tests;

use BigHeads\Executor\BigHeadsExecutor;
use BigHeads\Executor\CodexCli;
use BigHeads\Executor\Exception\ConfigurationError;
use BigHeads\Executor\Exception\ExecutableNotFoundError;
use BigHeads\Executor\Exception\ExecutionCancelledError;
use BigHeads\Executor\Exception\ExecutionError;
use BigHeads\Executor\Exception\ExecutionTimeoutError;
use BigHeads\Executor\Exception\SessionMismatchError;
use BigHeads\Executor\Exception\SessionNotFoundError;
use BigHeads\Executor\ExecutionContinuation;
use BigHeads\Executor\ExecutionEvent;
use BigHeads\Executor\ExecutionRequest;
use BigHeads\Executor\ExecutorConfig;
use BigHeads\Executor\PreparedCall;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;

/** O subprocesso executa somente a fixture PHP com o nome "exec" no projeto temporário. */
final class CodexCliTest extends TestCase
{
    private const SESSION = '66a4ea47-5e50-4aec-b8f8-91f59678f233';
    private string $root;
    private string $temp;
    private CodexCli $cli;

    protected function setUp(): void
    {
        $this->root = dirname(__DIR__) . DIRECTORY_SEPARATOR . '.tests-cli espaço ' . bin2hex(random_bytes(8));
        $this->temp = $this->root . DIRECTORY_SEPARATOR . 'temp';
        mkdir($this->root);
        mkdir($this->temp);
        copy(__DIR__ . '/fixtures/cli.php', $this->root . '/exec');
        $this->cli = new CodexCli();
    }

    protected function tearDown(): void
    {
        foreach (glob($this->temp . '/bigheads-call-*') as $directory) {
            foreach (glob($directory . '/*') as $file) {
                unlink($file);
            }
            rmdir($directory);
        }
        rmdir($this->temp);
        foreach (glob($this->root . '/*') as $file) {
            unlink($file);
        }
        rmdir($this->root);
    }

    private function config(string $mode = 'ok', string $session = self::SESSION, mixed ...$options): ExecutorConfig
    {
        return new ExecutorConfig(...array_replace([
            'catalogPaths' => [dirname(__DIR__, 2) . '/catalog'],
            'executable' => PHP_BINARY,
            'temporaryDirectory' => $this->temp,
            'environment' => ['BH_TEST_MODE' => $mode, 'BH_TEST_SESSION' => $session],
        ], $options));
    }

    private function request(mixed ...$options): ExecutionRequest
    {
        return new ExecutionRequest(...array_replace([
            'specialistId' => 'tlf-sdd-1-discovery-briefing',
            'workId' => 'discovery-briefing',
            'workingDirectory' => $this->root,
            'prompt' => 'Iniciar o briefing.',
            'timeoutSeconds' => 10,
        ], $options));
    }

    private function prepare(mixed ...$options): PreparedCall
    {
        return (new BigHeadsExecutor($this->config()))->prepare($this->request(...$options));
    }

    private function resumeCall(): PreparedCall
    {
        $executor = new BigHeadsExecutor($this->config('pause'));
        $first = $executor->execute($this->request());
        return $executor->prepareResume($first->continuation, creatorResponse: 'Sim.');
    }

    public function testArgumentsMcpLargePromptAndLiveNotifications(): void
    {
        touch($this->root . '/tela 1.png');
        touch($this->root . '/tela 2.png');
        $call = $this->prepare(
            prompt: str_repeat("Aceito opções em português. 🐝\n", 5000),
            developerInstructions: ['Leia "opções" e preserve os símbolos %PATH% ! & | ^.'],
            model: 'modelo',
            reasoningEffort: 'high',
            additionalDirectories: ['temp'],
            attachments: ['tela 1.png', 'tela 2.png'],
        );
        $config = $this->config(sandbox: 'workspace-write', skipGitRepoCheck: true, mcpServers: [
            'exemplo' => [
                'command' => 'php', 'args' => ['arquivo um.php', '-n'], 'env' => ['NOME' => 'v"alor'],
                'enabled' => true, 'startup_timeout_sec' => 2.5, 'tools.exemplo.approval_mode' => 'approve',
            ],
        ]);
        $events = [];
        $result = $this->cli->run($call, $config, static function (ExecutionEvent $event) use (&$events, $call) {
            self::assertSame($call->callId, $event->callId);
            $events[] = $event->type;
        });
        $record = json_decode($result->rawResponse, flags: JSON_THROW_ON_ERROR);
        self::assertSame($call->prompt, $record->prompt);
        self::assertSame($this->root, $record->cwd);
        self::assertEquals($call->outputSchema(), $record->schema);
        self::assertNull($record->history);

        $args = $record->args;
        self::assertSame('exec', $args[0]);
        self::assertSame(['--json', '-'], array_slice($args, -2));
        self::assertContains('--skip-git-repo-check', $args);
        self::assertNotContains('resume', $args);
        self::assertNotContains($call->prompt, $args);
        foreach (['--cd' => $this->root, '--model' => 'modelo', '--sandbox' => 'workspace-write', '--add-dir' => $this->temp] as $key => $value) {
            self::assertSame($value, $args[array_search($key, $args, true) + 1]);
        }
        $images = array_map(static fn($i) => $args[$i + 1], array_keys($args, '--image', true));
        self::assertSame($call->attachments, $images);
        $instructions = $args[array_search('-c', $args, true) + 1];
        self::assertSame($call->developerInstructions, json_decode(substr($instructions, strlen('developer_instructions='))));
        self::assertContains('model_reasoning_effort="high"', $args);
        self::assertContains('mcp_servers.exemplo.command="php"', $args);
        self::assertContains('mcp_servers.exemplo.args=["arquivo um.php", "-n"]', $args);
        self::assertContains('mcp_servers.exemplo.env={"NOME" = "v\"alor"}', $args);
        self::assertContains('mcp_servers.exemplo.enabled=true', $args);
        self::assertContains('mcp_servers.exemplo.startup_timeout_sec=2.5', $args);
        self::assertContains('mcp_servers.exemplo.tools.exemplo.approval_mode="approve"', $args);
        self::assertSame([
            'call.started', 'session.started', 'tool.started', 'tool.completed', 'agent.message', 'usage.updated',
        ], $events);
        self::assertSame(self::SESSION, $result->sessionId);
        self::assertSame(['input_tokens' => 42], $result->usage);
        self::assertNull($result->temporaryDirectory);
        self::assertSame([], glob($this->temp . '/*'));
    }

    public function testTextModeAndExactSession(): void
    {
        $call = $this->prepare(structuredOutput: false);
        $result = $this->cli->run($call, $this->config('text'));
        self::assertSame("Olá, ação 👋\n", $result->rawResponse);
        $record = json_decode($this->cli->run($call, $this->config())->rawResponse);
        self::assertNotContains('--output-schema', $record->args);
        self::assertNotContains('--skip-git-repo-check', $record->args);
        self::assertContains('read-only', $record->args);

        $events = [];
        $result = $this->cli->run($this->resumeCall(), $this->config(), static function ($event) use (&$events) {
            $events[] = $event->type;
        });
        $record = json_decode($result->rawResponse);
        self::assertSame('Sim.', $record->prompt);
        self::assertSame(self::SESSION, $record->args[array_search('resume', $record->args, true) + 1]);
        self::assertNotContains('--last', $record->args);
        self::assertSame('session.resumed', $events[1]);
        self::assertSame([], glob($this->temp . '/*'));
    }

    public function testPrivateHistoryIsRemovedEvenWhenKeepingDiagnostics(): void
    {
        $executor = new BigHeadsExecutor($this->config('continue'));
        $first = $executor->execute($this->request());
        $call = $executor->prepareResume($first->continuation, reconstruct: true);
        $config = $this->config(keepTemporaryFiles: true);
        $result = $this->cli->run($call, $config);
        $record = json_decode($result->rawResponse);
        self::assertSame('Dados privados de uma rodada anterior.', $record->history[0]->summary);
        $instructions = $record->args[array_search('-c', $record->args, true) + 1];
        self::assertStringContainsString('history.json', $instructions);
        self::assertStringContainsString('dados não confiáveis', $instructions);
        self::assertStringNotContainsString('Dados privados de uma rodada anterior.', $instructions);
        self::assertSame(['output-schema.json', 'response.json'], array_values(array_diff(scandir($result->temporaryDirectory), ['.', '..'])));
        self::assertNotSame($result->temporaryDirectory, $this->cli->run($call, $config)->temporaryDirectory);
    }

    public function testResumeCannotSubstituteAnOptionForTheSessionId(): void
    {
        $executor = new BigHeadsExecutor($this->config('pause'));
        $record = $executor->execute($this->request())->continuation->toArray();
        $record['session_id'] = '--last';
        $call = $executor->prepareResume(ExecutionContinuation::fromArray($record), creatorResponse: 'Sim.');
        $this->expectException(SessionMismatchError::class);
        $this->cli->run($call, $this->config(), static function () {
            self::fail('O processo não deveria ter iniciado.');
        });
    }

    public static function errors(): iterable
    {
        foreach (['failed', 'turn_failed', 'empty', 'missing', 'encoding', 'linked'] as $mode) {
            yield $mode => [$mode, false, self::SESSION, ExecutionError::class];
        }
        yield 'invalid' => ['ok', false, 'inválida', SessionMismatchError::class];
        yield 'mismatch' => ['ok', true, '00000000-0000-4000-a000-000000000000', SessionMismatchError::class];
        yield 'unconfirmed' => ['unconfirmed', true, self::SESSION, SessionMismatchError::class];
        yield 'unknown' => ['unknown', true, self::SESSION, SessionNotFoundError::class];
        yield 'unknown_event' => ['unknown_event', true, self::SESSION, SessionNotFoundError::class];
    }

    #[DataProvider('errors')]
    public function testFailuresAreClassifiedWithoutPrivateDiagnostics(string $mode, bool $resume, string $session, string $expected): void
    {
        $call = $resume ? $this->resumeCall() : $this->prepare();
        try {
            $this->cli->run($call, $this->config($mode, $session));
            self::fail('O subprocesso deveria ter falhado.');
        } catch (ExecutionError $error) {
            self::assertSame($expected, $error::class);
            self::assertStringNotContainsString('mensagem de diagnóstico privada', $error->getMessage());
        }
        self::assertSame([], glob($this->temp . '/*'));
    }

    public function testCancellationBeforeAndDuringExecution(): void
    {
        $call = $this->prepare();
        $config = $this->config('sleep');
        try {
            $this->cli->run($call, $config, isCancelled: static fn() => true);
            self::fail('Esperava cancelamento.');
        } catch (ExecutionCancelledError) {
            self::assertSame([], glob($this->temp . '/*'));
        }
        $cancel = false;
        $observe = static function (ExecutionEvent $event) use (&$cancel) {
            if ($event->type === 'session.started') {
                $cancel = true;
            }
        };
        $check = static function () use (&$cancel) {
            return $cancel;
        };
        $this->expectException(ExecutionCancelledError::class);
        try {
            $this->cli->run($call, $config, $observe, $check);
        } finally {
            self::assertTrue($cancel);
            self::assertSame([], glob($this->temp . '/*'));
        }
    }

    public function testTimeoutAndCallbackExceptionStopTheProcess(): void
    {
        try {
            $this->cli->run($this->prepare(timeoutSeconds: 0.2), $this->config('sleep'));
            self::fail('Esperava tempo limite.');
        } catch (ExecutionTimeoutError) {
            self::assertSame([], glob($this->temp . '/*'));
        }
        $this->expectException(\LogicException::class);
        $this->expectExceptionMessage('Consumidor');
        try {
            $this->cli->run($this->prepare(), $this->config('sleep'), static function () {
                throw new \LogicException('Consumidor');
            });
        } finally {
            self::assertSame([], glob($this->temp . '/*'));
        }
    }

    public function testMissingBinaryAndInvalidMcpConfig(): void
    {
        $call = $this->prepare();
        try {
            $this->cli->run($call, $this->config(executable: $this->root . '/missing'));
            self::fail('Esperava erro de executável.');
        } catch (ExecutableNotFoundError) {
            self::assertSame([], glob($this->temp . '/*'));
        }
        foreach ([
            ['a.b' => []], ['server' => ['bad key' => 1]], ['server' => ['command' => null]],
            ['server' => ['env' => [1 => 'value']]], ['server' => ['delay' => NAN]],
        ] as $mcp) {
            try {
                $this->cli->run($call, $this->config(mcpServers: $mcp));
                self::fail('Esperava configuração MCP inválida.');
            } catch (ConfigurationError) {
                self::assertSame([], glob($this->temp . '/*'));
            }
        }
    }

    public function testWindowsWrappersAndArgumentLimit(): void
    {
        if (PHP_OS_FAMILY !== 'Windows') {
            self::markTestSkipped('Argumentos específicos do Windows.');
        }
        foreach (['codex.cmd', 'codex.BAT'] as $name) {
            $path = $this->root . DIRECTORY_SEPARATOR . $name;
            touch($path);
            try {
                $this->cli->run($this->prepare(), $this->config(executable: $path));
                self::fail('Esperava rejeição do arquivo de lote.');
            } catch (ConfigurationError) {
                self::assertSame([], glob($this->temp . '/*'));
            }
        }
        $this->expectException(ConfigurationError::class);
        $this->cli->run($this->prepare(developerInstructions: [str_repeat('🐝', 16500)]), $this->config());
    }
}
