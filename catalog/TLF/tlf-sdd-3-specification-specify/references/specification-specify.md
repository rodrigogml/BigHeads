# Specification Specify

Transforme a descrição de uma feature em uma especificação funcional de SDD. A spec explica o que as pessoas precisam e por quê. Use este trabalho para uma nova feature, capacidade, jornada ou requisito funcional amplo que precise de alinhamento antes do planejamento técnico.

Briefing e constituição são recomendados. O briefing contextualiza a feature e a constituição orienta escopo, princípios e critérios de qualidade. Se essas fontes estiverem ausentes, use o contexto disponível e esclareça as lacunas relevantes. Para uma spec existente, indique o SDD Specification Clarify quando houver uma ambiguidade ou `specification-revise` quando o pedido mudar deliberadamente o comportamento definido. Preserve a spec existente neste trabalho. Para bugfix, refactor, tarefa técnica ou ajuste pontual, apresente a rota apropriada na triagem.

## Entradas e recursos

- `project_root` é obrigatório. Deve apontar para a raiz acessível do projeto consumidor. Resolva um caminho relativo a partir do diretório de trabalho.
- `feature_description` é a descrição obrigatória da feature em linguagem natural. Use-a para avaliar a relevância do SDD e identificar atores, ações, dados, restrições e cobertura funcional.
- `feature_short_name` é opcional. Quando informado, deve conter de duas a quatro palavras em kebab-case ASCII com letras minúsculas e dígitos. Quando omitido, derive o nome a partir da descrição.
- `briefing_path` e `constitution_path` são opcionais. Resolva caminhos relativos a partir de `project_root`. Se omitidos, consulte respectivamente `docs-tlf/discovery/` e `docs-tlf/constitution/constitution.md`, conforme indicado na etapa de análise. Se um caminho explícito estiver inacessível e a fonte fizer diferença, peça ao criador outra fonte ou confirmação de que pode prosseguir.
- `message_to_creator` e `creator_response` são campos opcionais de retomada. Omita ambos na chamada inicial. Na mesma sessão, retome com a resposta. Sem a sessão original, reapresente as entradas, a solicitação e a resposta correspondentes, além do histórico indispensável para recuperar a triagem, as decisões e o rascunho discutido. Se faltar contexto que afete a continuidade, peça somente o que for necessário para retomá-la.
- A execução exige acesso de leitura às instruções, às fontes de contexto e aos recursos do especialista. A gravação exige autorização e acesso ao diretório curado. Verifique a disponibilidade do recurso antes da etapa que depende dele.

## Entregáveis

Na rota SDD confirmada, produza um Markdown com status `Draft` em `docs-tlf/specs/<feature-short-name>/spec.md`. Inclua cobertura funcional por interface, jornadas priorizadas com cenários de aceite, casos extremos, requisitos funcionais, entidades quando aplicáveis e critérios de sucesso mensuráveis. Registre no máximo três ambiguidades críticas como `[NEEDS CLARIFICATION: pergunta específica]`.

Se a feature já estiver especificada, devolva o caminho da spec existente para o criador decidir como refiná-la. Se for escolhida uma rota alternativa, entregue a orientação correspondente para a orquestração dar continuidade. Em ambos os casos, encerre sem gravar artefatos.

## Etapa 0 — Triagem obrigatória

### Classificar o pedido

- **Feature nova** — Capacidade que ainda não existe. O SDD completo costuma valer para jornadas, papéis ou regras de negócio múltiplos.
- **Ajuste ou extensão pontual** — Mudança pequena em feature existente, como um campo ou uma regra adicional. Avalie execução direta ou caso de uso pontual.
- **Bugfix** — Correção de comportamento incorreto. Recomende o fluxo de correção de bugs.
- **Refactor ou tarefa técnica** — Mudança interna sem impacto funcional observável. Recomende execução direta, uma tarefa técnica ou um ADR, conforme o caso.

