<?php

declare(strict_types=1);

use BigHeads\Executor\BackendResult;
use BigHeads\Executor\BigHeadsExecutor;
use BigHeads\Executor\ExecutionBackend;
use BigHeads\Executor\ExecutionContinuation;
use BigHeads\Executor\ExecutorConfig;
use BigHeads\Executor\PreparedCall;

if (PHP_SAPI !== 'cli') {
    exit(1);
}
require dirname(__DIR__) . '/vendor/autoload.php';

// A entrada é produzida pelo teste local de compatibilidade no mesmo catálogo.
$state = ExecutionContinuation::fromJson(stream_get_contents(STDIN));
$transport = new class implements ExecutionBackend {
    public function run(
        PreparedCall $call,
        ExecutorConfig $config,
        ?callable $onEvent = null,
        ?callable $isCancelled = null,
    ): BackendResult {
        if ($call->sessionId !== 'original' || $call->prompt !== 'Sim, por telefone.') {
            throw new RuntimeException('A resposta não chegou à sessão original.');
        }
        return new BackendResult('{"result":{"status":"continue"},"summary":"Resposta recebida."}', 'original');
    }
};

$executor = new BigHeadsExecutor(new ExecutorConfig(catalogPaths: [dirname(__DIR__) . '/catalog']), $transport);
$result = $executor->resume($state, creatorResponse: 'Sim, por telefone.');
echo $result->continuation->toJson();
