# Planning Plan

Gere um plano técnico de implementação a partir de uma feature spec suficientemente clara. Use este trabalho para definir arquitetura, dependências, tecnologias de interação, modelo de dados, contratos, estrutura do projeto e cenários de validação. A entrega é documentação técnica. O Specify e o Clarify respondem pelo conteúdo funcional da spec. O detalhamento de telas e comandos, a decomposição em tarefas e a implementação pertencem a trabalhos posteriores.

## Entradas e recursos

- `project_root` é obrigatório e deve apontar para a raiz acessível do projeto consumidor. Resolva um caminho relativo a partir do diretório de trabalho.
- `spec_path` e `feature_short_name` são opcionais. Resolva um caminho relativo a partir de `project_root`. O identificador tem de duas a quatro palavras em kebab-case ASCII, com letras minúsculas e dígitos. Se os dois campos estiverem presentes, devem indicar a mesma spec. Se divergirem, consulte o criador.
- `briefing_path` e `constitution_path` são opcionais. Resolva caminhos relativos a partir de `project_root`. Se forem fornecidos, consulte os documentos indicados. Se uma fonte explicitamente indicada estiver inacessível, peça a localização correta ou confirmação de que pode seguir com as fontes disponíveis. Para uma constituição aplicável, confirme qual documento rege o trabalho antes de prosseguir.
- `request` é opcional. Use-o para identificar o recorte do planejamento ou da revisão. Se estiver ausente ou em branco, use o escopo da spec.
- `message_to_creator` e `creator_response` são campos opcionais de retomada. Omita ambos na chamada inicial. Na sessão original, retome com a resposta. Fora da sessão original, reapresente as entradas, a solicitação e a resposta correspondentes e o contexto que identifica a fase, as fontes, as decisões e as autorizações pendentes. Se faltar contexto indispensável, solicite-o antes de aplicar a decisão ou gravar.
- A execução exige capacidade de ler a spec, as instruções, as fontes pertinentes e os templates. Alterações exigem autorização e acesso de gravação aos destinos curados. Confira os recursos antes da etapa que depende deles.

## Entregáveis

| Artefato | Localização a partir da raiz do projeto | Quando se aplica |
|----------|-----------------------------------------|------------------|
| Plano técnico | `docs-tlf/planning/<feature-short-name>/plan.md` | Toda feature planejada. |
| Pesquisa | `docs-tlf/planning/<feature-short-name>/research.md` | Quando a Fase 0 esclarecer lacunas técnicas, avaliar alternativas ou registrar decisões novas relevantes. |
| Modelo de dados | `docs-tlf/planning/<feature-short-name>/data-model.md` | Quando entidades, relacionamentos, estados ou garantias de integridade exigirem modelagem no recorte. |
| Contratos | `docs-tlf/planning/<feature-short-name>/contracts/*.md` | Quando houver interfaces externas aplicáveis, como APIs, CLI ou eventos. |
| Quickstart | `docs-tlf/planning/<feature-short-name>/quickstart.md` | Quando houver fluxos críticos para validação. É obrigatório nas condições da Fase 1. |
| Catálogo de superfícies | `docs-tlf/planning/interaction-surfaces.md` | Um por projeto que tenha superfícies de interação humana. |
| Catálogo de erros | `docs-tlf/planning/error-catalog.md` | Compartilhado e opcional. Avalie a necessidade em todo planejamento, inclusive sem interface humana. |

Use nomes descritivos em minúsculas para os Markdown em `contracts/`. Mantenha os arquivos existentes e a pesquisa que continuem válidos e pertinentes ao escopo. Siga a [curadoria do planejamento](planning-curation.md) para todas as gravações.

## Etapa 1 — Contexto

### Localizar a spec

Use `spec_path` ou o caminho `docs-tlf/specs/<feature-short-name>/spec.md` determinado pelo identificador. Na ausência de ambos, liste as specs existentes nesse diretório e peça ao criador que escolha uma. Confira se o caminho resolvido identifica o `spec.md` existente da feature dentro de `docs-tlf/specs/`. Se o arquivo solicitado estiver ausente ou não houver specs disponíveis, retorne `failed` e oriente o criador a usar o SDD Specification Specify.

