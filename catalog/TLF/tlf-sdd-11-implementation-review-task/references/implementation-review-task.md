# Implementation Review Task

Revise o status de um backlog, a prontidão para execução e a correspondência entre as marcações e o trabalho entregue. Entregue o relatório completo em Markdown na resposta. Use a [curadoria de relatórios](reports-curation.md) quando a chamada solicitar gravação.

## 1. Identificar projeto e backlog

Resolva `project_root` a partir do diretório de trabalho quando relativo. Leia as instruções do projeto consumidor e dos módulos pertinentes. Identifique o tipo de projeto pelo README, estrutura, manifestos e documentação.

| Tipo | Evidência pertinente |
|------|---------------------|
| Documentação | Arquivos Markdown, UCs, ADRs, links e conteúdo que satisfaça a tarefa. |
| Código | Implementação observável, arquivos de testes, resultados de build, testes registrados e histórico pertinente. |
| Misto | Evidências do código e da documentação conforme o escopo da tarefa. |

- `tasks_path` identifica explicitamente o Markdown existente dentro de `docs-tlf/tasks/`. Resolva o caminho absoluto ou relativo a `project_root` e confirme que o destino efetivo permanece nessa área. Quando houver `feature_short_name`, confirme que o arquivo corresponde à feature indicada.
- Para `feature_short_name` sem caminho explícito, procure `docs-tlf/tasks/<feature-short-name>/tasks.md`. O identificador usa de duas a quatro palavras em kebab-case ASCII.
- Sem esses campos, procure, nessa ordem, `docs-tlf/tasks/*/tasks.md`, `docs-tlf/tasks/tasks.md` e `docs-tlf/tasks/tasks-*.md`. Use o contexto do pedido para escolher o backlog coerente. Liste os candidatos e consulte o criador quando a seleção for ambígua. Destinos alternativos dentro da curadoria podem ser indicados em `tasks_path`.
- `request` acrescenta foco ou identifica a feature, o módulo ou o serviço. Revise um backlog por relatório. Para um backlog de monorepo ou vários serviços, agrupe resultados por módulo e identifique bloqueios entre serviços.

Se faltar o backlog, indique o SDD Implementation Create Tasks, ou solicite o caminho existente quando for possível resolver a seleção. Consulte, conforme a feature e as referências, `docs-tlf/specs/<feature>/spec.md`, `docs-tlf/planning/<feature>/plan.md` e seus anexos, `docs-tlf/planning/interaction-surfaces.md`, `docs-tlf/interface-design/<feature>/interface-spec.md`, `docs-tlf/checklists/<feature>/`, a constituição e a documentação local. Registre a fonte e qualquer limite que impeça a verificação.

Em caso de [revisão da spec](../../tlf-sdd-3-specification-specify/references/revision-consumption.md) ou de itens retirados, confira o [escopo vigente do backlog](../../tlf-sdd-8-implementation-create-tasks/references/backlog-revisions.md). Use o recorte textual de `request`, se fornecido, e diferencie o efeito de uma proposta da situação efetiva da entrega.

## 2. Apurar as métricas registradas

Identifique fases, tarefas, subtarefas, criticidade e os estados `[ ]` pendente, `[~]` em andamento, `[x]` concluído e `[!]` bloqueado. Ignore checkboxes de legendas, exemplos, blocos de código e listas auxiliares que estejam fora do backlog operacional.

Prefira o [script original](../scripts/metrics.sh) em ambiente com `sh`. Resolva o caminho absoluto do script. Passe o caminho do backlog, com preferência pelo caminho relativo com barras `/` a partir da raiz do projeto para que o cabeçalho e a saída JSON permaneçam legíveis.

```text
sh "<diretório-do-especialista>/scripts/metrics.sh" "docs-tlf/tasks/<feature>/tasks.md"
```

O script conta os checkboxes pelos quatro marcadores, cabeçalhos de tarefa `N.M`, fases com prefixo `FASE` e tags `[C]`, `[A]` e `[M]`. Confira as contagens contra a estrutura e o escopo do backlog. Ele mede estados registrados em checkboxes para subtarefas. Apure as contagens por estado das tarefas, por fase, por criticidade e por módulo ao ler o backlog. Use `metrics.method = shell` quando a execução do script produzir contagens aproveitadas na revisão. Quando faltar `sh`, o script falhar, só houver tarefas sem subtarefas ou suas contagens forem incompatíveis com o formato, apure manualmente os itens estruturais, use `manual` e explique a diferença.

