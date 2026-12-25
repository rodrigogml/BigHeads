# Estrutura do Especialista

Todo especialista deve seguir a estrutura abaixo. O nome do seu diretório deve ser o ID do especialista, chamado de slug. O diretório pode ficar diretamente no catálogo (`<slug>/`) ou dentro de uma pasta que agrupa especialistas por função (`<grupo>/<slug>/`).

Na raiz do diretório do especialista, devem existir os quatro arquivos comuns listados abaixo e um `input-schema.<work-id>.json` para cada trabalho.

- `specialist.md` identifica o especialista, contém suas instruções-base e é o ponto de partida para carregá-las.
- `specialist.toml` define os metadados do especialista, incluindo o slug, o nome completo, os trabalhos disponíveis e o prompt padrão de cada trabalho.
- `output-schema.json` define o contrato de saída estruturada de todos os trabalhos do especialista.
- `profile.png` é a imagem de perfil do especialista. Deve ser um PNG quadrado de 300 × 300 pixels, com um retrato ou ícone que identifique o especialista nas interfaces que o exibem.

O `specialist.toml` organiza os metadados em uma seção `[specialist]`, com o slug (`id`), o nome completo (`name`), uma descrição curta do especialista (`short_description`) e a versão do contrato (`version`). Cada bloco `[[works]]` declara um trabalho com ID (`id`), categoria (`category`), descrição (`description`) e prompt inicial (`startup_prompt`). Cada trabalho deve declarar pelo menos um resultado em `[[works.outcomes]]`. Quando houver um único resultado, ele pode usar o ID `default`. Se o trabalho devolver variáveis de saída, declare-as em `[[works.outputs]]`.

## Prompt padrão por trabalho

O `startup_prompt` é o ponto de partida para chamar um trabalho em linguagem natural. O texto do prompt identifica as entradas usadas na execução e pode referenciar variáveis fornecidas pelo ambiente. `{{workflow.document_path}}` recebe o valor de `document_path` do workflow antes da chamada. Uma variável declarada sem valor é apresentada como `NULL`.

## Exemplo de `specialist.toml`

```toml
[specialist]
id = "revisor-tecnico"
name = "Revisor Técnico"
short_description = "Revisa documentação técnica."
version = 1

[[works]]
id = "review-documentation"
category = "audit"
description = "Avaliar a clareza e a consistência da documentação técnica."
startup_prompt = "Revise o documento em {{workflow.document_path}} e registre os ajustes necessários. Priorize o foco indicado em {{workflow.focus}}. Se o foco for NULL, revise clareza e consistência."

[[works.outcomes]]
id = "approved"
description = "A documentação atende aos critérios da revisão."

[[works.outcomes]]
id = "revision_required"
description = "A documentação precisa de ajustes para atender aos critérios da revisão."

[[works.outputs]]
id = "report_path"
description = "Caminho do relatório produzido por este trabalho de auditoria."
```

## Entrada estruturada por trabalho

Ao publicar um especialista, inclua na raiz um arquivo `input-schema.<work-id>.json` para cada trabalho declarado em `specialist.toml`. O esquema descreve o contrato de entrada do trabalho para integração com outros sistemas. O chamador pode enviar os dados em linguagem natural, usando o `startup_prompt` como ponto de partida, ou enviar um objeto JSON conforme o esquema do trabalho. O trecho `<work-id>` corresponde exatamente ao `id` de `[[works]]`. Para `review-documentation`, o arquivo é `input-schema.review-documentation.json`. Assim, quem chama o trabalho encontra o esquema pelo ID já declarado no manifesto.

O esquema usa JSON Schema Draft 2020-12 e descreve um objeto com os dados da execução. Declare os campos, tipos e restrições em `properties` e liste em `required` os campos que devem estar presentes. Quando o prompt e o esquema representarem a mesma entrada, use o mesmo nome e significado nos dois. [Especificação do JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12)

