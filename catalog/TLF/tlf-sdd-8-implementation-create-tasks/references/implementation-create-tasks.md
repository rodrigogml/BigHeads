# Implementation Create Tasks

Transforme uma spec, um plano, um documento de referência ou um escopo textual em um backlog técnico. O trabalho define fases, tarefas, subtarefas, criticidade, dependências, escopo e verificações. As decisões funcionais e técnicas vêm dos insumos ou de esclarecimentos do criador. A execução e a revisão de tarefas são trabalhos posteriores.

## Entradas e recursos

- `project_root` é obrigatório e deve apontar para a raiz acessível do projeto consumidor. Resolva um caminho relativo a partir do diretório de trabalho.
- `feature_short_name` e `spec_path` são opcionais. Use o identificador em kebab-case ASCII, com duas a quatro palavras, para encontrar `docs-tlf/specs/<feature-short-name>/spec.md`. O caminho indicado deve corresponder à mesma feature quando ambos forem informados.
- `source_document` é opcional. Leia o arquivo indicado como fonte principal do backlog independente ou como complemento de uma spec. Use apenas caminhos de documentos acessíveis e autorizados.
- `scope_short_name` é opcional. Quando o backlog for independente, use o identificador fornecido em kebab-case ou derive um nome curto e descritivo dos insumos.
- `request` é opcional. Use a descrição, a lista de funcionalidades ou o recorte indicado. Em uma revisão, use-a para limitar as alterações do backlog.
- `output_path` é opcional. Um destino explícito prevalece sobre o padrão para aquela origem, dentro de `docs-tlf/tasks/` e sujeito à [curadoria de tarefas](tasks-curation.md).
- `config_path` é opcional. Use a configuração do projeto indicada na chamada. Se omitida, leia [config.json](../config.json) do especialista. Quando não houver configuração, use os padrões descritos nesta referência. Se um arquivo explicitamente indicado estiver ausente ou inválido, peça a correção ou a autorização para usar o padrão.
- `message_to_creator` e `creator_response` são opcionais para retomada. Na mesma sessão, retome com a resposta. Fora da sessão original, reapresente as entradas, a solicitação, a resposta e o contexto necessário para recuperar a origem, as decisões e a versão da proposta.
- Resolva caminhos relativos dos campos de arquivo a partir de `project_root`. A execução exige acesso de leitura aos insumos e ao template. Alterações exigem acesso de escrita aos destinos curados. Use PowerShell ou um shell POSIX para os scripts do especialista, quando disponível. Se Interface Design for obrigatório, confira também a disponibilidade de Python 3 e do validador do Interface Design antes de decompor o backlog.

## Etapa 1 — Determinar a origem

Use `spec` quando o pedido identificar uma spec SDD. Confirme o arquivo em `docs-tlf/specs/` pelo caminho ou pelo nome da feature. Uma spec mencionada na conversa é utilizável quando o caminho estiver confirmado. Se houver ambiguidade de origem ou divergência entre as entradas, peça a escolha ao criador. Se a spec indicada estiver ausente, indique o SDD Specification Specify e aguarde o insumo ou a escolha explícita de uma origem independente.

Use `reference_document` quando um documento indicado for a origem principal e `standalone` quando a origem for texto ou lista de funcionalidades. Se faltar uma origem suficiente, liste as specs disponíveis, quando pertinente, ou solicite o escopo.

| Origem | Destino padrão |
|--------|----------------|
| `spec` | `docs-tlf/tasks/<feature-short-name>/tasks.md` |
| `standalone` ou `reference_document` | `docs-tlf/tasks/tasks-<scope-short-name>.md` |

Use `output_path` quando explicitamente fornecido. Nos demais casos, aplique `output_paths.spec_derived` ou `output_paths.standalone` da configuração, que usam `{feature}` e `{scope}`, respectivamente. Confirme que todo destino resolvido é um Markdown no diretório curado, conforme a [curadoria](tasks-curation.md). Se o arquivo já existir, leia o conteúdo e confira se pertence ao escopo antes de propor ou aplicar uma alteração.

## Etapa 2 — Conferir insumos e prontidão

Leia as instruções do projeto e as seções pertinentes das fontes para caracterizar o escopo e suas dependências:

