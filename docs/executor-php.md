# Executor de especialistas em PHP

`bigheads/executor` é uma biblioteca Composer para PHP 8.2 ou posterior. Lê diretamente os pacotes de especialistas, prepara uma chamada, valida a saída e retoma pausas. Cada execução corresponde a **um turno**. O consumidor decide quando executar o próximo turno, onde guardar a continuação e como apresentar mensagens.

A instalação PHP dispensa Python. As bibliotecas [PHP](../executor-php/src/) e [Python](executor.md) usam o mesmo catálogo, os mesmos estados de trabalho e o formato privado de continuação versão 1. A API PHP usa nomes em `camelCase`. Os campos JSON do especialista e do registro de retomada conservam os nomes em `snake_case`.

> [!NOTE]
> As duas bibliotecas seguem a [regra de evolução conjunta](evolucao-executores.md).

## Instalar

Na raiz do BigHeads, use `composer install` para desenvolver e testar. Em uma aplicação consumidora, configure o repositório VCS e instale a biblioteca. Os comandos abaixo acompanham a branch principal. Conserve o `composer.lock` da aplicação para fixar a revisão instalada.

```sh
composer config repositories.bigheads vcs git@github.com:rodrigogml/BigHeads.git
composer require bigheads/executor:dev-main
```

Em desenvolvimento, também é possível usar um repositório Composer do tipo `path` apontando para a raiz de um checkout local. O [manifesto](../composer.json) fica na raiz para permitir a instalação direta. O código PHP fica em `executor-php/src/`. A aplicação informa as raízes dos catálogos que deseja habilitar. A biblioteca aceita inclusive pacotes locais fora do repositório.

O transporte padrão requer `proc_open` habilitado e Codex CLI instalado e autenticado. No Windows, use `codex.exe`. A preparação, a validação e um transporte próprio podem ser usados sem instalar o CLI.

## Preparar e conferir o Discovery

Execute os exemplos a partir da raiz do BigHeads. Em outro projeto, ajuste o autoload, o catálogo e a pasta de trabalho. Esta primeira parte só lê o pacote e valida um exemplo.

```php
<?php
declare(strict_types=1);

require __DIR__ . '/vendor/autoload.php';

use BigHeads\Executor\BigHeadsExecutor;
use BigHeads\Executor\ExecutionContinuation;
use BigHeads\Executor\ExecutionRequest;
use BigHeads\Executor\ExecutorConfig;

$executor = new BigHeadsExecutor(new ExecutorConfig(
    catalogPaths: [__DIR__ . '/catalog'],
    executable: PHP_OS_FAMILY === 'Windows' ? 'codex.exe' : 'codex',
    supportedBlockTypes: ['text', 'question'],
    developerInstructions: ['Converse em português do Brasil.'],
));

$pedido = new ExecutionRequest(
    workId: 'discovery-briefing',
    specialistId: 'tlf-sdd-1-discovery-briefing',
    workingDirectory: __DIR__,
    inputs: ['project_root' => '.', 'request' => 'Organizar o atendimento na loja.'],
    allowedBlockTypes: ['text'],
);
$chamada = $executor->prepare($pedido);
$exemplo = $chamada->validate(
    '{"result":{"status":"needs_creator","message_to_creator":"Qual canal?"},"summary":"Pausa."}'
);
echo $exemplo->result->message_to_creator, PHP_EOL;
```

`$executor->catalog->listSpecialists()` lista os pacotes. `getSpecialist($id)->getWork($workId)` recupera um trabalho. Para usar um diretório explícito confiável, substitua `specialistId` por `specialistPath`. Um ID ambíguo exige corrigir as raízes ou selecionar o pacote explicitamente. O catálogo recusa pacotes com vínculos ou redirecionamentos nos arquivos inspecionados.

`prepare` fixa as instruções, os schemas, o modelo e as opções do turno. `inputSchema()` e `outputSchema()` devolvem cópias. Um plano só pode ser executado pela instância que o preparou. É possível passar diretamente um `ExecutionRequest` a `execute` para preparar e executar em uma operação.