Avalie se há pelo menos duas jornadas independentes, múltiplos atores, regras ou casos extremos relevantes, necessidade de alinhamento entre stakeholders ou trabalho para mais de uma sessão. Quando a maioria dos sinais estiver ausente, considere execução direta, caso de uso ou ADR.

### Apresentar a análise e aguardar a decisão

Apresente o formulário a seguir em `message_to_creator` e retorne `needs_creator`.

```markdown
## Triagem do pedido

**Classificação**: [Feature nova | Ajuste pontual | Bugfix | Refactor]

**Análise de relevância SDD**:
- [Justificar por que vale ou não vale gerar spec completa]
- [Citar sinais específicos do pedido]

**Opções**:

1. **Executar direto** — resolver o pedido sem gerar artefatos SDD
   (recomendado se: escopo pequeno, bugfix, refactor, ajuste inline)
2. **Criar feature SDD completa** — gerar spec + seguir pipeline
   (recomendado se: feature com stories múltiplas, stakeholders, backlog)
3. **Alternativa sugerida**: [ex: criar UC clássico, ADR, rodar bugfix]

Qual caminho prefere?
```

Aguarde confirmação explícita da rota SDD antes de iniciar a etapa 1. Mantenha o repositório sem alterações enquanto aguarda. Se o criador escolher execução direta ou a alternativa sugerida, retorne `request_routed` com a orientação para encaminhar o pedido.

## Etapa 1 — Análise

### Extrair informações da descrição

- **Atores** — Usuários, administradores e sistemas envolvidos.
- **Ações** — Comportamentos e resultados que a feature permite.
- **Dados** — Entidades e informações relevantes para a jornada.
- **Restrições** — Limites, regras, condições e escopo excluído.
- **Interfaces** — Superfícies humanas afetadas e cobertura funcional esperada.

### Ler o contexto do projeto

Leia `README.md`, `AGENTS.md` e as instruções do diretório de especificações, quando existirem. Use briefing e constituição em modo de leitura. Se `briefing_path` estiver ausente, consulte `docs-tlf/discovery/` pelos arquivos `YYYYMMDD-briefing.md` ou `YYYYMMDD-briefing-NN.md`. Use a versão pertinente mais recente quando identificável. Peça indicação ao criador se houver candidatos plausíveis e a escolha afetar a spec. Se `constitution_path` estiver ausente, consulte `docs-tlf/constitution/constitution.md` quando existir. Confira a [curadoria de specs](specs-curation.md) e leia as specs relevantes em `docs-tlf/specs/` para evitar duplicatas. Identifique no resultado as fontes que moldaram a spec e explicite as suposições que influenciaram escopo ou critérios de aceite.

## Etapa 2 — Estrutura e duplicatas

Use o short name informado ou derive de duas a quatro palavras em kebab-case ASCII. Prefira ação e substantivo quando possível e preserve siglas e termos que identifiquem a feature. Exemplos incluem `user-auth`, `oauth2-api-integration` e `analytics-dashboard`.

Confira se uma spec existente já cobre a mesma feature, inclusive sob outro slug. Se cobrir, devolva `spec_already_exists` com o caminho e o short name existentes. Quando a sobreposição impedir determinar se a feature é a mesma, esclareça a distinção com o criador. Se o slug estiver ocupado por outra feature, proponha um short name diferente e confirme a escolha antes de gravar. Ao escolher o destino, aplique a [curadoria de specs](specs-curation.md). Prepare o conteúdo em memória e deixe a criação da pasta para a etapa de salvamento.

## Etapa 3 — Especificação

Preencha o [template de feature spec](../templates/feature-spec.md) com conteúdo concreto. Consulte o [exemplo de uma boa spec](../examples/spec-good.md) para jornadas testáveis e critérios mensuráveis, e o [catálogo de anti-padrões](../examples/spec-bad.md) para detectar dependência entre stories, critérios técnicos, requisitos vagos, marcadores em excesso e canais escolhidos por conveniência.

