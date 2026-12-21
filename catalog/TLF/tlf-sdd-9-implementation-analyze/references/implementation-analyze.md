# Implementation Analyze

Faça uma auditoria de consistência entre os artefatos SDD de uma feature antes da implementação. Compare escopo, decisões e rastreabilidade. Entregue a análise em Markdown na resposta, em modo somente leitura. A validação de um documento isolado, os testes de comportamento e a aplicação de correções cabem aos trabalhos responsáveis por essas atividades.

## 1. Localizar e carregar os artefatos

Resolva `project_root` a partir do diretório de trabalho, quando relativo. Resolva os caminhos de entrada a partir dessa raiz e confira as instruções e as curadorias aplicáveis. Use `feature_short_name`, o caminho informado ou a referência inequívoca do pedido para identificar a feature. O identificador tem de duas a quatro palavras em kebab-case ASCII, com letras minúsculas e dígitos.

| Artefato | Caminho padrão, relativo à raiz | Condição |
|----------|---------------------------------|----------|
| Especificação | `docs-tlf/specs/<feature>/spec.md` | Obrigatória. |
| Backlog | `docs-tlf/tasks/<feature>/tasks.md` | Obrigatório. |
| Plano | `docs-tlf/planning/<feature>/plan.md` | Obrigatório quando `technical_analysis` for `true` ou quando o pedido solicitar análise técnica. Consulte quando existir também nas demais análises. |
| Decisões e cenários de validação | `docs-tlf/planning/<feature>/research.md`, `docs-tlf/planning/<feature>/quickstart.md` e ADRs referenciados | Quando pertinentes e disponíveis. Confira o escopo e a aprovação das exceções de arquitetura e os resultados esperados dos cenários. |
| Modelo de dados e contratos | `docs-tlf/planning/<feature>/data-model.md` e `docs-tlf/planning/<feature>/contracts/*.md` | Quando disponíveis e pertinentes. Consulte também os exemplos de payload referenciados. |
| Interface | `docs-tlf/interface-design/<feature>/interface-spec.md` | Obrigatória quando `Interface Design Applicability` estiver como `REQUIRED` no plano. Consulte a especificação existente e as evidências e wireframes aplicáveis. |
| Catálogo de superfícies | `docs-tlf/planning/interaction-surfaces.md` | Quando houver catálogo para a análise da feature. |
| Erros e mensagens | `docs-tlf/planning/error-catalog.md` e `docs-tlf/interaction-standards/messages.md` | Conforme adoção e canal. Siga a fonte oficial indicada nos contratos ou no índice. A ausência de catálogo opcional, por si só, não constitui lacuna. |
| Padrões de interação | `docs-tlf/interaction-standards/foundation.md` e artefatos referenciados | Quando disponíveis e aplicáveis. Cruze os IDs das regras com o plano, os contratos e o backlog. Encaminhe a definição de regras ao SDD Interaction Standards. |
| Checklists | `docs-tlf/checklists/<feature>/*.md` | Quando disponíveis. |
| Constituição | `docs-tlf/constitution/constitution.md` | Quando disponível. |

Quando informados, `spec_path` e `tasks_path` prevalecem sobre os padrões e podem apontar para equivalentes explicitamente indicados em `docs-tlf/specs/` e `docs-tlf/tasks/`, respectivamente. Confirme que os arquivos resolvidos permanecem nas áreas correspondentes e que ambos tratam da mesma feature. Um backlog com nome alternativo pode declarar o vínculo no próprio documento ou nas referências. Peça confirmação ao criador quando o vínculo ou o destino for ambíguo. Sem feature identificada, liste as specs encontradas em `docs-tlf/specs/` e peça a seleção. Quando a lista estiver vazia, indique o SDD Specification Specify.

