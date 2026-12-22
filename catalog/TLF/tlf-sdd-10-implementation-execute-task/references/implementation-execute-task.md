# Implementation Execute Task

Execute de ponta a ponta uma tarefa ou subtarefa existente. Passe por análise, planejamento, implementação, testes, validação, lint e build conforme o projeto. Confronte o resultado com o backlog e entregue evidências. Encaminhe criação de backlog, especificação, planejamento, auditoria de consistência, revisão de trabalho concluído e investigação avulsa aos trabalhos correspondentes.

## Entradas e localização

- `project_root` aponta para a raiz acessível do projeto consumidor. Resolva um caminho relativo a partir do diretório de trabalho.
- `task_id` identifica exatamente a tarefa `N.M` ou subtarefa `N.M.K`. Ao executar uma subtarefa, leia a tarefa pai e o contexto das demais. Limite a implementação ao item solicitado.
- `feature_short_name` é opcional e usa de duas a quatro palavras em kebab-case ASCII. Para a feature indicada, procure em `docs-tlf/tasks/<feature-short-name>/tasks.md`.
- `tasks_path` é opcional e identifica o backlog existente. Quando informado, prevalece sobre a descoberta. Se também houver feature indicada, confira se o arquivo corresponde à mesma feature.
- `config_path` é opcional e indica a configuração de tarefas aplicável, inclusive para prefixos de fase personalizados. Use-a conforme a [referência de atualização](backlog-update.md).
- `request` é opcional e acrescenta contexto ou limites à execução do item.

Resolva os caminhos relativos dos arquivos a partir de `project_root`. Na ausência de caminho e feature explícitos, procure o ID em `docs-tlf/tasks/*/tasks.md`, `docs-tlf/tasks/tasks.md` e `docs-tlf/tasks/tasks-*.md`. Use `tasks_path` para outros destinos autorizados dentro da mesma curadoria. Compare o ID completo no cabeçalho de tarefa ou na linha da subtarefa, conforme o formato do backlog. Confirme que o arquivo contém uma definição inequívoca do item. Se mais de um backlog ou mais de uma definição corresponder ao ID, peça desambiguação com `needs_creator`. Se não houver backlog, encaminhe ao SDD Implementation Create Tasks. Se o backlog existe e o ID não for encontrado, peça uma referência corrigida.

## 0. Confirmar premissas técnicas

Antes de decidir com base numa afirmação sobre runtime, problema técnico, presença de símbolo, versão, schema, tipo, API ou payload, confirme o alvo e as permissões da sonda empírica. Execute a sonda autorizada e guarde o comando e o fragmento literal pertinente da saída, omitindo dados sensíveis e sinalizando as omissões. Se faltar acesso, mantenha a premissa sem confirmação. Aplique esta regra antes e durante a implementação. Exemplos de sondas úteis seguem na tabela.

| Afirmação | Evidência adequada |
|-----------|--------------------|
| Erro de tipo ou compilação | Compilação ou verificação de tipos do stack. |
| Comportamento de runtime ou CLI | Teste específico, execução controlada da aplicação ou do comando. |
| Existência de símbolo ou módulo | Busca no código, manifesto, exports ou documentação local. |
| Payload ou contrato de API | Chamadas controladas com dados reais de teste, complementadas por testes e fixtures. |
| Schema de banco | Migration, schema versionado ou introspecção autorizada. |

Em tarefa documental, formatação sem efeito semântico, boilerplate de template validado ou alteração mecânica independente de runtime, indique por que a sonda não se aplica. Para decisões apoiadas em comandos, registre também o código de saída. As conclusões devem corresponder à evidência obtida.

## 1. Entender o contexto

Classifique o projeto como documental, código ou misto. Identifique stack, módulos e comandos padrão em README, manifestos, scripts, Makefile, CI e documentação. Leia `README.md`, `AGENTS.md` e instruções do módulo quando existirem. Consulte documentação local e código análogo para determinar taxonomia, arquitetura, interfaces, padrões de testes e convenções de escrita.