### User Scenarios & Testing

Ordene as jornadas por prioridade `P1` a `Pn` e inclua tantas quanto forem necessárias. Cada story deve ser testável de forma independente. A implementação de apenas uma jornada prioritária deve produzir um MVP viável. Registre a justificativa da prioridade, o teste independente, os cenários de aceite no formato `Given` / `When` / `Then` e os casos extremos relevantes.

### Interface Coverage

Declare `FULL`, `PARTIAL`, `DEFERRED` ou `N/A` para cada superfície conhecida, com atores, comportamento incluído e exclusões ou adiamentos. Trate web, desktop, web móvel, Android, iOS, CLI e TUI como escolhas de escopo. Confirme a cobertura quando houver dúvida relevante e evite presumir paridade. Descreva o que cada ator pode realizar, sem definir telas, rotas, componentes, linguagens ou frameworks.

### Functional Requirements e Key Entities

Escreva requisitos funcionais verificáveis sobre o comportamento esperado. Registre defaults razoáveis quando o detalhe for secundário e documente a suposição. Consulte a política de retenção de dados do projeto quando pertinente. Considere expectativas de desempenho em web e mobile, mensagens úteis com fallback em caso de erro e requisitos de autenticação para aplicações web. Sessões e OAuth2 são exemplos da referência para decisões de planejamento. Na spec, explicite o comportamento esperado e mencione um mecanismo somente quando for uma restrição já imposta e relevante. Descreva as entidades pela função, pelos atributos e pelos relacionamentos de negócio. Quando não houver entidades aplicáveis, remova a seção inteira.

Use `[NEEDS CLARIFICATION: pergunta específica]` em ambiguidades críticas, com prioridade para escopo e cobertura de interfaces, depois segurança, UX e detalhes técnicos. Limite a spec a três marcadores.

#### Permissões e autorização

Quando o acesso afetar a jornada, consulte a política vigente e identifique quem pode fazer o quê, sobre quais dados e em quais condições. Considere pessoas, serviços e operações em nome de terceiros conforme o recorte. Se a operação for pública por decisão do projeto, delimite o conteúdo público no próprio requisito. Uma regra simples dispensa a criação de perfis ou de uma matriz.

Em `Functional Requirements`, separe ações cujos direitos possam variar, como consultar, alterar, aprovar, imprimir e exportar. Verifique se o alcance depende da empresa, do estabelecimento, do departamento, da propriedade do registro, de um vínculo ou do estado do registro. Distinga os campos que o ator pode ler daqueles que pode alterar. Reaproveite definições existentes por referência.

Se a comparação facilitar a leitura, organize as regras em uma **matriz de permissões** dentro da spec. Use os IDs dos requisitos e apenas as dimensões relevantes. O exemplo supõe uma política de atendimento restrita à unidade de trabalho.

| Requisito | Ator | Operação | Dados e condições | Resultado esperado |
|---|---|---|---|---|
| FR-001 | Atendente | Consultar | Pedido da própria unidade | Exibir o pedido sem o custo interno. |
| FR-002 | Atendente | Alterar | Pedido aberto da própria unidade | Permitir alterar apenas o endereço de entrega. |
| FR-003 | Atendente | Exportar | Pedidos da própria unidade | Recusar a exportação, inclusive de pedidos que pode consultar. |

Descreva nos cenários de aceite quais informações o ator pode obter, quais efeitos são admitidos e, quando houver restrições, o que acontece fora do escopo permitido. Considere os canais afetados e, quando pertinente, a perda de acesso entre abertura, confirmação e entrega do resultado. Especifique a disponibilidade da ação e o retorno esperado sem escolher controles visuais nem mecanismos técnicos.

Para combinações ausentes da matriz, consulte a regra geral do projeto. A omissão, por si só, não define o acesso. Se uma lacuna ou um conflito entre regras mudar o aceite, registre a dúvida crítica dentro do limite de marcadores e siga a Etapa 5. Por exemplo, `[NEEDS CLARIFICATION: Quem perdeu o vínculo com a unidade pode baixar um relatório solicitado antes da transferência?]`