Se faltar um insumo obrigatório, encerre a análise e informe todos os pré-requisitos ausentes já identificáveis. Encaminhe a spec ausente ao SDD Specification Specify, o plano técnico ausente ao SDD Planning Plan, a interface exigida ausente ao SDD Planning Interface Design e o backlog ausente ao SDD Implementation Create Tasks. Use `failed` para pré-requisito ausente ou inacessível e `needs_creator` para seleção ou resolução de ambiguidade. Uma ambiguidade no conteúdo de uma spec identificada é objeto da auditoria e pode ser encaminhada ao SDD Specification Clarify.

Carregue os trechos pertinentes de cada arquivo e use caminhos relativos, com `/`, para citar evidências.

- **Spec** — Contexto, requisitos funcionais e não funcionais, histórias, aceites, casos extremos e critérios de sucesso.
- **Plano e anexos** — Arquitetura, stack, decisões, modelo de dados, contratos, fases, restrições, convenções de borda e aplicabilidade de Interface Design.
- **Catálogo e interface** — IDs `SURF-*` e `INT-*`, tipos, form factors, tecnologias, design system, módulos, cobertura `FULL`, `PARTIAL`, `DEFERRED` ou `N/A`, inventário, estados, acessibilidade, wireframes e rastreabilidade.
- **Componentes compartilhados** — Quando aplicável, consulte `docs-tlf/interaction-standards/gui.md` e as fichas de `components/` ali vinculadas. Relacione as capacidades à seção `Impacto em componentes compartilhados` do plano quando houver mudança compartilhada. Use os contratos dos consumidores afetados como evidência, mantendo as métricas de cobertura restritas à feature analisada.
- **Backlog** — IDs e descrição de tarefas e subtarefas, fases, criticidade, dependências, referências e caminhos de arquivos.
- **Checklists** — `[Gap]`, `[Ambiguity]`, `[Conflict]`, itens `{humano}` pendentes que impliquem trabalho ou decisão e itens resolvidos que sustentem cobertura. Identifique cada item pelo caminho e ID `CHK`.
- **Constituição** — Princípios `MUST` e `SHOULD`, quality gates e restrições de arquitetura, processo e qualidade.

Registre insumos opcionais e seções relevantes ausentes como limites ou lacunas, conforme o impacto. Descreva o que pode ser sustentado pelas fontes disponíveis. Trate a declaração de `N/A` da interface conforme os insumos e registre divergências quando a feature declarar interação humana afetada.

## 2. Modelar a feature

Monte os inventários em memória. Identifique cada requisito funcional ou não funcional pela chave explícita ou, na ausência dela, por um slug estável do verbo e do objeto, como `user-can-upload-file`. Identifique histórias, ações do usuário, aceites, prioridades e recortes. Separe princípios `MUST` de `SHOULD`.

Quando houver [revisão funcional](../../tlf-sdd-3-specification-specify/references/revision-consumption.md), audite a feature inteira contra a spec vigente. Separe decisões superadas dos requisitos, aceites e interações atuais antes dos nove passes. Siga as notas de revisão dos checklists e as [exclusões e substituições no backlog](../../tlf-sdd-8-implementation-create-tasks/references/backlog-revisions.md). Se uma tarefa continuar ativa para um requisito retirado, investigue se há outro vínculo ou uma remoção a executar antes de apontar a inconsistência.

Mapeie tarefas para requisitos e histórias. Use referências explícitas primeiro. Use termos, frases-chave e entidades para inferir vínculos sustentados pelos textos. Identifique baixa confiança no relatório e conte como coberto apenas um vínculo que possa ser sustentado. Use as subtarefas como evidências de cobertura da tarefa que as contém. Identifique tarefas sem mapeamento mesmo quando houver uma justificativa, como fundação técnica ou governança.

Mapeie cada superfície relevante e cada interação com a cobertura, inventário, requisito, contrato, tarefa e verificação correspondentes. Registre diferenças de paridade intencionais e documentadas. Compare as pendências de checklist com as tarefas que as consomem e com as justificativas de exclusão.

## 3. Executar os nove passes

Use a [referência de consistência](consistency-checks.md) em todos os passes. Use as fontes disponíveis para cada comparação e explicite os limites de evidência.