Para uma feature, consulte a spec em `docs-tlf/specs/<feature>/spec.md`, o plano e seus anexos em `docs-tlf/planning/<feature>/`, o catálogo em `docs-tlf/planning/interaction-surfaces.md`, a especificação de interface em `docs-tlf/interface-design/<feature>/interface-spec.md` e os checklists em `docs-tlf/checklists/<feature>/`, quando disponíveis. Consulte `docs-tlf/constitution/constitution.md` e as referências reais do backlog. Em um projeto com múltiplos serviços, verifique as instruções, os comandos e a documentação dos serviços envolvidos.

Antes de criar ou adaptar um componente de GUI, consulte o [manual de uso](../../tlf-sdd-interaction-standards/references/component-usage.md) em `docs-tlf/interaction-standards/gui.md` e nas fichas vinculadas em `components/`, quando disponíveis. Confira a API pública real e identifique a configuração ou especialização que atende à tarefa. Se o contrato compartilhado precisar evoluir, respeite a decisão aprovada e encaminhe lacunas ao SDD Interaction Standards.

## 2. Confirmar prontidão

Em caso de [revisão da spec](../../tlf-sdd-3-specification-specify/references/revision-consumption.md) ou de itens retirados, confira primeiro o [escopo vigente do backlog](../../tlf-sdd-8-implementation-create-tasks/references/backlog-revisions.md). Use `request` como contexto opcional. Confira o ID, o pai, os critérios e as dependências antes de alterar arquivos.

- Se o item foi retirado ou a tarefa inteira perdeu a finalidade, preserve o projeto e reporte `task_blocked`, com o motivo e o sucessor conhecido. Não execute o sucessor por conta própria. Se a seleção ou a regra vigente estiver ambígua, use `needs_creator`.
- Se o item ainda exigir comportamento superado ou faltar a definição de trabalho complementar, indique a adequação necessária ao Create Tasks. Uma incompatibilidade que impeça executar o item como solicitado resulta em `task_blocked`, sem alterar o backlog ou a implementação.
- Se o item continua válido, aproveite a execução parcial comprovada, implemente apenas o que resta no recorte e verifique o comportamento vigente. Ao executar a tarefa pai, desconsidere subtarefas retiradas. Confirme novamente os critérios aplicáveis mesmo que o ID e a marca de conclusão sejam os mesmos.

Leia o item completo, as subtarefas pertinentes, criticidade, domínio, `Ref:`, matriz e dependências declaradas. Resolva as dependências aplicáveis antes da implementação. Se uma dependência pendente aparentar já existir, verifique o comportamento e registre a evidência. A atualização de uma dependência comprovada segue a [referência de atualização](backlog-update.md). Se a dependência ainda impedir o item, reporte `task_blocked` e preserve o código. Quando uma divergência crítica conhecida bloquear a tarefa, indique o artefato e o responsável pela resolução.

Para trabalho que afete uma interação humana, confirme a especificação e o contrato de cada interação envolvida. Se o plano exigir Interface Design ou o item referenciar `INT-*` e faltar informação indispensável para o comportamento que será implementado, indique o SDD Planning Interface Design antes de alterar a interação. Encaminhe ao SDD Implementation Analyze quando houver necessidade de cruzar os artefatos antes de prosseguir.

Antes de iniciar qualquer implementação, confirme que o backlog está apto à atualização final, conforme a [referência de atualização](backlog-update.md). Se for necessário esclarecer autorização, localização, configuração explícita ou escopo, use `needs_creator` antes da etapa afetada.

## 3. Planejar os arquivos e as verificações

Classifique o item pelo tipo predominante.

| Tipo | Exemplos |
|------|----------|
| `documentation` | UC, ADR, modelo ou documento de uso. |
| `code` | Implementação de comportamento ou correção vinculada à tarefa. |
| `tests` | Cobertura de comportamento com testes relevantes. |
| `infrastructure` | CI/CD, configuração ou scripts. |

Identifique os arquivos a consultar, criar ou modificar, as verificações necessárias, os riscos e o rollback lógico quando aplicável. Para `INT-*`, inclua estados, permissões, dados reais, form factors, métodos de entrada e evidência esperada. Quando o trabalho já estiver implementado, confronte o estado existente com os critérios e execute as verificações aplicáveis antes de marcar.