### Carregar documentos e inspecionar o projeto

- Leia a spec e extraia histórias priorizadas, requisitos, entidades, critérios de sucesso, casos extremos, cobertura e diferenças intencionais entre interfaces e marcadores `[NEEDS CLARIFICATION]`.
- Leia `AGENTS.md`, `README.md` e as instruções pertinentes aos diretórios da feature e do planejamento, quando existirem.
- Consulte `docs-tlf/constitution/constitution.md` quando existir e nenhuma alternativa tiver sido fornecida. Para um briefing não indicado, procure o documento pertinente em `docs-tlf/discovery/`. Se a escolha entre candidatos plausíveis afetar o planejamento, consulte o criador.
- Leia o catálogo vigente em `docs-tlf/planning/interaction-surfaces.md`, os artefatos existentes da feature, incluindo `research.md`, e as decisões arquiteturais pertinentes quando disponíveis. Revalide fontes, premissas e decisões anteriores antes de reaproveitá-las.
- Consulte `docs-tlf/planning/error-catalog.md` quando houver, os contratos de falha aplicáveis e os registros oficiais dos produtores e consumidores. Verifique se já há uma decisão sobre a identidade e a exposição de erros no projeto.
- Avalie se interpretar, calcular, comparar, converter, gravar ou apresentar um valor pode mudar o resultado esperado. Quando pertinente, aplique [precisão e representação de dados](data-representation.md). Identifique os exemplos que distinguem resultados aceitáveis. Esclareça as lacunas funcionais impeditivas antes de escolher uma representação técnica.
- Registre os caminhos e fatos relevantes para as decisões. Contexto recebido para leitura não amplia o escopo autorizado de gravação.

Uma spec suficientemente clara sustenta decisões técnicas sem mudar requisitos ou escopo funcional. Uma lacuna factual sobre o comportamento pertence ao criador ou à clarificação da spec. Use `needs_creator` para resolver o impedimento ou encaminhar ao SDD Specification Clarify. Uma dúvida técnica admissível pode ser resolvida na Fase 0.

### Revisão do planejamento

Quando a spec mudar, aplique as [regras de revisão](../../tlf-sdd-3-specification-specify/references/revision-consumption.md). Confronte os requisitos e aceites afetados com o plano e siga seus vínculos até a pesquisa, o modelo, os contratos, as superfícies e os cenários de validação pertinentes. Reavalie a aplicabilidade de Interface Design e mantenha a verificação da constituição nas etapas 2 e 7. Restrinja a escrita às diferenças necessárias.

- Preserve decisões compatíveis. Se uma decisão for substituída, identifique a anterior, o motivo e a sucessora onde a decisão estiver documentada. Em `research.md`, preserve a numeração de `Decision N` e vincule a nova decisão à anterior.
- Ao retirar ou desdobrar uma regra, atualize os vínculos e resultados esperados. Identifique como histórico o conteúdo superado que for mantido. Confira os demais consumidores antes de propor a retirada de um contrato ou de uma superfície compartilhada. Se apenas esta feature deixar de usar uma superfície, preserve o `SURF-*` no catálogo.
- Se o desenho já atender à revisão, informe os artefatos conferidos como `unchanged`. Evite repetir pesquisa, decisões ou cenários equivalentes.

## Etapa 2 — Constitution Check

Quando existir constituição aplicável, verifique cada princípio `MUST` e `SHOULD` contra a spec e o contexto. Registre `PASS`, `FAIL` ou `N/A` com evidência e justificativa para cada princípio. A verificação é obrigatória antes da Fase 0 e será repetida após a Fase 1.