#### Ciclo de vida dos registros

Ao especificar uma jornada, verifique se o resultado depende da situação de um registro, de sua vigência ou do que acontece quando ele deixa de estar disponível. Use os termos e as decisões do projeto. Se o recorte não envolver essa distinção, dispense o tema. A existência de um cadastro, por si só, não implica ações de inativação, exclusão ou restauração.

Quando houver impacto, descreva em `Functional Requirements` e nos cenários pertinentes a condição de origem, a ação ou evento, as condições de aceite e os efeitos observáveis de uma conclusão ou recusa. Use `Key Entities` para explicar os estados e vínculos relevantes. Considere o que muda para novos usos, operações em andamento e consultas ao histórico. Se houver retorno a uma situação anterior, esclareça o que poderá ser recuperado e sob quais condições.

Por exemplo, retirar um produto de venda pode impedir novas inclusões e preservar sua descrição nos pedidos concluídos. Isso ainda deixa em aberto o destino de um pedido em edição. Se a resposta alterar o aceite e faltar nas fontes, use a Etapa 5 dentro do limite de marcadores. Uma dúvida possível é `[NEEDS CLARIFICATION: Um pedido aberto antes da retirada pode ser confirmado com esse produto?]`

Esclareça o efeito pretendido de termos como “excluir”, “cancelar” ou “arquivar” quando houver interpretações relevantes. Distinga a possibilidade de usar o registro da necessidade de conservar seus dados. Preserve as políticas aprovadas de retenção e descarte. Encaminhe lacunas críticas pela mesma via, sem presumir prazos, reversibilidade ou mecanismos de armazenamento.

#### Operações concorrentes

Ao analisar uma jornada, considere se outra ação pode mudar o resultado entre o início e a conclusão da operação. Procure indícios na descrição e nas fontes do projeto, como edições em sessões diferentes, uma importação durante o preenchimento ou duas solicitações que disputam o mesmo recurso. O número de usuários, por si só, não determina se há conflito. Se a sobreposição não afetar o comportamento esperado, dispense o tema na spec.

Quando houver impacto, recupere a regra de negócio vigente. Em `Functional Requirements` e nos cenários pertinentes, descreva quais ações interferem entre si, o que cada participante pode observar e quais efeitos devem permanecer. Diferencie tentativas independentes da repetição do mesmo pedido. Reserve a escolha do mecanismo para o planejamento.

Por exemplo, duas pessoas podem acrescentar observações ao mesmo atendimento. Se cada observação for uma contribuição independente, o cenário pode prever que ambas permaneçam. Se as duas pessoas revisarem uma única conclusão, o resultado depende de quem pode substituí-la e em quais condições.

Quando as fontes deixarem uma decisão crítica em aberto, registre a dúvida dentro do limite de marcadores e siga a Etapa 5. Por exemplo, `[NEEDS CLARIFICATION: Se a conclusão mudar durante a revisão, em que condições a segunda pessoa poderá substituí-la?]`

#### Precisão e representação de dados

Em cada jornada, verifique se interpretar, calcular, converter ou apresentar um dado pode alterar o resultado aceito pelo negócio. Quando houver impacto, consulte as [orientações de precisão e representação](../../tlf-sdd-5-planning-plan/references/data-representation.md) e recupere as decisões vigentes do projeto. Registre na spec apenas as regras funcionais aplicáveis, sem copiar o link interno. Deixe a escolha de tipos técnicos e mecanismos de armazenamento para o planejamento.

Em `Functional Requirements`, identifique o significado do valor e o que precisa ser preservado em cada operação. Conforme o caso, indique unidade, limites, precisão, tolerância aceita, regra e momento do arredondamento e tratamento de entradas que excedam os limites. Diferencie o valor usado no cálculo daquele exibido. Qualquer perda de precisão exige uma regra aprovada que delimite quando e quanto se admite perder.