> [!IMPORTANT]
> O padrão de acesso é `read-only`. Um trabalho que grava um documento precisa de um projeto autorizado e `sandbox: 'workspace-write'`. Executável, diretórios adicionais, ambiente, MCP, permissões e instruções de desenvolvimento pertencem à configuração de confiança. Passe conteúdo do usuário em `inputs` ou `prompt`. Reserve a chamada ao CLI para o processo que possui essas permissões.

## Executar e guardar uma pausa

A partir deste ponto, o transporte padrão inicia o Codex. Escolha o diretório do projeto consumidor antes de executar.

```php
$resultado = $executor->execute($chamada);

if ($resultado->continuation !== null) {
    $registroPrivado = $resultado->continuation->toJson();
}

switch ($resultado->status) {
    case 'needs_creator':
        $pergunta = $resultado->messageToCreator;
        break;
    case 'continue':
        $progresso = $resultado->summary;
        break;
    case 'completed':
        $entrega = [$resultado->outcome, $resultado->outputs];
        break;
    case 'failed':
        $impedimento = $resultado->reason;
        break;
}
```

`response` contém o documento validado como `stdClass` ou o texto do modo livre. `rawResponse` contém o texto entregue pelo transporte. `executionId` identifica o trabalho, `callId` identifica o turno e `sessionId` identifica a sessão do transporte. O resultado também informa `startedAt` e `finishedAt` em UTC, `durationSeconds`, `model`, `reasoningEffort`, `usage`, `exitCode` e `temporaryDirectory`.

### Retomar em outro processo

Guarde a continuação com o identificador da operação consumidora. Recrie o executor com a configuração de confiança da aplicação e leia o registro privado correspondente à pergunta respondida.

```php
$pausa = ExecutionContinuation::fromJson($registroPrivado);
if ($pausa->status === 'needs_creator') {
    $proximo = $executor->resume($pausa, creatorResponse: 'Por telefone.');
} else {
    $proximo = $executor->resume($pausa);
}
```

- Na mesma sessão, `needs_creator` recebe a resposta textual e os novos anexos. `continue` prossegue sem resposta humana. Nenhum dos dois estados dispara chamadas automaticamente.
- Para inspecionar o plano antes de executá-lo, use `prepareResume`. Se a sessão estiver indisponível, `reconstruct: true` solicita explicitamente outra sessão. O executor recompõe o contexto, os anexos, as entradas originais e, quando houver pergunta, a dupla `message_to_creator` e `creator_response`. Com `inputs`, o trabalho precisa declarar os dois campos para reconstruir uma pergunta.
- Para importar uma dupla externa em `inputs`, use `prepare($pedido, recovery: true)`. Uma chamada inicial comum rejeita os campos reservados.
- Ao restaurar o registro versão 1, conserve o mesmo pacote, versão e diretório e mantenha os anexos disponíveis. Trocar a linguagem do processo não transfere o estado do provedor para outra máquina.

> [!WARNING]
> `toJson()` e `toArray()` incluem caminhos, instruções e dados da conversa. Restaure somente registros privados confiáveis. Vincule a pausa à execução, ao usuário e ao projeto. A aplicação controla o consumo concorrente da pausa. Um resultado incerto após o envio requer verificar o que ocorreu antes de repetir o trabalho.

## Opções e mensagens

| Escolha | Comportamento |
| --- | --- |
| `inputs` | Objeto `stdClass` ou array associativo validado pelo schema do trabalho. Na raiz, `[]` representa um objeto vazio. Dentro de outro objeto, use `(object) []` para `{}` e `[]` para uma lista. Use `stdClass` para propriedades numéricas. |
| `prompt` | Texto livre. Escolha apenas uma fonte de entrada por chamada. |
| `structuredOutput` | Ativo por padrão. Em modo livre, a saída é texto UTF-8 e o estado e a continuação ficam nulos, mesmo se o texto parecer JSON. |
| `model`, `reasoningEffort`, `timeoutSeconds` | O pedido prevalece sobre os padrões do executor. Modelo e esforço omitidos ficam a cargo do CLI. O tempo padrão é 1.800 segundos. |
| `developerInstructions` | As listas da configuração e do pedido são somadas às instruções do pacote. |
| `additionalDirectories`, `attachments` | Diretórios adicionais permitidos e imagens do pedido. Caminhos relativos partem de `workingDirectory`. |
| `environment`, `mcpServers` | Variáveis que complementam o ambiente herdado e opções por servidor. Use arrays de escalares e subarrays. O executor não adiciona servidores automaticamente. |
| `skipGitRepoCheck` | Permite usar um diretório confiável fora de um repositório Git quando habilitado. |