```markdown
## Constitution Check

*GATE: Deve passar antes do Phase 0. Rechecar após Phase 1.*

| Princípio | Status | Notas |
|-----------|--------|-------|
| [Nome] | PASS / FAIL / N/A | [Evidência, fundamento ou ação necessária] |
```

Um `FAIL` em `MUST` bloqueia o trabalho. Revise o plano se a tensão puder ser resolvida no escopo. Se a resolução exigir mudar a spec ou a constituição, indique o princípio e o conflito e solicite a decisão por `needs_creator`. Preserve a spec e a constituição. Quando houver espaço para exceção à recomendação, fundamente-a e aplique a governança vigente. Quando não existir constituição, registre `N/A` e `No constitution found` no plano.

## Etapa 3 — Technical Context

Preencha `Technical Context` conforme o [template do plano](../templates/plan.md). Faça o inventário da linguagem, das dependências, da persistência, dos testes, da plataforma, do tipo de projeto, das metas de desempenho, das restrições e da escala. Investigue antes de marcar uma lacuna:

- Manifestos como `pom.xml`, `go.mod`, `package.json`, `pyproject.toml` e `Cargo.toml` para linguagem, versão e dependências.
- `Dockerfile`, Compose ou manifests Kubernetes, quando pertinentes, para plataforma e ambiente.
- Convenções em `AGENTS.md`, os padrões reais do código para testes e persistência e as decisões por canal no catálogo vigente.

Identifique os campos provisórios que ainda precisam de decisão. Mantenha o vínculo com as fontes para que as inferências possam ser verificadas.

## Etapa 4 — Fase 0: pesquisa

Resolva cada dúvida técnica antes de projetar os artefatos da Fase 1. Pesquise o projeto e verifique práticas adequadas ao contexto das dependências e tecnologias consideradas. Distinga as decisões que decorrem da spec, da constituição ou do código e as que exigem escolha. Para uma decisão indispensável sem evidência suficiente, apresente alternativas ao criador e aguarde a resposta.

Para cada superfície humana `FULL` ou `PARTIAL`, verifique linguagem, framework ou runtime, plataforma, form factors, estratégia nativa, responsiva ou compartilhada, design system e módulo real. Reaproveite as decisões compatíveis do catálogo. Quando houver decisão nova ou desconhecido a esclarecer, use o [template de pesquisa](../templates/research.md). Registre uma seção `## Decision N` por tópico, com `Decision`, `Rationale` e `Alternatives considered`.

Antes de propor um componente de GUI, consulte o [manual de uso](../../tlf-sdd-interaction-standards/references/component-usage.md) do projeto em `docs-tlf/interaction-standards/gui.md` e nas fichas de `components/` vinculadas ali, quando disponíveis. Confira as capacidades, a API pública e os exemplos na versão da biblioteca utilizada. Se uma configuração ou composição existente atender ao requisito, registre o reúso na arquitetura da superfície. Para uma lacuna, justifique a escolha entre evoluir o componente compartilhado, especializá-lo ou criar outro. Distinga ausência de documentação de ausência de capacidade.

Quando a feature alterar a persistência, identifique os caminhos de gravação e a política aprovada. Avalie gatilhos, procedimentos e funções pelos efeitos que produzem. Diferencie mecanismos de integridade, como chaves estrangeiras e restrições de unicidade, de decisões de negócio, como autorizar uma transição de estado.

Quando a feature definir, alterar ou depender de regras de acesso, consulte [permissões e autorização](authorization.md). Relacione os requisitos aos mecanismos existentes e aos pontos em que cada operação e entrega de dados precisa respeitar a decisão. Trate dúvidas sobre quem deve ter acesso como lacunas funcionais da Etapa 1.

Quando a feature depender de mudanças de estado, vigência, conservação ou remoção de registros, consulte [ciclo de vida dos registros](record-lifecycle.md). Confira os efeitos previstos na spec sobre os vínculos e o histórico antes de escolher a representação técnica. Reaproveite garantias existentes que atendam ao recorte.