- Conte cada tarefa pai e suas subtarefas em níveis diferentes. No formato SDD, `1.1` conta como uma tarefa e `1.1.1` como uma subtarefa. Em checklist simples, use a hierarquia real e conte cada item de primeiro nível como tarefa.
- Use a marca explícita da tarefa quando existir. Em uma tarefa pai sem marca explícita, derive o estado pelas subtarefas. Todas concluídas indicam conclusão. Uma subtarefa necessária bloqueada indica bloqueio. Algum progresso nos demais casos indica andamento. Um cabeçalho de tarefa sem marca nem subtarefas é pendente. Relate marcas conflitantes como inconsistências.
- Para cada nível, `total = done + in_progress + pending + blocked`. Use a parte inteira de `done × 100 / total` em `percent_done` e `null` com total zero. As métricas descrevem o que está registrado. Exponha prontidão efetiva e conclusão comprovada na análise de evidências e dependências.

Quando houver retiradas ou substituições, identifique no resumo os totais de `metrics` como registros brutos, inclusive as marcas históricas. Apresente separadamente os IDs excluídos e os totais vigentes por nível. Desconte do progresso vigente também a entrega comprovadamente substituída por inteiro, mesmo que exista um complemento. Se faltar o registro da substituição, aponte a divergência ao Create Tasks. Quando houver dúvida sobre o que permanece aplicável, informe a limitação em vez de presumir uma exclusão. Derive a situação do pai pelas subtarefas ainda exigidas. Se todos os itens tiverem sido retirados, informe que não há trabalho vigente, sem atribuir 100% de conclusão.

## 3. Auditar status e evidências

Compare os critérios e os cenários previstos, inclusive em `quickstart.md` quando disponível, com a [evidência de teste](../../tlf-sdd-10-implementation-execute-task/references/test-evidence.md) registrada. Em leitura, identifique o que foi exercitado, a versão, as dependências reais ou simuladas e as lacunas relevantes. Aceite provas equivalentes sustentadas pelas fontes, inclusive registros anteriores em outros formatos.

Em `Possíveis Inconsistências`, identifique por ID uma conclusão sem prova suficiente, o alcance confirmado e a menor verificação ainda necessária. Preserve as marcações e `metrics`. Uma dúvida sobre o ambiente ou um caso ignorado, por si só, não demonstra falha do produto.

Compare o que o item pede com o estado observável do projeto. Para uma tarefa documental, confirme que o arquivo correto existe e o conteúdo contempla o pedido. Para código, procure a implementação coerente com os requisitos e evidências verificáveis de comportamento, build ou teste. Cite sempre a referência concreta, como caminho e seção, símbolo, trecho de output ou registro de teste. Quando houver histórico Git, use `git status --short`, `git log --oneline -20` ou `git log --oneline --grep="<termo>"` como fontes auxiliares. Corrobore o histórico com evidência do artefato ou do comportamento. Mantenha as verificações em leitura.

Para trabalho provavelmente concluído mas ainda pendente, registre a marca atual, as evidências e o que precisa ser confirmado. Encaminhe ao SDD Implementation Execute Task para validar e sincronizar as marcações com autorização. Para alterações estruturais do backlog, indique o SDD Implementation Create Tasks. Registre separadamente conclusões marcadas sem evidência suficiente ou em conflito com o escopo. Se nenhuma inconsistência for encontrada, declare o resultado explicitamente.

Ao revisar uma entrega anterior, indique por critério o que a evidência ainda demonstra, o que ficou histórico e o que exige nova prova. Mantenha distinta a conclusão original de um complemento pendente, mesmo sob o mesmo ID de requisito. Se já houver tarefa para a diferença, cite-a. Registre uma lacuna quando faltar o vínculo, o trabalho ou a verificação necessária.

### Interfaces

Cruze `SURF-*` e `INT-*` das fontes aplicáveis com as tarefas e suas evidências. Verifique estados, form factors, métodos de entrada e acessibilidade para UI gráfica. Para CLI/TUI, confira as evidências exigidas de comandos, ajuda, saída, códigos e modo não interativo. Um componente ou comando existente sustenta a presença da implementação. Para confirmar a interação como concluída, exija também evidência dos critérios declarados. Quando o contrato for insuficiente, encaminhe ao SDD Planning Interface Design. Se o projeto for headless ou a interface não se aplicar, registre o motivo.

Para alterações em componentes compartilhados de GUI, confronte a [análise de impacto](../../tlf-sdd-interaction-standards/references/component-impact.md) disponível no plano, os consumidores diretos e indiretos identificáveis no código e as tarefas referenciadas. Confira as evidências de compatibilidade, migração e regressão por capacidade e consumidor afetado. Compare o [manual de uso](../../tlf-sdd-interaction-standards/references/component-usage.md) em `docs-tlf/interaction-standards/gui.md` e nas fichas vinculadas com a API pública entregue e os resultados dos exemplos. Uma demonstração isolada comprova apenas o caso demonstrado.

Em `Cobertura de Interfaces`, indique consumidores e capacidades com evidência atual ou pendente. Registre omissões e divergências em `Possíveis Inconsistências`, com a fonte e o responsável. Encaminhe a manutenção das fichas ao SDD Interaction Standards e preserve as marcações e as métricas do backlog.