O Discovery textual mantém `message_to_creator` como string e `allowedBlockTypes` do plano fica vazio. Um pacote com mensagem estruturada declara `version` e `blocks`. Cada variante de `blocks.items.anyOf` identifica o tipo por `type.const` ou `type.enum` unitário.

O executor seleciona a interseção entre catálogo, `supportedBlockTypes` da aplicação e `allowedBlockTypes` do pedido na ordem do catálogo. O padrão da aplicação é `['text']`. Uma lista explicitamente vazia para um pacote com blocos gera `ConfigurationError`. Na retomada, omitir a lista preserva a seleção anterior. Passar `allowedBlockTypes: ['text']` limita as próximas saídas e conserva a pergunta original inteira na entrada. O mesmo schema efetivo orienta geração e validação. A aplicação cuida da apresentação e do isolamento de conteúdo ativo.

## Transporte, eventos e erros

Implemente [ExecutionBackend](../executor-php/src/ExecutionBackend.php) e forneça `backend: $transporte` ao construtor de `BigHeadsExecutor` para substituir o CLI. O método `run` devolve [BackendResult](../executor-php/src/BackendResult.php) com o texto bruto e a identidade de sessão. O executor valida a saída inclusive para transportes próprios.

`execute` e `resume` aceitam `onEvent`, que recebe um `ExecutionEvent` com `type`, `callId` e `data`, e `isCancelled`, que consulta o pedido de cancelamento. O executor emite `call.prepared`, `call.completed` e `call.failed`. O CLI também emite `call.started`, `session.started` ou `session.resumed`, `usage.updated`, `tool.started`, `tool.completed` e `agent.message`. Eventos podem conter dados privados. Aguarde a resposta final validada antes de publicar o resultado.

O CLI recebe o prompt pela entrada padrão e o schema efetivo por arquivo em uma pasta exclusiva sob `temporaryDirectory` ou sob o diretório temporário do sistema. Os arquivos transitórios são removidos ao final. `keepTemporaryFiles: true` conserva o schema e a resposta para diagnóstico. A limpeza dos dados preservados cabe à aplicação. No cancelamento, o transporte usa `taskkill` no Windows. Em Unix, usa o grupo de processos quando há `/usr/bin/setsid` e mecanismo de sinalização disponível. Na ausência desses recursos, encerra o processo principal.

As exceções em `BigHeads\Executor\Exception` derivam de `BigHeadsError`. `CatalogError` e `ConfigurationError` indicam problemas de pacote e configuração. `InputValidationError` e `OutputValidationError` distinguem erros de contrato. `ExecutionError` cobre o transporte, inclusive `ExecutionTimeoutError`, `ExecutionCancelledError` e falhas de sessão. `SessionNotFoundError` indica ausência da sessão. `SessionMismatchError` indica divergência de identidade. Um `failed` emitido pelo especialista é um turno válido que termina com `call.completed`.

## Verificação

Na raiz do repositório, `composer test` executa a suíte PHPUnit sem Python e sem chamadas a modelos. O teste do CLI usa processos PHP locais. As duas suítes leem os [mesmos casos brutos de validação](../compatibility-tests/discovery.json), incluindo chaves repetidas, UTF-8 inválido e estados de trabalho.

Para verificar também a troca de pausas entre linguagens, instale as dependências da [biblioteca Python](executor.md) e execute `python compatibility-tests/check.py`. O teste usa transportes locais, passa uma pergunta do Python ao PHP e devolve uma continuação técnica ao Python para reconstrução. Essa etapa é opcional para consumidores PHP.