Ao modificar um componente compartilhado de GUI, aplique a [análise de impacto](../../tlf-sdd-interaction-standards/references/component-impact.md). Compare os consumidores diretos e indiretos encontrados no código com `Impacto em componentes compartilhados` do plano e `Ref:` da tarefa, quando disponíveis. Confira a compatibilidade das capacidades afetadas e a cobertura das migrações previstas. Relate consumidores omitidos e limite as alterações ao escopo autorizado.

## 4. Implementar

- **Documentação** — Use os templates, os títulos hierárquicos, as tabelas Markdown e a taxonomia do projeto. Use links relativos internos, indique a linguagem dos blocos de código e evite quebras artificiais de parágrafo. Use Mermaid quando pertinente e confira o resultado. Exemplos de convenções locais incluem `UC-{DOMINIO}-NNN`, `ADR-NNN`, `DER-{system}`, `RN-NNN`, `CT-NNN`, `E-NNN`, `RNF-NNN` e `FA{N}`.
- **Código** — Leia as implementações vizinhas, confira assinaturas e reúse padrões aplicáveis. Trate erros com mensagens acionáveis. Preserve o encoding de arquivos editados e use UTF-8 sem BOM em novos textos quando o projeto adotar UTF-8. Em persistência, confira schema, constraints, migrations e bindings. Em transporte, confira rotas, payloads, códigos e versionamento. Em domínio, confira DTOs, VOs, enums e paridade de tipos.
- **Interfaces** — Compare o comportamento atual com a mudança declarada. Em UI gráfica, siga estados, padrões adjacentes, permissões, validações, feedback, acessibilidade, localização, responsividade e integração com dados reais. Em CLI/TUI, siga sintaxe, flags, prompts, stdout, stderr, exit codes, modo não interativo, adaptação ao terminal e acessibilidade textual. Encaminhe a atualização de um contrato curado ao especialista responsável.
- **Precisão e representação** — Aplique a regra vigente ao interpretar, calcular, converter e gravar. Preserve unidades, escala significativa e identidade dos valores nos pontos afetados. Use o momento e o critério de arredondamento aprovados, inclusive nos cálculos intermediários. Impeça truncamentos e substituições por valores padrão fora do contrato. Se faltar uma decisão que altere o resultado, esclareça-a antes de implementar o trecho dependente.
- **Múltiplos módulos** — Siga os tipos, enums, contratos e dependências por todos os módulos afetados. Busque referências residuais após renomeações. Divida alterações em passos verificáveis.
- **Erros e validações** — Siga o contrato da operação e a definição oficial, consultando `docs-tlf/planning/error-catalog.md` quando adotado. Reutilize o erro compatível com a condição e o escopo. Preserve significado, parâmetros permitidos e recuperação nas versões suportadas. Se houver retorno ao usuário, aplique o contrato da interação e as decisões de `docs-tlf/interaction-standards/messages.md`. Nunca deduza regras ou permissões pela redação. Se faltar uma decisão indispensável, indique o responsável pela definição técnica, pela interação ou pelo padrão de mensagem.

Se surgir trabalho em outra camada, interrompa a etapa afetada, revise o plano e prossiga com o que estiver autorizado. Registre trabalho emergente diretamente causado pela execução no backlog conforme a curadoria. Encaminhe separadamente problemas fora do escopo. Ao fechar cada etapa, reconfira internamente o avanço, as verificações e o escopo. Justifique qualquer pendência ao finalizar.

## 5. Testar

Confira os critérios da tarefa e os cenários aplicáveis de `quickstart.md`, quando houver. Use a [referência de evidências de teste](test-evidence.md) para confrontar o alvo previsto com o efetivamente exercitado, identificar substituições e conferir quais casos rodaram. Se descobrir que o teste atingiu outra versão, corrija o alvo dentro da autorização e repita os casos afetados quando possível. Preserve a distinção entre as tentativas.

