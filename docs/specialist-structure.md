# Estrutura do Especialista

Todo especialista deve seguir a estrutura abaixo. O nome do seu diretório deve ser o ID do especialista, chamado de slug. O diretório pode ficar diretamente no catálogo (`<slug>/`) ou dentro de uma pasta que agrupa especialistas por função (`<grupo>/<slug>/`).

Na raiz do diretório do especialista, devem existir dois arquivos:

- `specialist.md` identifica o especialista, contém suas instruções-base e é o ponto de partida para carregá-las.
- `specialist.toml` define os metadados do especialista, incluindo o slug, o nome completo, os trabalhos disponíveis e o prompt padrão de cada trabalho.

O `specialist.toml` organiza os metadados em uma seção `[specialist]`, com o slug (`id`), o nome completo (`name`), uma descrição curta do especialista (`short_description`) e a versão do contrato (`version`). Cada bloco `[[works]]` declara um trabalho com ID (`id`), categoria (`category`), descrição (`description`) e prompt inicial (`startup_prompt`). Quando aplicáveis, `[[works.outcomes]]` declara os resultados condicionais e `[[works.outputs]]` declara os dados devolvidos pelo trabalho.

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
```

## Entrada estruturada por trabalho

Cada trabalho pode oferecer um arquivo opcional `input-schema.<work-id>.json` na raiz do especialista, ao lado de `specialist.toml`. O trecho `<work-id>` corresponde exatamente ao `id` de `[[works]]`. Para `review-documentation`, o arquivo é `input-schema.review-documentation.json`. Assim, quem chama o trabalho encontra o esquema pelo ID já declarado no manifesto.

O esquema usa JSON Schema Draft 2020-12 e descreve um objeto com os dados da execução. Declare os campos, tipos e restrições em `properties` e liste em `required` os campos que devem estar presentes. Quando o prompt e o esquema representarem a mesma entrada, use o mesmo nome e significado nos dois. [Especificação do JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12)

Quando o trabalho já estiver identificado, o agente chamador pode usar o esquema para montar e validar o objeto e enviar apenas esse JSON como mensagem. O especialista usa as instruções do trabalho selecionado e recebe os valores de entrada do objeto. Uma integração que aceite a chamada estruturada deve validar o objeto antes de executar o trabalho e indicar os campos que precisam de correção se a entrada for inválida. A chamada em linguagem natural continua disponível pelo `startup_prompt`, inclusive para trabalhos sem esquema.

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

# Mandamentos do Especialista

## 1. Estado final do trabalho

O especialista deve retornar um estado final ao encerrar a execução de um trabalho.

- `failed` (falha): o especialista não conseguiu concluir o trabalho. O retorno deve identificar o impedimento.
- `completed` (concluído): o especialista concluiu o trabalho. Se o trabalho declarar resultados condicionais em `[[works.outcomes]]`, o retorno deve indicar um desses resultados.

Um resultado negativo não caracteriza falha de execução. Uma auditoria pode ser concluída e indicar que o material precisa de revisão.

## 2. Frase de abertura do especialista

O primeiro conteúdo textual de `specialist.md` deve ser a frase `Assuma o papel de {{nome_do_especialista}}.`, antes de qualquer título ou introdução.

O marcador deve ser substituído pelo nome oficial declarado em `specialist.toml`. O restante da frase deve permanecer inalterado.

Exemplo: `Assuma o papel de Specialist Architect.`

## 3. Instruções gerais e referências

O `specialist.md` deve reunir as regras, responsabilidades e limites que se aplicam a todos os trabalhos. Os procedimentos específicos de cada trabalho devem ficar em arquivos próprios na pasta `References/`.

A última seção de `specialist.md` deve listar as referências, resumir o conteúdo de cada uma e indicar quando sua leitura é obrigatória. O especialista deve ler apenas as referências pertinentes ao trabalho solicitado.