## 4. Verificar dependências e priorizar

Deixe fora de `recommended_task_refs` a tarefa que depende de uma garantia obrigatória ainda sem comprovação, mesmo que o pré-requisito esteja marcado como concluído. Identifique o vínculo e a condição de liberação. Avalie normalmente o trabalho independente e a própria tarefa de verificação, se estiver pronta.

Leia `Ref:`, dependências entre tarefas e fases, matriz de dependências e bloqueios entre serviços. Informe a causa e a ação necessária para desbloquear. Reconcile o status registrado com o andamento real das dependências. Sinalize dependências indefinidas, ciclos ou bloqueios aparentes cuja conclusão ainda precise de evidência.

Desconsidere itens retirados nas recomendações e nos bloqueios vigentes. Um vínculo antigo que deixe um pré-requisito atual sem comprovação exige esclarecimento. Exclua de `recommended_task_refs` itens superados ou incompatíveis com os critérios vigentes, mesmo se continuarem pendentes no arquivo. Avalie cada sucessor por suas próprias dependências.

Entre as tarefas pendentes comprovadamente prontas, ordene por criticidade, com `[C]`, `[A]` e `[M]` nessa ordem no padrão. Respeite as dependências e, dentro da mesma criticidade, priorize impacto e proximidade da fase atual. Use a ordem do backlog em empate. Aponte as tarefas provavelmente já feitas para validação e sincronização. Recomende até três tarefas prontas e explique a ordem e o próximo passo. Se houver várias áreas, também descreva as prontas e bloqueadas por módulo.

## 5. Entregar o relatório

Use o formato abaixo. Inclua a data, o projeto, o tipo, o caminho do backlog e os limites da revisão. A forma de entrega padrão é na resposta em Markdown.

```markdown
# Relatório de Status das Tarefas

**Data** — [AAAA-MM-DD]
**Projeto** — [nome]
**Tipo** — [Documentação, Código ou Misto]
**Arquivo de Tarefas** — [caminho relativo do backlog]

## Resumo Executivo

| Nível | Total | Concluídas | Em andamento | Pendentes | Bloqueadas |
|-------|-------|------------|--------------|-----------|-----------|
| Tarefas | [N] | [N e %] | [N] | [N] | [N] |
| Subtarefas | [N] | [N e %] | [N] | [N] | [N] |

## Possíveis Inconsistências

[Referência, marca atual, evidência concreta, conclusão provável ou critério não comprovado e responsável pelo encaminhamento.]

## Tarefas Pendentes Prontas

[Até três recomendações priorizadas, com referência, criticidade, dependências, motivo e próximo passo.]

## Tarefas Bloqueadas

[Referência, dependência e ação para desbloquear.]

## Progresso por Fase

[Totais e percentual por fase, com recortes de criticidade e módulo quando aplicáveis.]

## Cobertura de Interfaces

| Superfície e interação | Tarefas | Evidência | Estado |
|------------------------|---------|-----------|--------|
| [SURF-* / INT-*] | [IDs] | [fontes verificadas] | [Completa ou incompleta] |

## Recomendações

[Ações de execução, sincronização, resolução de bloqueios ou revisão de consistência.]
```

Use `save_report: true`, `report_path` explícito ou um pedido textual inequívoco de gravação como solicitação de persistência. `save_report: false` define entrega somente na resposta. Quando esse valor vier junto de uma solicitação conflitante, consulte o criador. Faça a gravação conforme a [curadoria](reports-curation.md). Em caso de divergência entre artefatos, indique o SDD Implementation Analyze. Para executar trabalho pronto ou sincronizar evidências verificadas, indique o SDD Implementation Execute Task.

## Resultados e estados

- **Revisão concluída** (`review_completed`) — Entregue `backlog_path`, `review_report`, `metrics`, `recommended_task_refs`, `report_action`, `report_path` e `curation_file_created`. Use caminhos relativos à raiz com `/`. Em `recommended_task_refs`, use os IDs na ordem indicada no relatório ou a localização de linha para tarefas sem ID explícito. Use lista vazia quando não houver tarefa pronta.
- Em entrega na resposta, use `report_action = conversation_only`, `report_path = null` e `curation_file_created = false`. Em gravação autorizada, use `created`, `updated` ou `unchanged` conforme o estado conferido. Entregue o mesmo Markdown no campo `review_report` e no arquivo solicitado.
- Use `needs_creator` para seleção, conflito de destinos ou esclarecimento recuperável. Use `continue` quando uma etapa pendente puder prosseguir sem resposta do criador. Use `failed` para insumo obrigatório ausente ou impedimento técnico. Informe a etapa atingida, a causa e o estado de qualquer gravação.