Execute os testes existentes pertinentes e acrescente cobertura quando a alteração exigir. Use primeiro os comandos do projeto. Para documentação, confira links internos, Mermaid, tabelas, ortografia e terminologia. Quando faltar ferramenta documental, faça a revisão manual pertinente e declare o método.

Nos fluxos de erro afetados, confronte a falha emitida com a reação observada. Exercite código desconhecido, parâmetro ausente e alvo inválido conforme o contrato. Em respostas assíncronas, altere ou reordene um item após o envio. Confira se o erro permanece ligado à identidade e à versão enviadas e se uma resposta superada preserva a edição atual. Antes de oferecer nova tentativa com efeito incerto, confira como o fluxo identifica o que já foi processado.

Quando a transformação puder alterar o significado do dado, derive o resultado esperado da regra aprovada, sem usar a rotina sob teste para calculá-lo. Conforme o risco, exercite limites, entradas com casas decimais excedentes e a ida e volta do dado. Em conversões reversíveis, confira a recuperação do valor original. Para perdas autorizadas, confira a etapa e a diferença permitidas. Registre a entrada sintética, o esperado e o observado no ponto de risco.

Para `INT-*`, combine testes de unidade, componente, integração ou ponta a ponta conforme o risco. Verifique os contratos com dados de teste reais ou com a execução real do comando, complementando os mocks. Renderize a UI gráfica nos form factors declarados e verifique os estados e a acessibilidade. Registre evidência visual quando exigida. Para CLI/TUI, verifique ajuda, stdout, stderr, códigos de saída e modo não interativo quando aplicáveis. Use evidências proporcionais ao risco.

Para mudanças em componentes compartilhados de GUI, verifique os exemplos afetados e execute testes de regressão no componente e nos consumidores conforme o risco. Em `Evidências de interface`, vincule cada capacidade alterada aos resultados, consumidores cobertos e limites da verificação. Se a ficha precisar de atualização, encaminhe ao SDD Interaction Standards a API, o exemplo e o resultado observado. Mantenha pendente o item que exigir essa atualização até confirmá-la no documento curado.

## 6. Validar a qualidade e a consistência

Confira o diff e os critérios da tarefa. Releia seções exigidas, diagramas e links para documentação. Para código, verifique comportamento, erros, problemas de segurança aparentes, compilação e possíveis regressões. Confronte nomenclatura e comportamento entregue com spec, plano, catálogo, interface, backlog e constituição conforme aplicáveis.

### Auditoria da comunicação alterada

Antes de confirmar a conclusão de mudança relevante em GUI, console, relatórios, e-mails ou notificações, chame `audit-interaction-standards` do especialista `tlf-sdd-interaction-standards` pelo executor BigHeads. Envie `project_root`, `task_id`, `scope` e os canais pertinentes, com `source_paths`, `evidence_paths` ou `request` para situar os contratos, comandos e evidências. Use entrega em leitura na chamada padrão. Veja a [referência da auditoria](../../tlf-sdd-interaction-standards/references/audit.md).

Exija o resultado real `audit_completed` e `blocking_count = 0` para marcar os itens dependentes como concluídos. Violação de regra obrigatória e falta de evidência de regra obrigatória bloqueiam a conclusão. Corrija o que for autorizado, ou registre a execução parcial ou bloqueada conforme os efeitos observados. Considere a ausência do executor ou do resultado como verificação pendente. Achados consultivos entram nas observações e deixam os demais critérios de conclusão determinarem o estado. Para canal legado sem fundação, use os contratos já aprovados e registre a lacuna. Encaminhe correções documentais ao curador.

## 7. Executar lint e build

Execute os comandos padrão aplicáveis. Se o projeto não documentar comandos, use os que o stack e os componentes instalados sustentarem, como `npm test`, `npx tsc --noEmit`, `pytest`, `ruff check .`, `mvn verify`, `./gradlew build`, `dotnet test`, `go vet ./...` ou `cargo clippy`. Limite os comandos ao projeto ou módulo relevante e declare por que são aplicáveis.

Corrija falhas dentro do escopo e rode novamente. Quando uma falha for preexistente ou externa ao escopo, registre a evidência e seu efeito sobre a conclusão. Registre comando, código de saída e trecho relevante de output para cada verificação executada. Declare um motivo concreto para cada verificação aplicável que ficou sem execução.