- `docs-tlf/specs/<feature-short-name>/spec.md` para requisitos, histórias, entidades, critérios de sucesso e casos extremos.
- `docs-tlf/planning/<feature-short-name>/plan.md`, contratos e modelo de dados para arquitetura, estrutura e dependências. Consulte `quickstart.md` na mesma pasta, quando existir, para os cenários de validação.
- `docs-tlf/planning/interaction-surfaces.md` para o catálogo de superfícies, quando disponível.
- `docs-tlf/interface-design/<feature-short-name>/interface-spec.md` para cobertura, estados, wireframes e rastreabilidade das interações aplicáveis.
- `docs-tlf/checklists/<feature-short-name>/*.md` para achados, ambiguidades e decisões humanas em aberto.
- `docs-tlf/constitution/constitution.md`, `AGENTS.md`, `README.md` e documentação local pertinente.

Para origem independente, leia os documentos indicados pelo criador e, quando pertinente, a documentação adjacente do módulo identificado. Use a fonte que realmente sustenta cada item do backlog. A ausência de plano ou checklist não impede por si só um backlog de escopo suficientemente claro. Lacunas materiais sobre o escopo ou arquitetura devem ser resolvidas com os responsáveis pelos insumos antes de detalhar trabalho que dependa delas.

### Mudança de requisito

Quando houver [revisão da spec](../../tlf-sdd-3-specification-specify/references/revision-consumption.md), use o recorte textual de `request`, se fornecido, e confira a mudança efetiva nas fontes. Aplique as [regras de revisão do backlog](backlog-revisions.md) antes da decomposição. Se o plano ou outro contrato necessário ainda descrever o comportamento superado, identifique o conflito e o curador em `needs_creator` antes de detalhar trabalho dependente.

### Interface Design obrigatório

Se o plano marcar `Interface Design Applicability` como `REQUIRED`, confira a existência de `interface-spec.md` da mesma feature antes da decomposição. Execute o [validador publicado pelo Interface Design](../../tlf-sdd-6-planning-interface-design/scripts/validate-interface-spec.py) com Python 3, resolvendo o caminho absoluto do script a partir do catálogo e passando o caminho da especificação de interface. Além disso, confronte cobertura, inventário, rastreabilidade, estados e decisões com a spec e o plano. Para artefato ausente ou inválido, indique a correção ao SDD Planning Interface Design e suspenda a gravação do backlog. Use `needs_creator` para obter o insumo corrigido. Se o validador ou o interpretador obrigatório estiver indisponível, informe o impedimento com `failed`.

Quando Interface Design se aplicar por indicação dos insumos, use a interface spec pertinente da mesma feature. Se o plano indicar `N/A` e a spec exigir mudança em interação humana, esclareça a divergência antes de criar tarefas de interface. A cobertura deve seguir o escopo aprovado e o contrato técnico da interação.

### Padrões de comunicação

Se o plano incluir comunicação com o usuário, execute o `gate` do [Interaction Standards](../../tlf-sdd-interaction-standards/references/foundation.md) sobre esse plano antes de detalhar as tarefas de comunicação. Use `--adoption` durante a adoção. Leve uma fundação obrigatória ausente ou incompleta ao curador com `needs_creator`. Trate ausência em canal legado fora da adoção como lacuna e use os contratos existentes. Quando a comunicação estiver em escopo, vincule os critérios de verificação e os IDs de regras às tarefas, incluindo entregas sem interação operável em Interface Design.

Em tarefas com ícones, referencie as chaves e as variantes aprovadas em `iconography.md` e inclua a prova de resolução no componente ou artefato. Para um ícone novo, separe a definição semântica e técnica, sob curadoria do Interaction Standards, de sua produção e instalação no projeto.

### Pendências dos checklists

Em checklists da feature, colete itens ainda abertos com `[Gap]`, `[Conflict]`, `[Ambiguity]` ou `{humano}` que impliquem trabalho. Confira as notas de revisão. Para cada critério, siga somente as pendências vigentes e seus sucessores, mesmo que o `CHK` superado conserve a marca aberta. Transforme cada pendência pertinente em tarefa explícita de resolução, em geral na fase inicial de requisitos, alinhamento ou fundação. Cite o arquivo e o `CHK` no `Ref:` conforme o exemplo.

```markdown
Ref: docs-tlf/checklists/status-servico/interface.md CHK016
```