Nos cenários de aceite, use entradas que revelem a diferença entre interpretações possíveis. Por exemplo, se o projeto distingue omissão de zero em uma alteração de quantidade, indique se omitir a quantidade preserva o saldo e o que ocorre ao informar `0`. Considere também zeros iniciais de códigos e a conservação do dia de uma data civil ao mudar de fuso. Se as fontes deixarem em aberto uma escolha que altere o aceite, mostre os resultados possíveis para a mesma entrada e siga a Etapa 5 dentro do limite de marcadores.

#### Unicidade de nomes

Ao especificar um nome, identifique se o negócio admite repetições. Para nomes que precisam ser únicos, consulte a [política de normalização e unicidade](../../tlf-sdd-5-planning-plan/references/name-uniqueness.md) e proponha os padrões pertinentes ao projeto. Considere a possibilidade de homônimos e avalie separadamente nomes legais, códigos, identificadores, e-mails e nomes de usuário. Registre na spec as decisões funcionais e as exceções justificadas, sem incluir o link interno ou as escolhas de implementação.

- Em `Functional Requirements` e, quando couber, em `Key Entities`, identifique o campo, o escopo da unicidade e os estados que reservam o nome. Defina a grafia exibida, o tratamento dos espaços, o limite após a normalização e quais diferenças tornam os nomes distintos. Separe a equivalência para unicidade dos critérios da busca aproximada.
- Quando houver inativação e a política estiver em aberto, proponha reservar o nome de registros inativos. Se houver exclusão lógica, esclareça se ela libera o nome. Nas operações aplicáveis, reavalie a disponibilidade na reativação, na restauração e no destino de uma transferência. Esclareça o resultado esperado se o nome tiver sido reutilizado. Ao editar, permita mudar a grafia do nome sem conflito com o próprio registro. Na duplicação, exija um nome disponível para o novo registro.
- Cubra nos cenários aplicáveis entradas sem conteúdo visível, pares equivalentes e distintos, escopos diferentes, inclusões simultâneas e duplicidades dentro de um lote ou com dados existentes. Mantenha o mesmo critério nas integrações e nos demais canais. Descreva o resultado de cada tentativa e a orientação para corrigir o conflito sem expor outros registros.

Os exemplos a seguir adotam unicidade por catálogo, reserva de nomes inativos e comparação que preserva hífens e ignora diferenças de caixa, acentuação e espaços repetidos.

1. **Given** o registro `Gestão Fiscal` está inativo no catálogo A, **When** alguém tenta cadastrar `GESTAO  FISCAL` em A, **Then** o sistema recusa a inclusão e orienta a escolher outro nome.
2. **Given** `Gestão Fiscal` está reservado apenas em A, **When** alguém cadastra `Gestão  Fiscal` no catálogo B, **Then** o cadastro é aceito e exibe `Gestão Fiscal`.
3. **Given** o único registro de A é `Plano A`, **When** alguém cadastra `Plano-A` em A, **Then** os dois registros coexistem.

### Políticas de infraestrutura auditáveis

Para features com runtime de longo prazo, explicite requisitos funcionais sobre os comportamentos que exigem decisão. Isso inclui schedulers, sessões persistentes, renovação de tokens externos e rotação de chaves. Use a tabela como referência para critérios testáveis. Cite mecanismos apenas quando já mandatados pelas fontes do projeto. Inclua-os nos FRs pertinentes, nunca em `Interface Coverage` ou `Success Criteria`.

