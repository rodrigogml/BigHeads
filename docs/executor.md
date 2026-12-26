# Executor de especialistas

> [!NOTE]
> Este guia cobre a implementação Python. Para usar o mesmo catálogo em PHP sem instalar Python, consulte o [executor PHP via Composer](executor-php.md).
> As duas bibliotecas seguem a [regra de evolução conjunta](evolucao-executores.md).

A biblioteca opcional `bigheads-executor` prepara um trabalho do catálogo, executa um turno e valida a resposta. A aplicação escolhe o próximo turno, exibe as mensagens e guarda as pausas. Cada chamada executa o especialista uma vez, inclusive quando ele responde `continue`.

Para executar via JSON ou servir a ferramenta MCP, consulte [o adaptador de linha de comando](specialist-structure.md#chamar-um-especialista-pelo-executor). Ele usa a mesma biblioteca a partir do repositório e conserva o formato de entrada e saída do script.

## Preparar o Discovery Briefing

Use Python 3.11 ou posterior. Na raiz do BigHeads, instale a biblioteca com `python -m pip install ./executor`. O catálogo permanece em disco, separado do pacote Python. O exemplo parte dessa raiz e considera um projeto vizinho chamado `calculadora`, já existente.

```python
from pathlib import Path
from bigheads import BigHeadsExecutor, ExecutionRequest, ExecutorConfig

executor = BigHeadsExecutor(ExecutorConfig(
    catalog_paths=(Path("catalog"),),
    executable="codex",  # No Windows, use o binário codex.exe.
    sandbox="workspace-write",
    supported_block_types=("text", "question"),
    developer_instructions=("Converse em português do Brasil.",),
))

pedido = ExecutionRequest(
    specialist_id="tlf-sdd-1-discovery-briefing",
    work_id="discovery-briefing",
    working_directory=Path("../calculadora"),
    inputs={
        "project_root": ".",
        "request": "Calculadora financeira para desktop e console.",
    },
    allowed_block_types=("text",),
)
chamada = executor.prepare(pedido)
print(chamada.specialist_name, chamada.work_id, chamada.allowed_block_types)
```

`prepare` lê o pacote, verifica os caminhos e as entradas e fixa as instruções, o prompt e os schemas em memória. Não inicia o Codex nem grava arquivos. `chamada.input_schema` e `chamada.output_schema` devolvem cópias. Para descobrir os trabalhos disponíveis use `executor.catalog.list_specialists()` ou `executor.catalog.get_specialist(id).works`. IDs ambíguos em catálogos diferentes causam erro.

| Objeto | Decisões da aplicação |
| --- | --- |
| `ExecutorConfig` | Catálogos, executável, modelo, esforço, permissões, ambiente, servidores MCP e padrões de saída. São valores de confiança da aplicação. |
| `ExecutionRequest` | Especialista por `specialist_id` ou `specialist_path`, trabalho, diretório, entrada, imagens e opções daquele turno. |
| `PreparedCall` | Permite inspecionar a chamada antes de executá-la com a mesma instância, ou validar uma resposta externa com `validate(texto)`. |
| `ExecutionResult` | Reúne a resposta, os dados do transporte e a continuação quando o trabalho pausa. |

`model`, `reasoning_effort`, `timeout_seconds` e `structured_output` da solicitação têm precedência sobre os padrões do executor. Modelo e esforço omitidos ficam a cargo do CLI. As `developer_instructions` da configuração e da solicitação são somadas às instruções do pacote. Mantenha o texto do usuário em `inputs` ou `prompt`.

> [!IMPORTANT]
> O padrão da biblioteca é `read-only`. O exemplo habilita `workspace-write` porque o Discovery pode salvar o briefing após aprovação do criador. O script conserva seu padrão histórico `workspace-write`. A aplicação deve selecionar diretórios, executável, ambiente e permissões. `additional_directories` concede acesso adicional pelo CLI. Aceite `specialist_path` apenas para pacotes confiáveis.

## Executar um turno

Para o transporte padrão, instale e autentique o Codex CLI. O projeto deve ser aceito pelo CLI. O consumidor pode optar por `skip_git_repo_check=True` para um diretório de confiança fora do Git.

```python
resultado = executor.execute(chamada)
if resultado.status == "needs_creator":
    print(resultado.message_to_creator)
    registro = resultado.continuation.to_dict()
elif resultado.status == "continue":
    print(resultado.summary)
    registro = resultado.continuation.to_dict()
elif resultado.status == "completed":
    print(resultado.outcome, resultado.outputs)
elif resultado.status == "failed":
    print(resultado.reason)
```

`execute(pedido)` também prepara e executa em uma operação. `resultado.response` é o documento do especialista ou o texto em modo livre. `raw_response` preserva a resposta textual do transporte. Os campos `started_at` e `finished_at` usam UTC. `duration_seconds` mede o tempo com relógio monotônico. O resultado também informa modelo e esforço solicitados, código de saída e uso de tokens quando disponível.

| Entrada | Saída estruturada, padrão | `structured_output=False` |
| --- | --- | --- |
| `inputs` | Objeto validado pelo schema do trabalho e resposta BigHeads validada | Objeto validado e resposta livre |
| `prompt` | Mensagem natural e resposta BigHeads validada | Mensagem e resposta livres |

Escolha exatamente uma entrada. Em modo livre, o executor dispensa `--output-schema`, devolve o texto e deixa `status` e `continuation` vazios, mesmo que o texto pareça JSON. O `--json` do CLI transporta eventos de execução independentemente do formato da resposta.

## Retomar uma entrevista

`execution_id` acompanha o trabalho. `call_id` identifica cada turno preparado. `session_id` identifica a sessão do transporte e pode mudar em uma reconstrução. Persista `registro` de forma privada associado ao projeto e ao usuário. A aplicação controla a concorrência e evita consumir a mesma pausa duas vezes.

```python
from bigheads import ExecutionContinuation

pausa = ExecutionContinuation.from_dict(registro)
if pausa.status == "needs_creator":
    resposta = input("Sua resposta > ")
    proximo = executor.resume(pausa, creator_response=resposta)
else:
    proximo = executor.resume(pausa)  # continue
```

Na mesma sessão, `needs_creator` envia somente a resposta textual do criador e as novas imagens de `attachments`. `continue` pede ao especialista que prossiga sem resposta do criador. `completed` e `failed` encerram o trabalho. Use `prepare_resume` quando precisar inspecionar o próximo turno antes de executá-lo.

Uma sessão indisponível pode produzir `SessionNotFoundError`. O executor nunca repete o trabalho automaticamente. Se decidir abrir outra sessão, use `reconstruct=True` na retomada. A biblioteca recompõe as entradas originais, a pergunta pendente e a resposta. Para `continue` recupera o ponto de retomada pelo resumo. O transporte padrão disponibiliza os turnos anteriores em um arquivo temporário de contexto. Mantenha os anexos originais acessíveis.

Em chamadas com `inputs`, a reconstrução de uma pergunta exige que o schema de entrada aceite `message_to_creator` e `creator_response`. Alguns pacotes permitem a pausa apenas na sessão original. Para importar uma pergunta e resposta externas, use `prepare(pedido, recovery=True)` com a dupla em `inputs`. A chamada inicial comum rejeita esses campos.

> [!WARNING]
> Restaure apenas registros de um armazenamento confiável. Eles incluem caminhos, instruções da solicitação, entradas e conversas. A configuração de ambiente do executor fica fora do registro. A biblioteca confere o ID, diretório e versão do especialista ao retomar. Uma sessão divergente gera `SessionMismatchError`.

## Selecionar blocos da mensagem

O Discovery publicado com `message_to_creator` textual continua retornando uma string. Nesse caso `chamada.allowed_block_types` fica vazio. A biblioteca também aceita pacotes que declaram uma mensagem com `version` e `blocks`. Cada alternativa de `blocks.items.anyOf` identifica um tipo com `type.const` ou `type.enum` de um elemento.

Quando o pacote declara blocos, o executor calcula a interseção dos tipos publicados, de `supported_block_types` da aplicação e de `allowed_block_types` da solicitação. Mantém a ordem do schema. O padrão da aplicação é `("text",)`. A solicitação pode restringir a lista. Uma interseção vazia gera `ConfigurationError` antes do processo.

Por exemplo, se o pacote oferecer `text`, `question` e `html`, a configuração acima admite os dois primeiros. O pedido limita a mensagem a `text`. O mesmo schema efetivo orienta a geração e a validação local. Ao mudar de canal em `resume`, a nova seleção vale para as próximas saídas. O schema de entrada permanece integral para receber perguntas já feitas. Os arquivos publicados permanecem intactos.

> [!NOTE]
> O executor entrega dados. A apresentação dos blocos e o isolamento de conteúdo ativo cabem à aplicação. Só habilite os tipos que ela consegue tratar.

## Transporte, arquivos e diagnóstico

- O CLI recebe o prompt pela entrada padrão, as instruções por configuração e o schema efetivo em um diretório exclusivo por chamada. `temporary_directory` define a pasta base. Por padrão o sistema escolhe essa pasta e o executor remove os temporários ao terminar. `keep_temporary_files=True` preserva a pasta de diagnóstico com a resposta e o schema quando gerados. O consumidor assume a limpeza.
- `environment` complementa o ambiente herdado. `mcp_servers` recebe uma configuração por servidor. A biblioteca não adiciona servidores por conta própria. O script registra `call_specialist` e lê `supported_block_types` e `timeout_seconds` de `[codex]` no [TOML local](../scripts/call-specialist.toml.example).
- Passe `on_event` para acompanhar `call.prepared`, `call.started`, `session.started` ou `session.resumed`, eventos de ferramentas, mensagens, uso e término. O callback é síncrono. Trate suas falhas localmente e evite gravar conteúdo sensível dos eventos. Passe um `threading.Event` em `cancel_event` para solicitar cancelamento. O limite padrão é de 1.800 segundos por turno.
- `BigHeadsError` agrupa erros técnicos, incluindo `InputValidationError`, `OutputValidationError`, `ExecutionTimeoutError` e `ExecutionCancelledError`. Um `failed` validado pertence ao trabalho e gera `call.completed`. Um erro técnico durante a execução gera `call.failed`. Falhas durante a preparação ocorrem antes dos eventos.
- Para outro transporte, forneça `backend=` ao criar o executor. Implemente `ExecutionBackend.run(call, config, *, on_event, cancel_event)` e devolva `BackendResult` com o texto final e os metadados da sessão. O executor aplica a mesma validação e monta a continuação.

## Verificação local

Após instalar a biblioteca, execute `python -m unittest discover -s executor/tests` na raiz do BigHeads. Durante o desenvolvimento use `python -m pip install -e ./executor` para que os testes acompanhem o código local. A suíte usa os contratos em disco, exemplos de blocos em memória e subprocessos simulados, sem chamar modelos.
