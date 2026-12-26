<?php

declare(strict_types=1);

namespace BigHeads\Executor;

use BigHeads\Executor\Exception\ExecutionCancelledError;
use BigHeads\Executor\Exception\ExecutionError;
use BigHeads\Executor\Exception\ExecutionTimeoutError;
use BigHeads\Executor\Transport\CodexCommand;
use BigHeads\Executor\Transport\CodexEvents;

/**
 * Executa um turno local com arquivos isolados. As notificações chegam durante
 * a execução. O contrato da resposta final é verificado pela chamada preparada.
 */
final class CodexCli implements ExecutionBackend
{
    public function run(
        PreparedCall $call,
        ExecutorConfig $config,
        ?callable $onEvent = null,
        ?callable $isCancelled = null,
    ): BackendResult {
        if ($isCancelled !== null && $isCancelled()) {
            throw new ExecutionCancelledError('Execução cancelada antes de iniciar o Codex.');
        }
        if (!function_exists('proc_open')) {
            throw new ExecutionError('O transporte Codex CLI requer proc_open habilitado.');
        }

        $base = realpath($config->temporaryDirectory ?? sys_get_temp_dir());
        $directory = $base . DIRECTORY_SEPARATOR . 'bigheads-call-' . bin2hex(random_bytes(16));
        if ($base === false || !@mkdir($directory, 0700)) {
            throw new ExecutionError('Não foi possível criar o diretório temporário da chamada.');
        }

        try {
            $env = getenv();
            $overrides = $config->environment;
            if (PHP_OS_FAMILY === 'Windows') {
                $env = array_change_key_case($env, CASE_UPPER);
                $overrides = array_change_key_case($overrides, CASE_UPPER);
            }
            $env = array_replace($env, $overrides);
            $args = CodexCommand::build($call, $config, $directory, $env);
            $events = new CodexEvents($call, $onEvent);
            $exitCode = $this->invoke($call, $args, $env, $directory, $events, $isCancelled);
            $stderr = $directory . '/stderr.log';
            $tail = (string) @file_get_contents($stderr, false, null, max(0, (int) @filesize($stderr) - 4096));
            $events->confirm($exitCode, $tail);

            $result = new BackendResult(
                rawResponse: $this->response($directory . '/response.json'),
                sessionId: $events->sessionId(),
                exitCode: $exitCode,
                usage: $events->usage(),
                temporaryDirectory: $config->keepTemporaryFiles ? $directory : null,
            );
        } finally {
            $files = ['prompt.txt', 'events.jsonl', 'stderr.log', 'history.json'];
            if (!$config->keepTemporaryFiles) {
                array_push($files, 'response.json', 'output-schema.json');
            }
            $clean = true;
            foreach ($files as $file) {
                $path = $directory . '/' . $file;
                if ((file_exists($path) || is_link($path)) && !@unlink($path)) {
                    $clean = false;
                }
            }
            if (!$config->keepTemporaryFiles && !@rmdir($directory)) {
                $clean = false;
            }
            if (!$clean && isset($result)) {
                throw new ExecutionError('Falha ao remover arquivos temporários da chamada concluída.');
            }
        }
        return $result;
    }

    private function response(string $path): string
    {
        $stat = @lstat($path);
        if (!$stat || ($stat['mode'] & 0170000) !== 0100000 || $stat['nlink'] !== 1 || is_link($path)) {
            throw new ExecutionError('O Codex não forneceu um arquivo de resposta regular.');
        }
        $raw = @file_get_contents($path);
        if ($raw === false || !preg_match('//u', $raw)) {
            throw new ExecutionError('A resposta do Codex deve estar em UTF-8.');
        }
        if (str_starts_with($raw, "\xef\xbb\xbf")) {
            $raw = substr($raw, 3);
        }
        if (!preg_match('/\S/u', $raw)) {
            throw new ExecutionError('O Codex devolveu uma resposta vazia.');
        }
        return $raw;
    }