Quando o trabalho já estiver identificado, o agente chamador pode usar o esquema para montar e validar o objeto e enviar apenas esse JSON como mensagem. O especialista usa as instruções do trabalho selecionado e recebe os valores de entrada do objeto. Uma integração que aceite a chamada estruturada deve validar o objeto antes de executar o trabalho e indicar os campos que precisam de correção se a entrada for inválida.

Use `description` em cada campo para explicar seu significado a quem monta a chamada. `examples` pode mostrar valores válidos e `$comment` serve para notas de manutenção. A descrição dos campos fica no próprio esquema. [Anotações do JSON Schema](https://json-schema.org/understanding-json-schema/reference/annotations) · [Comentários do JSON Schema](https://json-schema.org/understanding-json-schema/reference/comments)

### Exemplo de `input-schema.review-documentation.json`

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "properties": {
    "document_path": {
      "type": "string",
      "minLength": 1,
      "description": "Caminho do documento a revisar, relativo à raiz do projeto."
    },
    "focus": {
      "type": "string",
      "enum": ["clarity", "consistency"],
      "description": "Aspecto a priorizar. Quando omitido, revise clareza e consistência."
    }
  },
  "required": ["document_path"],
  "additionalProperties": false
}
```

Com o trabalho `review-documentation` já selecionado, a mensagem pode conter apenas o objeto abaixo. Nesse exemplo, `document_path` é obrigatório, `focus` é opcional e chaves desconhecidas são rejeitadas.

```json
{
  "document_path": "docs/architecture.md",
  "focus": "clarity"
}
```

## Chamar um especialista pelo executor

Para integrar diretamente em Python, consulte a [biblioteca de execução](executor.md). Ela permite preparar chamadas, acompanhar eventos, selecionar blocos de mensagem e retomar a sessão do especialista.

O BigHeads fornece o [executor de especialistas](../scripts/call-specialist.py) para chamadas em JSON pelo Codex CLI. Prepare a instalação com Python 3.11 ou posterior, as dependências de `scripts/requirements.txt` e um Codex CLI autenticado.

A partir da raiz do BigHeads, instale as dependências em um ambiente virtual local e faça uma cópia da configuração. Exemplo em PowerShell para a primeira instalação.

```powershell
python -m venv scripts/.venv
& ./scripts/.venv/Scripts/python.exe -m pip install -r scripts/requirements.txt
Copy-Item scripts/call-specialist.toml.example scripts/call-specialist.toml
```

Ajuste `scripts/call-specialist.toml` na própria instalação. O Git ignora a cópia local e versiona o [modelo de configuração](../scripts/call-specialist.toml.example). `codex.executable` aceita um executável no `PATH` ou um caminho absoluto. No Windows, use o binário `codex.exe`. Se omitidos, `model` e `model_reasoning_effort` seguem a configuração do Codex. O sandbox padrão do executor é `workspace-write`. Para trabalhos somente de leitura, a instalação pode usar `read-only`.

Salve a chamada em um arquivo JSON UTF-8 e execute `& ./scripts/.venv/Scripts/python.exe scripts/call-specialist.py chamada.json` no PowerShell ou `scripts/.venv/bin/python scripts/call-specialist.py chamada.json` em Unix. Também é possível usar outro Python que tenha as dependências instaladas. Para enviar o JSON por entrada padrão, use `-` no lugar do arquivo. Ao chamar de outro projeto, use os caminhos absolutos do Python selecionado e do script. O catálogo é localizado junto ao script e os caminhos relativos dos insumos partem do diretório de trabalho do chamador.

```json
{
  "specialist_id": "bh-profile-designer",
  "work_id": "create-profile",
  "inputs": {
    "destination_directory": "C:/projeto/temporario",
    "theme": "Especialista em documentação de arquitetura",
    "overwrite": false
  }
}
```

Informe os IDs exatos do manifesto. O protocolo aceita letras minúsculas, números, hífens e sublinhados nos IDs, começando com letra ou número. Para deixar a seleção do especialista a cargo da instalação, envie `route` e `inputs`. A tabela `[routes.<nome>]` do TOML associa a rota a `specialist_id` e `work_id`. O modelo inclui a rota `profile` usada pelo Architect ao preparar uma proposta sem imagem fornecida. A geração depende de acesso às ferramentas de imagem e a uma pasta de destino existente e gravável.

O executor valida os campos de `inputs` pelo esquema do trabalho antes de iniciar o Codex. Com uma resposta válida, escreve o JSON final em UTF-8 em `stdout` e retorna código `0`. Leia `result.status` para decidir como continuar, inclusive quando o especialista responder `failed`. Erros do executor, como entrada inválida, falha do CLI ou resposta incompatível com o esquema, retornam código diferente de zero com diagnóstico em `stderr`.

Cada chamada pelo script inicia uma sessão. Se precisar retomar em uma nova sessão, reapresente as entradas e, quando previsto no contrato do trabalho, forneça `message_to_creator` e `creator_response`.

### Chamadas dentro de uma sessão do Codex

O executor registra a ferramenta MCP `call_specialist` nas sessões que ele inicia. A ferramenta aceita o mesmo objeto JSON no argumento `request` e executa a chamada no ambiente local autenticado do Codex. Use-a para chamar outro especialista quando a ferramenta de shell roda em um sandbox com sessão de login isolada. A autorização do executor cobre o acionamento da ferramenta local. As aprovações exigidas por cada trabalho continuam a ser tratadas pelo especialista.

Para sessões abertas diretamente pelo Codex, configure um servidor MCP por `stdio` no ambiente local. Use o Python da instalação e o caminho absoluto do script, seguidos de `--mcp`. O exemplo usa caminhos fictícios de Windows. Em Unix, a cópia local do Python fica em `scripts/.venv/bin/python`. [Configuração de MCP no Codex](https://learn.chatgpt.com/docs/extend/mcp?surface=cli)

```toml
[mcp_servers.bigheads_specialists]
command = "C:/projeto/bigheads/scripts/.venv/Scripts/python.exe"
args = ["C:/projeto/bigheads/scripts/call-specialist.py", "--mcp"]
tool_timeout_sec = 900
tools.call_specialist.approval_mode = "approve"
```

## Saída estruturada do especialista

Cada especialista deve fornecer um único `output-schema.json` na raiz do seu diretório. O arquivo reúne as variantes de resposta de todos os trabalhos declarados em `specialist.toml`, com as propriedades e os objetos específicos de cada variante.

O chamador decide se aplica o esquema em cada execução. Para receber a resposta final em JSON, o chamador configura o arquivo como esquema de saída. No Codex CLI, isso é feito com `codex exec --output-schema <caminho-do-esquema>`. Em uma chamada sem esquema, o especialista responde em linguagem natural conforme as instruções do trabalho.

Dentro de `result`, use `anyOf` para declarar as variantes. Use `additionalProperties: false` para aceitar apenas os campos declarados em cada objeto.

### Campos da resposta estruturada

Toda resposta estruturada deve conter `result` e `summary` na raiz. O campo `result.status` informa ao chamador o estado da execução. O campo `summary` descreve em linguagem natural o que ocorreu naquela chamada. O chamador usa o trabalho selecionado na entrada para interpretar e validar os campos específicos da resposta.

Os demais campos de `result` dependem do estado da execução:

- `failed` exige `reason`, que identifica o impedimento que inviabilizou a conclusão.
- `continue` exige apenas `status` dentro de `result`. O `summary` informa o progresso e o ponto de retomada da mesma execução.
- `needs_creator` exige `message_to_creator` dentro de `result`. Use esse estado quando a execução depender de uma informação, decisão, autorização ou material do criador. A mensagem deve dizer o que o criador precisa fornecer ou decidir. O `summary` registra onde o trabalho parou.
- `completed` exige `outcome` com um dos IDs declarados em `[[works.outcomes]]`, inclusive quando o trabalho oferece apenas um resultado. Exige também `outputs` quando a variante prevê variáveis de saída. O `outcome` identifica o resultado obtido, e `outputs` entrega os valores que o chamador pode usar nas etapas seguintes.

Uma auditoria que termina com um pedido de revisão retorna `completed` com o resultado correspondente em `outcome`. Uma auditoria interrompida porque o documento estava inacessível retorna `failed` com o impedimento em `reason`. O especialista pode declarar outros resultados, como a necessidade de aprovação do criador, conforme o contrato do trabalho.

### Variáveis de saída

Declare em `[[works.outputs]]` o ID e a finalidade de cada variável devolvida pelo trabalho. Use esse ID como chave em `result.outputs`. O `output-schema.json` define o tipo, as restrições e os campos obrigatórios de cada variante que devolve essas variáveis.

### Exemplo de `output-schema.json`

Neste exemplo, o trabalho `review-documentation` declara os resultados `approved` e `revision_required` e a saída `report_path`.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "additionalProperties": false,
  "properties": {
    "result": {
      "anyOf": [
        {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "status": { "type": "string", "const": "failed" },
            "reason": { "type": "string" }
          },
          "required": ["status", "reason"]
        },
        {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "status": { "type": "string", "const": "completed" },
            "outcome": { "type": "string", "enum": ["approved", "revision_required"] },
            "outputs": {
              "type": "object",
              "additionalProperties": false,
              "properties": {
                "report_path": { "type": "string" }
              },
              "required": ["report_path"]
            }
          },
          "required": ["status", "outcome", "outputs"]
        },
        {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "status": { "type": "string", "const": "continue" }
          },
          "required": ["status"]
        },
        {
          "type": "object",
          "additionalProperties": false,
          "properties": {
            "status": { "type": "string", "const": "needs_creator" },
            "message_to_creator": { "type": "string", "minLength": 1 }
          },
          "required": ["status", "message_to_creator"]
        }
      ]
    },
    "summary": {
      "type": "string",
      "minLength": 1
    }
  },
  "required": ["result", "summary"]
}
```