| Pass | Verificação |
|------|-------------|
| A | Requisitos duplicados ou muito semelhantes. |
| B | Ambiguidades, linguagem vaga e placeholders. |
| C | Requisitos, histórias e critérios de sucesso subespecificados. |
| D | Aderência aos princípios e quality gates da constituição. |
| E | Cobertura de requisitos e casos extremos, tarefas sem mapeamento e pendências de checklist. |
| F | Terminologia, entidades, transições, dependências e decisões contraditórias. |
| G | Convenções de borda entre plano, modelo de dados, contratos, exemplos e backlog. |
| H | Cobertura das superfícies, paridade entre canais e aderência ao catálogo. |
| I | Inventário, estados, responsividade, acessibilidade, wireframes, contratos e testes de interações. |

Em convenções de borda, confronte a nomenclatura em cada fronteira. Por exemplo, compare `snake_case` no modelo de persistência e `camelCase` no contrato serializado com os campos efetivos. Procure tarefas de mapeamento e verificação de paridade conforme o risco.

## 4. Classificar e ordenar

| Severidade | Critério |
|------------|----------|
| `CRITICAL` | Violação de `MUST` da constituição, artefato essencial ausente ou requisito ou superfície essencial sem cobertura que bloqueie a funcionalidade planejada. |
| `HIGH` | Duplicação ou conflito relevante, segurança ou desempenho ambíguos, critério de aceite não testável ou divergência de contrato. |
| `MEDIUM` | Divergência de terminologia, cobertura parcial de requisito não funcional, caso extremo subespecificado ou pendência de checklist sem encaminhamento no backlog. |
| `LOW` | Ajuste de clareza, estilo ou redundância menor sem impacto na execução. |

Aplique `CRITICAL` sempre que a evidência demonstrar violação de `MUST`, mesmo quando ela for identificada em um pass de interface. Um requisito funcional relevante sem tarefa é `HIGH` quando a ausência de cobertura ainda permite a funcionalidade planejada. Use os critérios específicos de cada pass para os demais casos.

Consolide a mesma divergência identificada por mais de um pass sob a categoria que representa sua causa principal. Cite a localização concreta, o trecho ou vínculo que sustenta o achado e a consequência. Ordene por severidade decrescente e localização estável. Use caminho, seção, ID de origem ou linha como chaves de localização e categoria e assunto para desempatar. Numere de forma sequencial dentro de cada categoria na ordem resultante, como `A1`, `B1` ou `I2`. Preserve critérios, IDs, severidades e contagens em reexecuções sobre os mesmos insumos e escopo. Exiba os primeiros 50 achados e agregue o excedente por categoria e severidade.

## 5. Entregar o relatório

Use Markdown com as seguintes seções. Registre a feature, os arquivos consultados e os limites relevantes. A tabela de achados apresenta evidências curtas e localizáveis.

```markdown
## Specification Analysis Report

### Insumos e limites

[Feature, artefatos consultados e limites da análise.]

### Findings

| ID | Categoria | Severidade | Localização | Evidência e impacto | Recomendação |
|----|-----------|------------|------------|---------------------|--------------|
| D1 | Constitution | CRITICAL | plan.md §Tech, constitution.md §Princípio II | O plano dispensa o gate de integração exigido pelo princípio. | Encaminhar ao SDD Planning Plan. |

### Coverage Summary

| Requisito | Tem tarefa? | IDs de tarefas | Notas |
|-----------|-------------|-----------------|-------|
| FR-001 | Sim | 1.2, 1.4 | Referência explícita. |

### Constitution Alignment

[Violações e princípios pertinentes, ou declaração fundamentada do resultado.]

### Unmapped Tasks

[Tarefas sem requisito ou história correspondente, com justificativa ou lacuna.]

### Interface Coverage

| Superfície e interação | Especificada? | IDs de tarefas | Verificação planejada? | Notas |
|------------------------|----------------|-----------------|------------------------|-------|
| SURF-WEB-ADMIN / INT-WEB-001 | Sim | 4.1 | Sim | Validação de contrato e inspeção visual. |

### Métricas

[Totais de requisitos e tarefas, cobertura de requisitos, superfícies e interações, ambiguidades, duplicações e achados por severidade. Inclua o excesso resumido quando houver.]

### Próximas ações

[Ações recomendadas em ordem de prioridade e seus responsáveis.]
```

