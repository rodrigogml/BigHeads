# Curadoria dos relatórios de revisão

O diretório de relatórios do SDD Implementation Review Task é `docs-tlf/task-reviews/` dentro de `project_root`. A análise de código, tarefas e demais insumos ocorre em modo somente leitura. A escrita autorizada desta revisão se limita ao relatório solicitado e à criação inicial de sua curadoria.

## Destino e autorização

1. Quando houver solicitação explícita para salvar, use `report_path` se informado. Para uma revisão de feature, o padrão é `docs-tlf/task-reviews/<feature>/review.md`. Para um backlog independente `tasks-<scope>.md`, use `docs-tlf/task-reviews/review-<scope>.md`. Para um backlog central ou outro destino sem feature identificada, derive um nome curto e inequívoco do caminho de origem, como `review-tasks.md` ou `review-operacoes-normalizacao.md`.
2. Confirme a raiz e os destinos resolvidos do diretório, do `AGENTS.md` e do Markdown a gravar. Confira links e redirecionamentos. Use caminhos efetivos dentro da área autorizada e reserve os arquivos de instrução à curadoria. Se `report_path` apontar para fora dessa área, solicite um destino válido. Leia as instruções aplicáveis e preserve uma curadoria existente. Se ela designar outro responsável ou houver conflito, encaminhe com `needs_creator` antes da gravação.
3. Confirme que a chamada atribuiu explicitamente o papel pelo nome e slug. Quando a gravação do relatório estiver autorizada e `docs-tlf/task-reviews/AGENTS.md` estiver ausente, prepare sua criação com o texto abaixo. Se o projeto exigir aprovação prévia da escrita, inclua o caminho e o conteúdo da curadoria na mesma aprovação. Antes de gravar, releia as instruções e respeite qualquer curadoria criada nesse intervalo.

## Gravação

1. Prepare o relatório integral antes de escrever. Se o destino já existir, confirme que pertence à revisão do mesmo backlog e escopo. A solicitação de gravar uma revisão inclui atualizar o relatório correspondente, conforme as permissões do projeto. Para arquivo de outra origem, conteúdo de escopo distinto ou vínculo incerto, peça um destino inequívoco. Se o conteúdo já corresponder ao relatório, preserve o arquivo e reporte `unchanged`.
2. Antes da primeira gravação autorizada do relatório, crie a curadoria se ainda não existir, em UTF-8 sem BOM e sem sobrescrever. Se outra gravação ocupar o destino durante a execução, releia a versão efetiva e reconfira a autorização e o vínculo antes de prosseguir. Preserve qualquer mudança concorrente que afete o relatório. Grave relatórios novos em UTF-8 sem BOM e preserve codificação e quebras de linha ao atualizar.
3. Releia o relatório gravado. Confirme conteúdo, caminho e curadoria esperada. Siga as regras de versionamento aplicáveis ao trabalho e informe se a execução criou a curadoria. Se a gravação falhar após criar a curadoria, informe esse estado na resposta.

## Conteúdo de `AGENTS.md`

```markdown
# Curadoria dos relatórios de revisão do backlog

Esta pasta e suas subpastas estão sob curadoria do especialista SDD Implementation Review Task (`tlf-sdd-11-implementation-review-task`).

Somente um agente no papel ativo desse especialista pode criar, editar, mover ou remover arquivos nesta pasta e em suas subpastas, inclusive este `AGENTS.md`.

O papel está ativo para a tarefa atual quando a chamada o atribui explicitamente com o nome e o slug acima e o agente segue o `specialist.md` correspondente e as referências obrigatórias do trabalho solicitado. A gravação do relatório exige uma solicitação explícita.

Os demais agentes podem consultar os arquivos e relatar divergências. Em caso de dúvida sobre o papel ativo ou a autorização para a alteração, encaminhe a solicitação ao curador.
```