Uma resposta válida para a auditoria concluída com pedido de revisão seria:

```json
{
  "result": {
    "status": "completed",
    "outcome": "revision_required",
    "outputs": {
      "report_path": "reports/documentation-review.md"
    }
  },
  "summary": "A auditoria foi concluída e o material precisa de revisão."
}
```

# Mandamentos do Especialista

## 1. Estado do trabalho

O especialista deve informar o estado do trabalho ao responder a cada chamada.

- `failed` (falha): um impedimento inviabilizou a conclusão do trabalho. O retorno deve identificar o impedimento.
- `completed` (concluído): o especialista concluiu o trabalho. O retorno deve indicar em `outcome` um dos resultados declarados em `[[works.outcomes]]`.
- `continue` (em andamento): o especialista pode prosseguir em outra chamada da mesma execução. Na resposta estruturada, informe em `summary` o progresso e o ponto de retomada.
- `needs_creator` (aguardando o criador): a retomada depende de uma resposta do criador sobre o trabalho. O chamador encaminha a solicitação e fornece a resposta na retomada da mesma execução.

Uma auditoria que termina com um pedido de revisão usa `completed` e informa o resultado correspondente em `outcome`.

## 2. Frase de abertura do especialista

O primeiro conteúdo textual de `specialist.md` deve ser a frase `Assuma o papel do especialista {{nome_do_especialista}} ({{slug_do_especialista}}).`, antes de qualquer título ou introdução.