Reporte explicitamente zero achados quando for o resultado e mantenha as tabelas ou sínteses de cobertura. Diferencie análise sem violações de constituição indisponível. Em uma feature sem interface aplicável, registre `N/A` na seção de interface.

Para `finding_counts`, conte todos os achados consolidados por severidade, inclusive o excedente. Conte em `reported` as linhas exibidas e em `overflow` os demais achados. Para `coverage`, conte requisitos distintos e tarefas no nível `N.M` do backlog, ou no nível equivalente em um backlog indicado pelo criador. Por exemplo, uma tarefa `1.1` com três subtarefas conta como uma tarefa em `task_count`. Use o mesmo nível para as tarefas sem mapeamento em `unmapped_task_count`. Conte em `covered_requirement_count` requisitos com ao menos uma tarefa sustentada, e arredonde o percentual ao inteiro mais próximo, com metade arredondada para cima. Use `null` quando o total de requisitos for zero.

Conte apenas requisitos vigentes em `requirement_count`. Preserve a contagem estrutural de `task_count` e discrimine no relatório quais tarefas são exclusivamente históricas. Deixe-as fora de `unmapped_task_count` e da cobertura. Em tarefas mistas, avalie apenas os vínculos vigentes. Se uma tarefa cobrir parte do requisito, conte o vínculo uma vez e explicite os aceites descobertos em `Coverage Summary` e nos achados. O percentual mede a existência de tarefas associadas, sem certificar a implementação.

Conte superfícies `FULL`/`PARTIAL` e interações aplicáveis distintas. Uma interação está coberta quando possui tarefa rastreável. Uma superfície está coberta quando tem ao menos uma interação aplicável e todas as suas interações aplicáveis têm tarefas rastreáveis. Informe evidências de verificação planejada na matriz de interfaces. Use zero para os totais e coberturas de uma feature em que a interface comprovadamente não se aplica. Use `null` nas métricas que as fontes disponíveis não permitem determinar e indique a razão.

## 6. Recomendar a próxima ação

Com qualquer `CRITICAL`, recomende resolver o bloqueio antes do SDD Implementation Execute Task. Se houver `HIGH` sem `CRITICAL`, explique o impacto e as correções prioritárias. Se houver somente `MEDIUM` e `LOW`, indique em que condições a execução pode prosseguir e quais melhorias podem ser programadas.

Encaminhe correções de conteúdo da spec ao SDD Specification Specify ou ao SDD Specification Clarify. Use SDD Planning Plan para alterações no plano e nos contratos técnicos, SDD Planning Interface Design para contratos de interação e SDD Implementation Create Tasks para cobertura e estrutura do backlog. Encaminhe checklists e constituição aos respectivos curadores quando a mudança pertencer a esses artefatos. Quando houver achados acionáveis, ofereça ao final da resposta a opção de detalhar sugestões concretas de remediação. Qualquer alteração de artefato exige uma chamada separada ao trabalho autorizado.

## Resultados e estados

- **Análise concluída** (`analysis_completed`) — Use `completed` quando a auditoria estiver concluída, inclusive quando haja achados críticos. Entregue `feature_short_name`, `analysis_report` com o relatório integral, `finding_counts` e `coverage`. Registre em `summary` o resultado e o encaminhamento principal.
- Use `needs_creator` para uma escolha ou esclarecimento que permita identificar as fontes e retomar a análise.
- Use `continue` quando o trabalho puder retomar do ponto registrado em `summary` sem resposta do criador.
- Use `failed` quando faltar um pré-requisito ou houver outro impedimento para concluir. Registre a causa e o encaminhamento, sem apresentar uma cobertura que não foi aferida.