## 8. Preparar a conclusão com evidência

Prepare o relatório com o item selecionado, o tipo, os arquivos e a evidência por verificação. Distinga as verificações aprovadas das falhas e omissões. Use o estado efetivamente confirmado após atualizar o backlog.

Reconfira a validade dos resultados após as últimas alterações e o build. Registre as condições comuns uma vez. Quando a execução sustentar apenas parte do critério, separe a parte confirmada da pendência. Enquanto faltar uma verificação obrigatória do item, preserve as marcas anteriores e deixe o ID fora de `completed_item_ids`. Use os estados da etapa 9 conforme o progresso e o impedimento reais.

```markdown
## Tarefa Executada

**Tarefa**: [ID e nome]
**Tipo**: [Documentação, Código, Testes ou Infraestrutura]
**Status**: [Concluída, Parcial ou Bloqueada]

### Arquivos criados

- `caminho`

### Arquivos modificados

- `caminho` — mudança e relação com a tarefa

### Testes e validações

[Alvo e versão observados, como foram identificados, ambiente e simulações relevantes.]

- [x] Critério e `comando` ou procedimento — código de saída quando houver, resultado esperado, observado e alcance da evidência
- [ ] Critério e verificação pendente — falha, bloqueio, omissão ou limite da prova e o que falta verificar

### Evidências de interface

- `INT-*` — estados, form factors, acessibilidade, evidência visual ou resultado do comando, conforme aplicável

### Backlog e próximos passos

- Itens confirmados, marcações efetivas, trabalho emergente e riscos ou pendências
```

## 9. Atualizar e conferir o backlog

Aplique a [referência de atualização](backlog-update.md) como última alteração funcional da execução. Compare os checkboxes com o que foi validado, atualize apenas os itens autorizados e releia o resultado. Uma tarefa com subtarefas está concluída quando os itens necessários e as verificações exigidas tiverem evidência. Ao executar uma única subtarefa, reporte o estado dessa subtarefa e calcule a situação do pai pelo backlog vigente. Depois da conferência, siga as regras de versionamento aplicáveis e entregue o relatório final.

Use os outcomes abaixo quando o item estiver identificado e a tentativa tiver um estado terminal relatável. Nesses casos, `result.status = completed` indica que a execução produziu um relatório com um desses estados.

- **Concluída** (`task_completed`) — O item atende aos critérios e está sincronizado com o backlog, inclusive quando a conclusão anterior foi confirmada sem nova edição.
- **Parcial** (`task_partial`) — Houve progresso ou alterações, com trabalho, verificação exigida ou sincronização ainda pendente. Registre os itens confirmados e o impedimento.
- **Bloqueada** (`task_blocked`) — O item identificado tem impedimento concreto e a execução ficou sem progresso verificável. Indique a dependência, artefato ou responsável necessário.

Inclua `task_id`, `task_type`, `backlog_path`, `backlog_update`, `created_paths`, `modified_paths`, `completed_item_ids`, `emergent_item_ids` e `execution_report`. Use caminhos relativos à raiz com `/` e listas sem duplicatas. Liste apenas gravações efetivas desta execução em `created_paths` e `modified_paths`. Inclua em `completed_item_ids` os IDs verificados nesta execução cuja conclusão foi confirmada no backlog. Inclua em `emergent_item_ids` os IDs efetivamente inseridos. Uma lista vazia indica ausência de itens dessa natureza.

Use `needs_creator` quando seleção, esclarecimento ou autorização permitir avançar com segurança. Use `continue` quando puder retomar sem resposta do criador e houver trabalho a realizar. Use `failed` quando não for possível estabelecer um item executável ou prosseguir por um impedimento técnico sem estado de execução relatável. Informe em `summary` o ponto atingido e os efeitos de qualquer gravação já feita.

Para próximos passos, indique a próxima tarefa pendente, o SDD Implementation Review Task para revisão de progresso ou o SDD Implementation Analyze para divergências entre artefatos, conforme o resultado.