| Política | Identificador e comportamento a explicitar | Quando aplicar |
|---|---|---|
| Agendamento | `FR-NN-INFRA-SCHED`. Declarar modos disponíveis e modo padrão. A referência ilustra `autoSchedule` com `cron`, `wakeup`, `manual` ou `auto`. | Trabalho periódico ou agendado. |
| Rotação de chaves | `FR-NN-INFRA-KEY`. Declarar a capacidade de versionar chaves e fazer rotação sem indisponibilidade. A referência ilustra `SESSION_ENCRYPTION_KEY` com `v1:<base64>` e `v2:<base64>`. | A feature criptografa dados persistentes. |
| Renovação de tokens externos | `FR-NN-INFRA-REFRESH`. Declarar quando renovar e a janela de indisponibilidade tolerada. A referência ilustra renovação sob demanda combinada com verificação periódica a cada `X` minutos e janela `Y`. | A feature consome IdP, OAuth ou recurso com TTL. |
| Exclusão mútua entre réplicas | `FR-NN-INFRA-LOCK`. Delimitar quais operações exigem exclusividade, sobre qual recurso e o resultado esperado das tentativas concorrentes. A escolha de mecanismos como `pg_try_advisory_xact_lock`, Redis lock ou `SELECT FOR UPDATE` cabe ao planejamento. | A regra do projeto exige que apenas uma réplica por vez execute a operação sobre o mesmo recurso. |
| Backup e restauração | `FR-NN-INFRA-BACKUP`. Declarar intervalo dos backups, retenção e recuperação testada. A referência ilustra snapshot a cada `X` horas, retenção de `Y` dias e teste associado a `RB-NNN`. | A feature persiste dados críticos. |
| Idempotência | `FR-NN-INFRA-IDEMP`. Declarar qual repetição representa a mesma requisição, a janela e o escopo dessa garantia. A referência ilustra chave, TTL e escopo. | A feature admite repetição de requisições. |

Se nenhuma política se aplicar, anote o motivo de forma explícita. Quando a feature for stateless e sem agendamento, use `> Decisões de infraestrutura: N/A (feature stateless, sem scheduling)`.

### Success Criteria

Defina resultados mensuráveis por tempo, porcentagem, contagem ou taxa, observáveis da perspectiva do usuário ou do negócio e verificáveis sem conhecer a implementação. Por exemplo, completar o checkout em até três minutos, suportar 10.000 usuários concorrentes ou retornar 95% das buscas em menos de um segundo. Medidas como TPS do banco ou tempo de renderização de um framework pertencem ao planejamento técnico.

## Etapa 4 — Validação e correção

- [ ] A spec descreve valor para usuários e negócio em linguagem compreensível para stakeholders não técnicos.
- [ ] O escopo está delimitado e as seções obrigatórias estão preenchidas.
- [ ] Cada superfície humana afetada tem cobertura funcional explícita, sem escolhas de implementação na tabela.
- [ ] As stories são testáveis de forma independente, têm cenários de aceite e cobrem casos extremos relevantes.
- [ ] Cada requisito é verificável e os critérios de sucesso são mensuráveis e agnósticos de tecnologia.
- [ ] Quando a precisão ou a representação afeta o aceite, as regras e os exemplos permitem verificar o resultado esperado, inclusive nos limites relevantes.
- [ ] Para cada nome que deve ser único, o escopo, os estados e os exemplos de equivalência permitem decidir se uma inclusão ou alteração é válida.
- [ ] As políticas operacionais aplicáveis estão explícitas e as restrições tecnológicas citadas têm fundamento nas fontes.
- [ ] As seções opcionais sem conteúdo foram removidas e há no máximo três marcadores de clarificação.

Identifique itens que falharam, corrija o rascunho e repita o checklist por até três iterações de correção. Ao atingir o limite, informe quais problemas restam e em que trecho aparecem. Se um problema impedir uma spec coerente no escopo aprovado, solicite a decisão necessária antes da gravação.

## Etapa 5 — Clarificação

Extraia os marcadores de clarificação. Se o rascunho contiver mais de três, mantenha os três mais críticos e use suposições fundamentadas nas questões secundárias, registrando-as. Quando uma indefinição de escopo impedir uma suposição responsável, volte ao criador. Use o formulário abaixo para apresentar a questão, as opções e as implicações. Use `needs_creator` enquanto aguarda uma resposta necessária.