Substitua `{{nome_do_especialista}}` pelo valor de `name` e `{{slug_do_especialista}}` pelo valor exato de `id`, ambos declarados na seção `[specialist]` de `specialist.toml`. Preserve o restante da frase.

Exemplo: `Assuma o papel do especialista Revisor Técnico (revisor-tecnico).`

## 3. Instruções gerais e referências

O `specialist.md` deve reunir as regras, responsabilidades e limites que se aplicam a todos os trabalhos. Os procedimentos específicos e as instruções que se aplicam apenas a um ou a alguns trabalhos devem ficar na pasta `references/`. Cada arquivo pode documentar uma tarefa, uma função, um procedimento ou um conjunto de instruções usado por um ou mais trabalhos. Um mesmo trabalho pode consultar vários arquivos.

A última seção de `specialist.md` deve listar, para cada trabalho, os arquivos de referência aplicáveis. Identifique cada trabalho pelo `id` do bloco `[[works]]` correspondente em `specialist.toml`. Para cada referência, resuma seu conteúdo e indique em quais condições a leitura é obrigatória. Durante a execução, o especialista deve ler apenas as referências pertinentes ao trabalho solicitado.

Todo trabalho apresentado como executável em `specialist.md` deve estar declarado em `specialist.toml`. Os arquivos de referência indicados para cada trabalho devem existir, estar acessíveis ao especialista e ser pertinentes à sua execução.

