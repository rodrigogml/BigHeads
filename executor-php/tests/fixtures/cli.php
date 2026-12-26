<?php

// Chamado pelo PHP CLI como "php exec ...". Não se comunica com provedor algum.
declare(strict_types=1);

function option(string $flag): ?string
{
    global $argv;
    $at = array_search($flag, $argv, true);
    return $at === false ? null : $argv[$at + 1];
}

function emit(string $type, array $data = []): void
{
    echo json_encode(['type' => $type, ...$data], JSON_THROW_ON_ERROR) . "\n";
    flush();
}

$mode = getenv('BH_TEST_MODE');
$response = option('--output-last-message');
$prompt = stream_get_contents(STDIN);
fwrite(STDERR, str_repeat('x', 80_000));
if (in_array($mode, ['failed', 'unknown', 'unknown_event'], true)) {
    if ($mode === 'unknown_event') {
        emit('turn.failed', ['error' => ['message' => 'Thread not found']]);
    }
    fwrite(STDERR, $mode === 'unknown' ? 'session not found' : 'mensagem de diagnóstico privada');
    exit(2);
}

echo "linha sem JSON\n[]\n";
emit('error', ['message' => 'Reconnecting']);
if ($mode !== 'unconfirmed') {
    emit('thread.started', ['thread_id' => getenv('BH_TEST_SESSION')]);
    emit('thread.started', ['thread_id' => getenv('BH_TEST_SESSION')]);
}
emit('item.started', ['item' => ['type' => 'reasoning']]);
if ($mode === 'sleep') {
    sleep(12);
}
if ($mode === 'turn_failed') {
    emit('turn.failed');
}
emit('item.started', ['item' => ['type' => 'mcp_tool_call', 'id' => 'tool-1']]);
emit('item.completed', ['item' => ['type' => 'mcp_tool_call', 'id' => 'tool-1']]);
emit('item.completed', ['item' => ['type' => 'agent_message', 'text' => str_repeat('x', 80_000)]]);
echo '{"type":"turn.completed","usage":{"input_tokens":42}}';

$history = dirname($response) . DIRECTORY_SEPARATOR . 'history.json';
$schema = option('--output-schema');
if ($mode === 'linked') {
    link(__FILE__, $response);
    exit(0);
}
$raw = match ($mode) {
    'missing' => null,
    'empty' => ' ',
    'encoding' => "invalid \xff",
    'text' => "\xef\xbb\xbfOlá, ação 👋\n",
    'continue' => '{"result":{"status":"continue"},"summary":"Dados privados de uma rodada anterior."}',
    'pause' => '{"result":{"status":"needs_creator","message_to_creator":"Posso continuar?"},"summary":"Aguardando."}',
    default => json_encode([
        'args' => $argv, 'prompt' => $prompt, 'cwd' => getcwd(),
        'schema' => $schema === null ? null : json_decode(file_get_contents($schema)),
        'history' => is_file($history) ? json_decode(file_get_contents($history)) : null,
    ], JSON_UNESCAPED_UNICODE | JSON_THROW_ON_ERROR),
};
if ($raw !== null) {
    file_put_contents($response, $raw);
}