Registre a decisão necessária e o responsável ou etapa de origem. Quando a decisão bloquear trabalho posterior, explicite a dependência e a marcação aplicável. Se um item aberto não exigir trabalho neste recorte, registre a justificativa no relatório. Preserve o checklist como fonte de leitura. Conte uma pendência pelo par caminho e `CHK`, mesmo que tenha mais de um marcador ou link para mais de uma tarefa.

## Etapa 3 — Definir a estrutura

Para escopo grande, ambíguo ou que envolva vários módulos, apresente fases, dependências principais e caminho crítico e aguarde a aprovação do criador antes de detalhar o backlog. Use `needs_creator` para a proposta. Em escopo pequeno e claro, decomponha diretamente e informe a estrutura adotada.

Ordene as fases pelas dependências reais. Uma sequência possível inclui fundação, domínio, backend, integração, interfaces, qualidade e observabilidade. Adapte os agrupamentos à biblioteca, CLI, automação, documentação ou camadas envolvidas. Use `templates/tasks.md` na seguinte ordem:

1. Cabeçalho com título, escopo e legendas.
2. Fases numeradas, tarefas e subtarefas em checkboxes.
3. Matriz de Dependências em Mermaid ou ASCII.
4. Cobertura de Interfaces, quando aplicável.
5. Resumo Quantitativo.
6. Escopo Coberto.
7. Escopo Excluído, com os motivos.

## Etapa 4 — Decompor, priorizar e rastrear

| Nível | Formato padrão | Granularidade |
|-------|---------------|---------------|
| Fase | `## FASE N - Nome` | Agrupamento lógico de 3 a 8 tarefas como referência. |
| Tarefa | `### N.M Nome` com a criticidade entre crases | Entregável coeso, em geral com 3 a 15 subtarefas. |
| Subtarefa | `- [ ] N.M.K Descrição` | Ação atômica e verificável de 1 a 4 horas por padrão. |

Numere fases, tarefas e subtarefas hierarquicamente. Mantenha pelo menos uma tarefa por fase e pelo menos três subtarefas por tarefa, salvo justificativa explícita para uma tarefa menor. A subtarefa herda a criticidade da tarefa. Use as tags efetivas da configuração e as descreva na legenda. No padrão, `[C]` é crítico por impacto financeiro, regulatório, segurança, SLA ou bloqueio operacional. `[A]` é essencial à operação da feature. `[M]` é necessário e adiável no recorte.

Use `Ref:` para identificar os requisitos, histórias, UCs, ADRs, decisões técnicas, contratos e pendências reais que sustentam a tarefa. Inclua subtarefa concreta de teste, validação ou verificação em cada tarefa de implementação. Dimensione os testes pelo risco. Documente o que está fora do backlog e o motivo. Se a exclusão também afetar o MVP, indique esse efeito e o que pode entrar em outro incremento.