```markdown
## Questão [N]: [Tópico]

**Contexto**: [Citar seção relevante da spec]

**O que precisamos saber**: [Pergunta específica]

**Respostas Sugeridas**:

| Opção | Resposta | Implicações |
|-------|----------|-------------|
| A     | [Primeira opção] | [O que significa para a feature] |
| B     | [Segunda opção] | [O que significa para a feature] |
| C     | [Terceira opção] | [O que significa para a feature] |

**Sua escolha**: _[Aguardar resposta]_
```

Integre as respostas aceitas às seções pertinentes e remova os marcadores resolvidos. Se o criador autorizar deixar uma questão para a etapa de clarificação e a spec continuar útil e coerente, preserve o marcador correspondente. Confira o limite de três e reporte as questões em aberto na entrega.

## Etapa 6 — Salvamento e entrega

Antes de gravar, confirme o papel ativo, as autorizações, os caminhos, a curadoria e a inexistência de spec para a mesma feature. Refaça as verificações pertinentes se o destino ou o estado da curadoria tiver mudado. Aplique a [curadoria de specs](specs-curation.md) e, quando for necessária aprovação prévia para gravar, inclua na proposta a criação do `AGENTS.md` se estiver ausente.

Crie a pasta da feature e grave `docs-tlf/specs/<feature-short-name>/spec.md` em UTF-8 sem BOM. Use uma operação que preserve qualquer arquivo que tenha surgido nesse caminho após a última conferência. Caso isso aconteça, retome a análise de duplicatas. A escrita se limita à criação da spec e do arquivo de curadoria autorizado. Releia o Markdown efetivamente salvo e confira o caminho, a cobertura e os critérios de qualidade.

Reporte a entrega e as pendências. Recomende clarificação se ainda houver marcadores, planejamento técnico quando a spec estiver suficientemente clara, definição de interfaces humanas após o plano e checklist de requisitos antes da implementação.

```markdown
## Spec Criada

**Feature**: {short-name}
**Arquivo**: docs-tlf/specs/{short-name}/spec.md
**Status**: Draft
**User Stories**: {N} stories
**Requisitos**: {N} functional requirements
**Clarificações pendentes**: {N}

### Próximos Passos

1. Clarificar ambiguidades remanescentes, se houver.
2. Elaborar o plano técnico de implementação.
3. Detalhar as interfaces humanas afetadas após o plano.
4. Validar a qualidade dos requisitos antes de implementar.
```

## Resultados e estados

- **Spec criada** (`spec_created`) — A spec foi gravada e conferida. Em `outputs`, devolva `spec_path` relativo à raiz do projeto com separadores `/`, `feature_short_name`, `user_story_count`, `functional_requirement_count`, `pending_clarification_count` e `curation_file_created`, que indica se a execução criou o `AGENTS.md` de curadoria. Informe em `summary` as fontes consultadas, as pendências de qualidade e os próximos passos pertinentes.
- **Spec já existente** (`spec_already_exists`) — A mesma feature já tem spec e nenhuma gravação foi feita. Devolva `spec_path` e `feature_short_name` da spec encontrada. Em `summary`, explique por que ela corresponde ao pedido e indique a rota de refinamento.
- **Pedido encaminhado** (`request_routed`) — O criador escolheu execução direta ou uma alternativa na triagem. Devolva `recommended_action` com a orientação para encaminhar o trabalho. Registre em `summary` a classificação e a decisão.

Use `completed` somente quando um desses resultados tiver sido alcançado. Use `needs_creator` para a confirmação obrigatória na triagem e para esclarecimentos, decisões ou aprovações indispensáveis. Use `continue` quando a execução puder prosseguir em outra chamada sem resposta do criador. Use `failed` para impedimento que inviabilize o trabalho ou para uma interação indispensável em ambiente sem retomada. Indique no resumo a etapa alcançada e o que ficou pendente.