    private function invoke(
        PreparedCall $call,
        array $args,
        array $env,
        string $directory,
        CodexEvents $events,
        ?callable $isCancelled,
    ): int {
        // Descritores distintos evitam bloqueios com prompts e eventos maiores que um pipe.
        $stdin = $directory . '/prompt.txt';
        $stdout = $directory . '/events.jsonl';
        if (@file_put_contents($stdin, $call->prompt) !== strlen($call->prompt)) {
            throw new ExecutionError('Não foi possível preparar a entrada do Codex.');
        }
        $group = PHP_OS_FAMILY !== 'Windows' && is_executable('/usr/bin/setsid');
        if ($group) {
            array_unshift($args, '/usr/bin/setsid');
        }
        $descriptors = [
            ['file', $stdin, 'rb'],
            ['file', $stdout, 'wb'],
            ['file', $directory . '/stderr.log', 'wb'],
        ];
        $process = @proc_open($args, $descriptors, $pipes, $call->workingDirectory, $env, [
            'bypass_shell' => true, 'suppress_errors' => true,
        ]);
        if (!is_resource($process)) {
            throw new ExecutionError('Não foi possível iniciar o Codex CLI.');
        }

        $reader = @fopen($stdout, 'rb');
        try {
            if (!$reader) {
                throw new ExecutionError('Não foi possível ler os eventos do Codex.');
            }
            return $this->monitor($process, $reader, $call->timeoutSeconds, $events, $isCancelled);
        } catch (\Throwable $error) {
            $this->stop($process, $group);
            throw $error;
        } finally {
            if ($reader) {
                fclose($reader);
            }
            proc_close($process);
        }
    }

    private function monitor($process, $reader, float $seconds, CodexEvents $events, ?callable $isCancelled): int
    {
        $deadline = hrtime(true) + $seconds * 1e9;
        $status = proc_get_status($process);
        $events->emit('call.started', ['pid' => $status['pid']]);
        $pending = '';
        while (true) {
            if ($isCancelled !== null && $isCancelled()) {
                throw new ExecutionCancelledError('Execução do Codex cancelada.');
            }
            if (hrtime(true) >= $deadline) {
                throw new ExecutionTimeoutError('Tempo limite de execução do Codex excedido.');
            }
            // Antes do PHP 8.3, consultar novamente um processo encerrado perde o código de saída.
            if ($status['running']) {
                $status = proc_get_status($process);
            }
            $chunk = fread($reader, 65536);
            if ($chunk === false) {
                throw new ExecutionError('Falha ao ler os eventos do Codex.');
            }
            if ($chunk !== '') {
                $lines = explode("\n", $pending . $chunk);
                $pending = array_pop($lines);
                foreach ($lines as $line) {
                    $events->accept($line);
                }
            } elseif (!$status['running']) {
                if ($pending !== '') {
                    $events->accept($pending);
                }
                return $status['exitcode'];
            } else {
                usleep(25_000);
                fseek($reader, 0, SEEK_CUR);
            }
        }
    }

    /** Interrompe também os auxiliares do CLI e permite recolher o processo em caso de falha do callback. */
    private function stop($process, bool $group): void
    {
        $status = proc_get_status($process);
        if (!$status['running']) {
            return;
        }
        $pid = $status['pid'];
        if (PHP_OS_FAMILY === 'Windows') {
            $taskkill = getenv('SystemRoot') . '\\System32\\taskkill.exe';
            $this->killTree([$taskkill, '/PID', (string) $pid, '/T', '/F']);
        } elseif ($group) {
            if (function_exists('posix_kill')) {
                @posix_kill(-$pid, 9);
            } else {
                $this->killTree(['/bin/kill', '-9', '--', (string) -$pid]);
            }
        }
        if (proc_get_status($process)['running']) {
            @proc_terminate($process, 9);
        }
    }

    private function killTree(array $command): void
    {
        $null = PHP_OS_FAMILY === 'Windows' ? 'NUL' : '/dev/null';
        $descriptors = [['file', $null, 'rb'], ['file', $null, 'wb'], ['file', $null, 'wb']];
        $killer = @proc_open($command, $descriptors, $pipes, null, null, ['bypass_shell' => true]);
        if (!is_resource($killer)) {
            return;
        }
        $deadline = hrtime(true) + 5e9;
        while (proc_get_status($killer)['running']) {
            if (hrtime(true) >= $deadline) {
                @proc_terminate($killer, 9);
                break;
            }
            usleep(10_000);
        }
        proc_close($killer);
    }
}