Preserve as [condições de verificação](../../tlf-sdd-10-implementation-execute-task/references/test-evidence.md#planejar-a-verificação) na subtarefa ou em `Ref:` com vínculo preciso ao cenário. Identifique o resultado observável e as dependências que precisam ser reais. Se uma simulação cobrir só parte do critério, deixe explícita a verificação complementar exigida. Na ausência de quickstart, use os critérios das fontes disponíveis.

### Precisão e representação de dados

Quando a representação afetar o resultado, vincule em `Ref:` a regra de domínio e os contratos das transformações envolvidas. Planeje a implementação e a verificação nos pontos que podem mudar o resultado, inclusive em consumidores indiretos. Se a regra mudar, preveja o tratamento aprovado dos dados existentes e a ordem de adaptação dos consumidores.

Escolha, conforme o risco, casos que diferenciem o resultado aprovado de uma conversão indevida. Indique entrada, valor esperado no ponto decisivo e resultado final, com a tolerância autorizada quando houver. Por exemplo, se só a exibição arredonda, preveja editar outro campo, salvar, reabrir e conferir o valor original com toda a precisão.

### Erros e validações

Para cada falha relevante no recorte, vincule em `Ref:` o contrato vigente da operação e a definição oficial do erro. Quando adotado, consulte `docs-tlf/planning/error-catalog.md` e siga o vínculo à fonte mantida pelo projeto. Planeje a emissão e o tratamento nas versões afetadas, com a ordem de implantação quando houver risco de incompatibilidade. Reaproveite as verificações comuns.

Inclua uma verificação concreta com a condição que provoca a falha, o resultado da operação e a reação esperada do consumidor. Quando aplicável, vincule a interação e `docs-tlf/interaction-standards/messages.md`. Cubra contingências conforme o risco. Por exemplo, após reordenar as linhas durante o envio, um erro deve alcançar o item enviado ainda válido, preservando os valores dos demais.

### Interações humanas

Mapeie cada superfície `FULL` ou `PARTIAL` e todo `INT-*` aplicável para pelo menos uma tarefa vigente. Inclua `REMOVED` quando representar uma remoção a executar e verificar. Desconsidere IDs apenas históricos. Coloque o ID da interação no título ou em `Ref:` e preencha `Cobertura de Interfaces` com a correspondência real de superfícies, interações e tarefas. Quando houver várias interações, detalhe os respectivos entregáveis e verificações. Registre `DEFERRED` e exclusões conforme os insumos. Decomponha cada interação aplicável em trabalho verificável considerando os aspectos pertinentes.

- Componentes e contratos declarados, estados, permissões, validações e feedback.
- Responsividade, adaptação, métodos de entrada, acessibilidade e localização.
- Integração com dados reais e verificação de contrato além de mocks, quando aplicável.
- Testes de unidade, componente, integração ou ponta a ponta proporcionais ao risco.
- Renderização nos form factors e evidência de inspeção visual em UI gráfica.
- Ajuda, stdout, stderr, exit codes e modo não interativo em CLI/TUI, quando aplicáveis.

### Componentes compartilhados

Para reutilizar um componente, consulte o [manual de uso](../../tlf-sdd-interaction-standards/references/component-usage.md) em `docs-tlf/interaction-standards/gui.md` ou na ficha de `components/` vinculada ali. Vincule em `Ref:` a fonte disponível, a capacidade usada e os `INT-*` aplicáveis, preservando a referência ao requisito. Para uso coberto pelo contrato atual, planeje a integração e a verificação da interação consumidora.

Ao criar, alterar, substituir ou remover um componente compartilhado, siga a [análise de impacto](../../tlf-sdd-interaction-standards/references/component-impact.md) e cite em `Ref:` a decisão em `Impacto em componentes compartilhados` do plano ou a fonte equivalente disponível.

- Planeje uma vez a alteração comum. Relacione às tarefas os consumidores diretos e indiretos afetados. Em caso de quebra, explicite dependências e ordem de migração. Registre consumidores fora do escopo e o encaminhamento necessário, sem ampliar a autorização de execução.
- Inclua testes de regressão com resultado esperado por uso afetado. Agrupe apenas usos com o mesmo impacto e a mesma verificação, justificando a equivalência e mantendo os vínculos. Preveja a verificação dos exemplos e demonstrações aplicáveis e encaminhe a criação ou revisão da ficha ao SDD Interaction Standards, com as evidências a reunir após a implementação.

### Dependências e sincronização

Represente a ordem efetiva de execução na Matriz de Dependências. Use IDs existentes e confira dependências entre fases e tarefas. Uma pendência não resolvida deve aparecer antes das tarefas que dependem dela. Corrija ciclos ou lacunas de sequência antes de concluir.

O backlog conferido é a referência de execução. O futuro executor confere evidências existentes antes de marcar subtarefas, registra a evidência junto da marcação e acrescenta, no mesmo ciclo, trabalho emergente diretamente ligado à decisão que o originou. Mantenha esse vínculo por `Ref:` e aplique as permissões de [curadoria](tasks-curation.md). Ao planejar replicação de tipos entre camadas, inclua subtarefas de paridade dos campos, das opções e do formato serializado e um teste smoke quando aplicável.

## Etapa 5 — Preservar histórico e validar

Use o [template](../templates/tasks.md), com as legendas e o formato de criticidade entre crases. Preserve os cabeçalhos estruturais que o validador reconhece. Em atualização, preserve a codificação, as quebras de linha, as marcações, os IDs e as evidências existentes. Reaproveite trabalho equivalente já representado. Acrescente apenas o que for novo ou explicitamente alterado no escopo. Use o próximo número direto da fase ou tarefa para itens novos. Se houver numeração inválida no histórico, explique o problema antes de propor uma correção que afetaria IDs já referenciados.

A configuração pode ajustar `criticality_levels`, `phase_prefix`, `output_paths`, `require_test_subtask` e `subtask_granularity_hours`. Quando um campo estiver ausente, use o valor padrão. As saídas permanecem sob a curadoria e as tarefas de implementação preservam uma verificação explícita. Os defaults usam `FASE`, `[C]`, `[A]`, `[M]` e subtarefas de uma a quatro horas.

Use os scripts de próximo ID quando acrescentar tarefa ou subtarefa a um backlog existente. Passe o prefixo hierárquico do pai, como `1` para a próxima tarefa da fase 1 ou `1.2` para a próxima subtarefa da tarefa 1.2. Confirme que o pai existe e que o ID retornado está disponível na versão atual do backlog.

```text
sh "<especialista>/scripts/next-task-id.sh" 1.2 "<backlog>"
pwsh -NoProfile -File "<especialista>/scripts/next-task-id.ps1" 1.2 "<backlog>"
```

Execute um dos validadores disponíveis, com os caminhos do script, do backlog e da configuração resolvidos:

```text
sh "<especialista>/scripts/validate-tasks-template.sh" "<backlog>" --config "<config.json>"
pwsh -NoProfile -File "<especialista>/scripts/validate-tasks-template.ps1" "<backlog>" --config "<config.json>"
```

Corrija achados do validador e repita o exame. Use o código de saída e as linhas `FINDING` e `RESULT` para distinguir conformidade, divergência e erro de uso. Em ambiente sem os interpretadores de tarefas, confira manualmente as mesmas regras, calcule o próximo ID pela estrutura existente e informe o método e a limitação. Um erro retornado por validador disponível exige investigação e nova verificação.

Além da validação estrutural, confirme que cada fase tem tarefa, que as subtarefas têm IDs e checkboxes válidos, que o documento tem numeração sequencial e criticidade coerente, que as tarefas de implementação têm verificações, que o resumo bate com os totais, que as dependências refletem a ordem e que o escopo coberto e excluído está documentado. Verifique as referências aos insumos, as pendências de checklist consumidas ou justificadas e a cobertura de cada interação aplicável.

## Etapa 6 — Salvar, conferir e relatar

Prepare e valide a alteração antes de gravar. Confira o papel ativo, o caminho e a [curadoria de tarefas](tasks-curation.md). Respeite a aprovação prévia quando exigida. Na criação, preserve qualquer arquivo que tenha surgido entre a última conferência e a gravação. Na atualização, releia o conteúdo atual se houver mudança concorrente e refaça as comparações afetadas. Grave dentro do escopo autorizado, releia o Markdown final e execute nele a validação disponível. Se uma falha impedir a conclusão, informe o que foi gravado e o que ficou pendente. Se o estado atual já atender ao pedido, preserve o arquivo e reporte `unchanged`.

Na entrega, informe arquivo, origem, ação realizada, fases, tarefas, subtarefas, pendências de checklist consumidas, interações cobertas e método de validação. Registre estrutura, dependências e caminho crítico relevantes e as pendências ou exclusões justificadas. Recomende a análise de consistência do backlog, a execução conforme as dependências e a revisão do progresso após as tarefas concluídas.

Em revisão, indique em `summary` os IDs ajustados, preservados com evidência relevante, retirados ou complementados e o motivo. Separe os totais registrados dos vigentes quando houver retiradas. Conte apenas as pendências e interações aplicáveis ao escopo atual nos indicadores de cobertura.

## Resultados e estados

- **Backlog pronto** (`backlog_ready`) — Use `completed` após a conferência do backlog final. Devolva `backlog_path` relativo à raiz com `/`, `origin`, `write_action`, `phase_count`, `task_count`, `subtask_count`, `checklist_gaps_consumed`, `applicable_interaction_count`, `covered_interaction_count`, `validation_method` e `curation_file_created`. Para backlogs sem interações aplicáveis, devolva zero nas duas contagens de interações. Informe em `summary` a síntese da entrega e o próximo passo aplicável.
- Use `needs_creator` ao depender de seleção, insumo, aprovação, esclarecimento ou solução de conflito. Indique a etapa alcançada e a decisão necessária.
- Use `continue` quando uma etapa puder avançar em outra chamada sem uma resposta do criador. Indique o ponto de retomada.
- Use `failed` se houver impedimento que inviabilize a conclusão ou se faltar capacidade de retomar quando a execução depender de resposta. Indique a etapa, a causa e a situação das gravações.