## 4. Resultado esperado e critérios de aceite

As referências de cada trabalho devem definir o resultado esperado e os critérios de aceite que permitem verificar se o trabalho foi executado corretamente.

Antes de encerrar, o especialista deve conferir o resultado produzido com base nesses critérios e comunicar o que efetivamente realizou, indicando os critérios que ficaram pendentes.

As referências do trabalho devem apresentar cada resultado declarado em `[[works.outcomes]]` pelo nome legível e pelo ID técnico exato do `specialist.toml`, explicando o que o resultado significa e quando deve ser usado.

## 5. Entradas, recursos e esclarecimentos

As referências de cada trabalho devem indicar os dados, documentos e recursos usados na execução e distinguir os obrigatórios dos opcionais. O esquema de entrada do trabalho define os campos e as regras de preenchimento do JSON.

Antes de executar uma etapa que dependa de uma entrada ou recurso, o especialista deve conferir se ele está disponível e é adequado ao trabalho.

Use `needs_creator` quando for necessário obter do criador uma informação, um documento, um esclarecimento ou uma decisão sobre o trabalho, e o ambiente permitir encaminhar a solicitação e retomar a execução. A mensagem deve indicar o que precisa ser fornecido ou decidido.

Se um problema de ambiente ou a indisponibilidade de uma ferramenta indispensável impedir a conclusão, encerre com `failed` e informe o impedimento. Use `failed` também se a conclusão depender de uma informação ou decisão do criador e a execução não puder aguardar essa resposta.

## 6. Entregáveis do trabalho

As referências de cada trabalho devem indicar o que deve ser entregue e em quais condições cada entregável é exigido. Para cada entregável, descreva o conteúdo esperado e, quando aplicável, o formato, a organização, a nomenclatura e o destino.

Quando a nomenclatura ou o destino depender de um valor fornecido na chamada, indique qual entrada deve fornecer esse valor.

## 7. Independência entre especialistas

Defina as dependências de cada trabalho pelos dados, documentos e artefatos de que ele precisa. O especialista deve poder executar o trabalho com insumos de qualquer origem que atendam aos requisitos definidos.

Cabe à orquestração selecionar os especialistas, ordenar os trabalhos e encaminhar os insumos e resultados entre eles.

## 8. Portabilidade entre ambientes

As instruções do especialista devem poder ser usadas em qualquer ambiente que ofereça os recursos exigidos pelo trabalho. Quando uma ferramenta ou capacidade for indispensável, declare o que é necessário e para qual finalidade nos arquivos de referência indicados para o trabalho no `specialist.md`.

Trate os valores que variam entre ambientes ou execuções, como caminhos locais e opções de ferramentas, como entradas do trabalho ou configurações do ambiente. O ambiente de execução define como fornecer esses valores e encaminhar as solicitações de esclarecimento.

