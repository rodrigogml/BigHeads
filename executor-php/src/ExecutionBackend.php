<?php

declare(strict_types=1);

namespace BigHeads\Executor;

interface ExecutionBackend
{
    /**
     * Executa exatamente um turno e confirma a sessão quando houver.
     * @param null|callable(ExecutionEvent):void $onEvent
     * @param null|callable():bool $isCancelled
     */
    public function run(
        PreparedCall $call,
        ExecutorConfig $config,
        ?callable $onEvent = null,
        ?callable $isCancelled = null,
    ): BackendResult;
}