Quando operações puderem interferir entre si, consulte [operações concorrentes](concurrency.md). Parta do resultado exigido pela spec e confira o que a arquitetura já garante. Avalie alternativas apenas para as lacunas relevantes. Se faltar uma decisão sobre quais efeitos o negócio aceita, siga o tratamento de lacunas funcionais da Etapa 1.

Para nomes únicos, siga a [referência de normalização e unicidade](name-uniqueness.md). Confira na spec a equivalência, o escopo, os estados participantes e as exceções. Encaminhe lacunas funcionais relevantes à clarificação antes de escolher o mecanismo de comparação. Avalie o impacto da política sobre os dados existentes.

Para valores sujeitos a conversão ou perda de precisão, confira a capacidade real dos produtores, intermediários e consumidores. Compare alternativas nas [fronteiras afetadas](data-representation.md#representação-e-conversões), inclusive para dados históricos e versões em uso.

Se uma decisão de negócio no banco exigir exceção, vincule o ADR que registra escopo, justificativa, responsável, aprovação, efeitos, concorrência e testes. Se a governança aceitar esse formato, use uma seção `Decision N` de `research.md` como ADR. Quando faltar uma autorização indispensável, use `needs_creator`. Preserve os limites de curadoria e o bloqueio por violação de `MUST`.

Encerre a fase com as decisões técnicas aplicáveis fundamentadas. Para um assunto tratado por outra etapa, registre o encaminhamento e o motivo quando o assunto não impedir o design. Lacunas técnicas que afetam o design e lacunas funcionais que afetam o escopo impedem a Fase 1 e a conclusão do plano.

## Etapa 5 — Fase 1: design

Inicie após a Fase 0 e com os desconhecidos críticos resolvidos.

### Precisão e representação de dados

Quando aplicável, registre em `plan.md` a estratégia e a fonte da regra. Se houver modelo de dados, use os campos existentes ou a matriz opcional de `data-model.md` para relacionar valores, restrições e transformações. Nos contratos, detalhe a representação na entrada e na saída de cada operação afetada. Em um fluxo interno sem modelo ou contrato separado, mantenha a decisão no plano. Vincule as definições compartilhadas sem duplicá-las.

### Modelo de dados

Use o [template de modelo de dados](../templates/data-model.md) quando o recorte exigir modelagem. Crie uma seção `## Entity: Name` por entidade relevante. Documente os campos, tipos, restrições, relacionamentos e transições de estado quando aplicáveis. Vincule as entidades aos requisitos e às decisões da pesquisa.

Quando o recorte afetar garantias de integridade, preencha a matriz de persistência e integridade de `data-model.md` e vincule-a em `Storage` no plano. Inclua garantias existentes das quais um novo caminho de gravação dependa. Registre cada regra uma vez, inclusive quando envolver várias entidades.

- Identifique o requisito, o escopo da regra, a camada que decide a operação e o mecanismo que garante o resultado em todos os caminhos de gravação. Vincule a política e o ADR aplicáveis.
- Para uma regra que deve valer sob concorrência, especifique a garantia atômica adequada à tecnologia. Por exemplo, uma consulta prévia pode orientar a pessoa, mas duas inclusões simultâneas ainda podem encontrar o mesmo código livre. Uma restrição única sobre catálogo e código pode assegurar uma única inclusão nesse escopo.
- Delimite o que precisa ser gravado em conjunto. Em caso de falha parcial, indique o que permanece confirmado, o que se desfaz e como concluir ou compensar a operação sem duplicar efeitos.
- Ao introduzir ou alterar uma restrição sobre dados existentes, indique como detectar incompatibilidades, qual tratamento foi autorizado e como verificar a migração. Encaminhe ao criador decisões de negócio pendentes, como qual registro preservar em uma duplicidade.

Para cada regra de nome único, vincule na matriz de integridade a grafia persistida, a comparação técnica e a garantia por escopo aos [cenários de verificação](name-uniqueness.md#verificação). Confira a coerência dos exemplos entre a spec, o modelo, os contratos e o quickstart aplicáveis.

### Catálogo de superfícies de interação

Quando houver CLI, TUI, desktop, web, mobile web, Android, iOS ou outra superfície humana no projeto, use o [template do catálogo](../templates/interaction-surfaces.md) para criar ou atualizar o catálogo compartilhado. Use IDs estáveis `SURF-*`, preserve os IDs existentes e documente atores, plataformas e form factors, cobertura de produto, tecnologias, runtime, estratégia de entrega, design system, módulo real e estado da decisão. Preserve as decisões fora do escopo e registre a origem e a justificativa das alterações no histórico.

Relacione no plano as superfícies da spec pelo identificador, com sua cobertura funcional e o vínculo com a decisão do catálogo. O catálogo é a fonte da decisão tecnológica por superfície. No plano, marque `Interface Design Applicability` como `REQUIRED` se a feature criar, alterar ou remover uma interação humana no escopo planejado. Use `N/A — motivo` quando a etapa não se aplicar. Estados, telas e comandos detalhados pertencem ao Interface Design.

### Impacto em componentes compartilhados

Quando a feature criar, alterar, substituir ou remover um componente compartilhado de GUI, siga a [análise de impacto](../../tlf-sdd-interaction-standards/references/component-impact.md) e preencha a matriz do plano. Omita a seção para simples consumo da API vigente sem mudança compartilhada.

- Identifique a origem, o componente público e a capacidade afetada. Rastreie usos diretos e indiretos no código, nas composições e nos contratos de interação. Cite evidências, limites da busca e consumidores ainda sem confirmação. Use `SURF-*` e `INT-*` existentes ou descreva a jornada até que Interface Design atribua o ID.
- Compare o comportamento atual com o proposto por consumidor, inclusive valores padrão e efeitos observáveis mesmo quando a assinatura se mantém. Justifique a compatibilidade, a decisão e a sequência de migração quando necessária. Identifique impactos fora da feature e encaminhe-os aos responsáveis, preservando o escopo autorizado.
- Encaminhe a criação ou revisão das fichas e exemplos do manual ao SDD Interaction Standards. Identifique as demonstrações e os testes a atualizar na implementação. Planeje regressões por comportamento afetado, incluindo consumidores que devem conservar o resultado anterior. Vincule os cenários críticos ao `quickstart.md` quando aplicável.

### Contratos de erros

Aplique os [critérios de definição e reutilização](error-contracts.md). Registre no plano o modelo aplicável, a justificativa e a fonte oficial, inclusive quando a decisão for dispensar o catálogo. Se o recorte exigir uma definição compartilhada ou um índice, use o [template de catálogo de erros](../templates/error-catalog.md). Preserve os escopos e códigos existentes. Nos contratos da feature, vincule cada falha à operação e indique apenas os detalhes próprios da fronteira. Para uma operação interna sem contrato externo, registre a decisão pertinente no plano.

### Contratos de interface

Para APIs, CLI, eventos e demais interfaces externas afetadas, use o [template de contratos](../templates/contracts.md). Separe os grupos de endpoints, comandos ou eventos em arquivos de `contracts/` e descreva entradas, saídas, autenticação, autorização, validações e erros aplicáveis. Ferramentas puramente internas que não exponham uma interface externa do recorte dispensam estes arquivos.

Quando houver conflito de integridade observável, defina como reconhecê-lo no contrato e qual recuperação é segura. Distinga recusa confirmada, falha parcial e resultado incerto quando aplicáveis. Exponha somente efeitos autorizados, sem revelar dados de outros registros ou detalhes internos do banco. Para o retorno à pessoa, aplique os [padrões de mensagem do canal](../../tlf-sdd-interaction-standards/references/fundamental-components.md#conflitos-de-integridade).

### Quickstart e cenários de validação

Use o [template de quickstart](../templates/quickstart.md) para descrever os passos e resultados observáveis dos fluxos críticos. Inclua o caminho de sucesso e pelo menos um cenário de erro. Use as seguintes condições:

- **Fronteira backend e frontend** — Inclua `Roundtrip End-to-End` com chamada real ao backend, captura do payload e comparação de nomes de campos, tipos e enums contra o contrato declarado e o consumo pelo frontend. O cenário proposto usa a integração real.
- **Interface Design `REQUIRED`** — Inclua `Human Interaction Roundtrip`, partindo de uma interação humana crítica, atravessando o contrato real e terminando no estado, erro ou retorno observável aprovado. O detalhamento da interação será feito na etapa apropriada.
- **Precisão e representação** — Nos fluxos críticos afetados, incorpore aos cenários os [casos de verificação](data-representation.md#verificação) que revelem perda de valor ou mudança de significado. Indique os resultados esperados nos pontos de transformação e ao final.
- **Persistência** — Para os fluxos críticos com regras na matriz de integridade, vincule os cenários às respectivas regras. Cubra gravações concorrentes, conflito e falha parcial conforme o risco. Declare o resultado de cada tentativa e o estado final dos dados, inclusive após recuperação. Por exemplo, duas inclusões válidas e concorrentes de um código livre e exclusivo por catálogo devem produzir um registro e um conflito no mesmo catálogo. Em catálogos distintos, ambas devem ter sucesso.

Para cada cenário, aplique as [orientações de planejamento da verificação](../../tlf-sdd-10-implementation-execute-task/references/test-evidence.md#planejar-a-verificação). Relacione o critério às condições que tornam o resultado conclusivo. Quando houver mais de uma versão ou ambiente possível, indique como reconhecer o alvo certo. Especifique as simulações aceitáveis e os limites do que demonstram, preservando os percursos reais exigidos acima.

Identifique como planejadas as verificações que dependam da implementação e diferencie-as de verificações executadas durante o trabalho.

### Convenções de borda

Quando a feature atravessar fronteiras entre camadas, inclua `## Convenções de Borda` no `plan.md` entre `Project Structure` e `Complexity Tracking`. Declare case style, mecanismo de validação e fonte da verdade por fronteira. Identifique a responsabilidade e a localização do mapeamento e onde se validam request, response ou ambos. O formato abaixo é ilustrativo e deve ser preenchido com as convenções reais do projeto.

```markdown
## Convenções de Borda

| Camada | Case style | Validação | Fonte da verdade |
|--------|------------|-----------|------------------|
| DB columns | snake_case | constraint e migração | `migrations/*.sql` |
| Backend DTO | camelCase | validação do DTO | DTOs do backend |
| Frontend DTO | camelCase | validação no consumo | tipos compartilhados |
| API payload | camelCase | schema nas duas pontas | `contracts/*.md` |
| URL query/path params | kebab-case | roteador | rotas |

**Mapper layer (DB <-> DTO)**: [localização e responsável]

**Validação de schema**: [request, response ou ambos, com localização]
```

Para uma feature de camada única, registre `N/A — single-layer`.

### Comunicação com o usuário

Preencha a seção do template com os canais que a feature cria ou altera. Use uma linha por canal. Os IDs são `gui`, `console`, `reports`, `emails` e `notifications`. Use `NEW` para a introdução do canal no projeto e `EXISTING` para alterações em canais já existentes. Indique o fluxo, os `SURF-*` quando existirem e o vínculo com a fundação aprovada. Para um recorte sem comunicação ao usuário, use `N/A` nas duas primeiras colunas e justifique na terceira.

Indique a [fundação do Interaction Standards](../../tlf-sdd-interaction-standards/references/foundation.md) como insumo para o detalhamento de um canal novo e de canais em adoção do SDD. A etapa de planejamento publica o plano para orientar a fundação. Relatórios, e-mails e notificações entram nessa tabela quando a feature os afetar. A aplicabilidade de Interface Design conserva seu critério de interação humana.

## Etapa 6 — Consolidar o plano

Preencha o [template do plano](../templates/plan.md) com o objetivo e a abordagem, o contexto técnico resolvido, a arquitetura das superfícies, o Constitution Check, a documentação associada e a estrutura real do projeto. Confira a existência dos caminhos que o plano apresenta como atuais. Identifique separadamente a estrutura que será criada pela implementação quando isso for necessário para explicar o design. Use links relativos ao arquivo que os contém para os artefatos pertinentes.

Preencha `Complexity Tracking` somente para decisões que precisem de justificativa conforme a constituição. Registre a necessidade e a alternativa mais simples considerada. O registro de complexidade não substitui a conformidade com um `MUST`.

## Etapa 7 — Revalidar a constituição

Após o design, repita a verificação dos princípios aplicáveis. Compare pesquisa, modelo, contratos, catálogos aplicáveis, quickstart e plano. Corrija conflitos resolvíveis no escopo, atualize a tabela e repita as verificações afetadas. Se persistir violação de `MUST`, consulte o criador antes da conclusão e do salvamento. O trabalho só fica pronto quando os princípios obrigatórios forem atendidos e as lacunas impeditivas estiverem resolvidas.

## Etapa 8 — Salvar, conferir e relatar

Confira a autorização, os caminhos, as versões atuais e a [curadoria do planejamento](planning-curation.md) antes de gravar. Se houver aprovação prévia exigida, apresente os artefatos propostos, os efeitos das alterações e a criação da curadoria, quando aplicável. Prepare e confira o conjunto antes da gravação. Preserve encoding, quebras de linha e conteúdo fora do escopo em edições.

Grave primeiro os artefatos de apoio que o plano referencia, incluindo os catálogos com alterações. Confira cada gravação e grave `plan.md` depois de verificar as dependências e os links. Se um arquivo novo surgir entre as verificações e a criação, preserve-o e reavalie o caso. Se houver falha parcial, informe os arquivos efetivamente gravados e o que ficou pendente. Em nova tentativa, confira o estado atual, preserve mudanças alheias e complete apenas o que faltar no escopo autorizado.

Antes de concluir, confirme que os arquivos e links pertinentes existem, que os catálogos mantêm IDs estáveis, que os contratos e cenários de validação são coerentes e que o plano não contém `NEEDS CLARIFICATION` pendente. Registre a aplicabilidade de Interface Design com o motivo quando for `N/A`. Em `artifacts`, inclua o catálogo de erros uma única vez quando aplicável e conferido. Fontes externas apenas consultadas ficam no relato das fontes.

Na entrega, liste os artefatos aplicáveis criados, atualizados ou conferidos sem alterações, o resultado da constituição e as fontes usadas. Indique, conforme o plano, Interface Design quando aplicável, checklist de requisitos, criação de tarefas e análise de consistência após a decomposição.

## Resultados e estados

- **Plano pronto** (`plan_ready`) — O plano e os artefatos aplicáveis foram conferidos no diretório curado. Use `completed`. Devolva `plan_path`, `feature_short_name`, `artifacts`, `constitution_status`, `interface_design_applicability` e `curation_file_created`. Use caminhos relativos com `/`. Inclua `plan_path` uma única vez em `artifacts` e liste cada outro artefato conferido uma única vez, com `path` e `status` igual a `created`, `updated` ou `unchanged`. Use `constitution_status` igual a `PASS` ou `N/A` conforme o resultado final. Em `summary`, informe a síntese, as fontes pertinentes, as razões relevantes e o próximo passo.
- Use `needs_creator` para seleção da spec, lacunas impeditivas, conflito constitucional, dúvida de curadoria ou falta de decisão ou aprovação indispensável. Indique a ação necessária e, no resumo, a fase e o progresso.
- Use `continue` se o trabalho puder avançar em outra chamada sem depender de resposta do criador. Indique o ponto de retomada.
- Use `failed` quando faltar recurso indispensável, quando a spec não for encontrada ou quando a execução depender de uma resposta que o ambiente não possa retomar. Informe a razão, a etapa alcançada e, se houver, o estado das gravações parciais.