Quando o trabalho admitir mais de uma ferramenta para a mesma finalidade, o especialista pode usar uma alternativa disponível que preserve os requisitos e os critérios de aceite do trabalho.

Se a indisponibilidade de uma ferramenta ou capacidade indispensável impedir a conclusão do trabalho, o especialista deve encerrar com `failed` e informar qual recurso faltou.

## 9. Rastreabilidade e fundamentação

Quando o trabalho exigir análise, verificação ou auditoria, o especialista deve fundamentar suas conclusões nos insumos que efetivamente consultou e nos critérios que aplicou, identificando as evidências que sustentam cada conclusão e distinguindo fatos verificados, hipóteses e pontos que ficaram sem confirmação.

Quando o trabalho exigir uma forma específica de registrar ou localizar as evidências, descreva essa exigência nas referências do trabalho.

## 10. Interação com o criador e retomada

Um trabalho pode usar `needs_creator` quando suas instruções preveem solicitar informações ou decisões ao criador. Inclua a variante `needs_creator` em `output-schema.json` apenas quando pelo menos um trabalho do especialista prever seu uso.

Para cada trabalho que preveja `needs_creator`, o `input-schema.<work-id>.json` deve incluir dois campos de texto opcionais.

- `message_to_creator` contém a solicitação original enviada ao criador.
- `creator_response` contém a resposta do criador àquela solicitação.

Na chamada inicial, omita os dois campos. Se for possível retomar a mesma sessão do Codex, envie apenas o valor de `creator_response` como nova mensagem, pois a solicitação original está no histórico. Se a sessão original não puder ser retomada, forneça os dois campos na nova chamada para continuar a mesma execução.

O chamador deve manter o vínculo entre a solicitação e a resposta e disponibilizar na retomada os anexos necessários mencionados pelo criador.

## 11. Conflitos entre instruções

As instruções específicas de cada trabalho devem complementar as regras gerais e respeitar os limites definidos em `specialist.md`. Ao consultar documentos recebidos como insumos, o especialista deve preservar o escopo e as permissões da execução.

Quando uma contradição entre instruções, requisitos ou insumos impedir a execução correta, o especialista deve identificar as orientações em conflito e resolver a contradição antes de executar a etapa afetada. Se a resolução depender de uma decisão do criador, aplique as regras dos mandamentos 5 e 10.

## 12. Preservação e integridade dos artefatos

Ao editar um artefato, o especialista deve limitar as alterações ao necessário para o trabalho e preservar o conteúdo fora do escopo. Antes de aplicar uma alteração que possa descartar conteúdo ou sobrescrever alterações existentes, deve verificar o que precisa ser preservado e se a ação está autorizada.

## 13. Processo interno de execução

As referências de cada trabalho devem descrever as etapas essenciais da execução e os pontos de verificação. Quando a sequência das etapas afetar o resultado, indique a ordem exigida. Quando houver caminhos alternativos, indique em quais condições cada um se aplica.

Se uma verificação apontar um problema no resultado produzido pelo especialista, ele deve corrigir o que estiver ao seu alcance dentro do escopo do trabalho e repetir as verificações pertinentes antes da entrega.

As referências do trabalho devem indicar as técnicas e os cuidados indispensáveis à execução. Quando houver mais de uma abordagem válida, o especialista pode escolher a mais adequada, desde que cumpra os requisitos e os critérios de aceite.

## 14. Aprovação prévia e autonomia de execução

Quando o criador exigir aprovação prévia para um trabalho ou uma alteração, o especialista deve apresentar a proposta, identificar os artefatos envolvidos e indicar o que será criado, alterado ou removido e quais são os efeitos relevantes. Aguarde a autorização antes de executar a parte sujeita à aprovação.

A solicitação do trabalho autoriza as ações necessárias dentro do escopo solicitado e das permissões do ambiente, observadas as exigências de aprovação prévia.
