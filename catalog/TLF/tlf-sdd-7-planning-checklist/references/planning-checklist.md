# Planning Checklist

Gere um checklist para avaliar os requisitos escritos antes da criação de tarefas ou da implementação. Use itens que verifiquem completude, clareza, consistência, mensurabilidade, cobertura e rastreabilidade. Um item pergunta se o comportamento esperado está especificado e pode ser avaliado com critérios objetivos. Exercitar telas, chamadas de API, código ou testes pertence à validação da implementação.

## Entradas e recursos

- `project_root` é obrigatório e deve apontar para a raiz acessível do projeto consumidor. Resolva um caminho relativo a partir do diretório de trabalho.
- `feature_short_name` e `spec_path` são opcionais. O identificador tem de duas a quatro palavras em kebab-case ASCII com letras minúsculas e dígitos. O caminho absoluto ou relativo a `project_root` deve apontar para `docs-tlf/specs/<feature-short-name>/spec.md`. Se ambos estiverem presentes, devem identificar a mesma feature. Se divergirem, consulte o criador.
- `domain` é opcional. Use o domínio indicado ou derive-o do pedido e, na ausência de indicação, use `requirements`. Um domínio personalizado usa um nome descritivo em kebab-case compatível com o sistema de arquivos e distinto do nome das instruções `AGENTS.md`.
- `request` é opcional. Pode indicar escopo, riscos, profundidade, audiência, exclusões ou a intenção de produzir um checklist genérico. Quando omitido ou em branco, use o contexto e o domínio selecionado.
- `message_to_creator` e `creator_response` são campos opcionais de retomada. Omita ambos na primeira chamada. Na mesma sessão, retome com a resposta. Sem a sessão original, reapresente as entradas, a solicitação e a resposta correspondentes e o contexto necessário para recuperar a feature, o domínio, as fontes e a cota de perguntas já usadas.
- A execução exige leitura das instruções, das fontes disponíveis e do template. A escrita exige autorização da [curadoria de checklists](checklists-curation.md). Verifique os recursos na etapa que os utiliza.

## Entregáveis

Para uma feature identificada, use `docs-tlf/checklists/<feature-short-name>/<domain>.md`. Para uma revisão genérica sem feature identificada, use `docs-tlf/checklists/general/<domain>.md`. O artefato registra critérios do domínio, rastreabilidade, dono de cada item, resultado da análise automática e encaminhamento das pendências. Uma avaliação genérica identifica os insumos que faltam e o alcance das conclusões. Mantenha um arquivo por domínio.

## Etapa 1 — Contexto e domínio

Identifique a feature pelo caminho, identificador ou contexto pertinente. Se houver mais de uma feature plausível e a escolha for necessária, peça a seleção ao criador. Quando uma spec relevante estiver disponível, consulte os trechos pertinentes. Na ausência de spec, a revisão pode ser genérica com as evidências disponíveis e as limitações registradas. Se um caminho explicitamente solicitado estiver indisponível e for indispensável à avaliação pedida, solicite o caminho correto ou uma decisão sobre o escopo.

Consulte, quando pertinentes e disponíveis:

- `docs-tlf/specs/<feature-short-name>/spec.md` para requisitos, escopo e critérios de sucesso.
- `docs-tlf/planning/<feature-short-name>/plan.md`, contratos, modelo de dados e `docs-tlf/planning/interaction-surfaces.md` para decisões técnicas e superfícies.
- `docs-tlf/interface-design/<feature-short-name>/interface-spec.md` para interações, inclusive quando o plano indicar Interface Design como `REQUIRED`.
- Para comunicação afetada, consulte a seção própria do plano e os [padrões de interação](../../tlf-sdd-interaction-standards/references/foundation.md) em `docs-tlf/interaction-standards/`. Nos domínios pertinentes, confira a referência às regras efetivas, incluindo as de relatórios, e-mails e notificações. Encaminhe lacunas de fundação ao SDD Interaction Standards. Registre ausência no legado como lacuna documental.
- Para ícones no recorte, confira `iconography.md`, as chaves referenciadas, os contextos e as variantes de uso e trate divergências como lacunas de interação.
- Para [componentes compartilhados](interface.md#componentes-compartilhados), consulte `docs-tlf/interaction-standards/gui.md`, as fichas de `components/` ali vinculadas, as interações consumidoras e, quando houver mudança compartilhada, a seção `Impacto em componentes compartilhados` do plano. Selecione os critérios pertinentes ao domínio e à etapa.
- `docs-tlf/constitution/constitution.md` para princípios e critérios de qualidade.
- Para mudanças que afetem a persistência, selecione as perguntas de [persistência e integridade](requirements.md#persistência-e-integridade) pertinentes ao domínio escolhido. Confronte a spec com a política aprovada, o plano, o modelo de dados, as decisões arquiteturais (ADRs) e os cenários de validação aplicáveis. Consulte `research.md` e `quickstart.md` da feature quando pertinentes. Confira a cobertura pelas tarefas quando já existirem. Avalie o que a etapa exige, sem impor uma tecnologia ou tratar uma recomendação como obrigatória.
- Se a feature exigir ou discutir [unicidade de nomes](requirements.md#unicidade-de-nomes), selecione os critérios pertinentes ao campo e à operação. Use exemplos da spec para detalhar os itens de integridade, evitando perguntas duplicadas. Encaminhe dúvidas sobre homônimos e equivalência ao SDD Specification Clarify.
- Tarefas da feature indicadas pelo criador, vinculadas nos insumos ou identificáveis nas convenções do projeto.
- O checklist já existente para a feature e o domínio, além de checklists anteriores pertinentes.

Leia `AGENTS.md` e as demais instruções aplicáveis. Use apenas o que for pertinente e registre as fontes consultadas. Se um artefato recomendado não existir, registre a limitação e, quando a ausência encobrir um requisito ou uma decisão necessária, inclua a pendência e seu destino.

Use as referências de domínio para escolher critérios aplicáveis. `requirements` cobre a qualidade geral de requisitos. `interface` cobre contrato de interação, inventário, cobertura de superfícies, estados, responsividade, acessibilidade, contratos e rastreabilidade. `ux` cobre hierarquia visual, interação, acessibilidade e responsividade. `api` cobre contratos, erros e versionamento. `security` cobre autenticação, autorização e proteção de dados. `performance` cobre latência, throughput e escala. Em domínios personalizados, adapte os critérios ao pedido e às referências pertinentes. Fundamente o checklist no contexto da feature ao selecionar itens das referências.

## Etapa 2 — Clarificação de escopo

Faça até três perguntas contextuais na execução se for preciso definir escopo, risco, profundidade, audiência ou exclusões. Priorize dúvidas com impacto sobre os itens ou o encaminhamento. Pule o que já estiver claro. Use opções A–E quando forem úteis, ou uma pergunta de resposta livre. Use `needs_creator` para obter decisões indispensáveis e registre as perguntas já feitas ao retomar.

Quando não houver interação, use profundidade `Standard` e os dois grupos de maior relevância. Considere a audiência de revisão de PR quando o checklist de requisitos apoiar uma mudança de código e o autor quando apoiar documentação. Se faltar uma entrada indispensável que esses defaults não possam suprir, informe o impedimento.

## Etapa 3 — Gerar e avaliar itens

Organize o checklist pelas dimensões pertinentes:

- Completude, clareza e consistência dos requisitos.
- Mensurabilidade dos critérios de aceite e sucesso.
- Cobertura de cenários, fluxos de erro e casos extremos.
- Requisitos não funcionais, como desempenho, segurança e acessibilidade.
- Dependências, premissas, ambiguidades e conflitos.

Use o [template do checklist](../templates/checklist.md). Identifique cada item com um `CHK` seguido de numeração sequencial de pelo menos três dígitos. Escreva uma pergunta verificável sobre o texto do requisito e termine a linha com `{auto}` ou `{humano}`.

```markdown
- [ ] CHK001 - O requisito descreve a resposta quando a operação expira? [Completude, Spec §FR-002] {auto}
- [ ] CHK002 - O limite de perda de dados definido no plano atende ao risco aceito para esta feature? [Risco, Plan §Recuperação] {humano}
```

Classifique como `{auto}` quando os artefatos permitirem avaliar o item com evidência citável. Classifique como `{humano}` quando depender de preferência, risco, prioridade ou julgamento de negócio. Na dúvida, use `{humano}`. A formulação deve permitir decidir se o requisito satisfaz a verificação. Por exemplo, demande se a spec especifica estados de erro e condições de retry, se termos como “rápido” foram quantificados ou se dois documentos impõem regras consistentes.

Para cada item `{auto}`, leia o trecho pertinente da spec, do plano, do contrato de interação ou de outro insumo:

- Se satisfeito, use `[x]` e cite o requisito, a seção ou outra evidência exata.
- Se a fonte permitir demonstrar ausência, ambiguidade ou incompatibilidade, mantenha `[ ]`, registre respectivamente `[Gap]`, `[Ambiguity]` ou `[Conflict]` e cite o que falta ou diverge.
- Se não houver evidência suficiente para decidir, reclassifique como `{humano}` e mantenha `[ ]`. Preserve em aberto os itens que dependam de decisão humana.

Use referências como `[Spec §FR-002]`, `[Plan §Technical Context]`, `[Interface §INT-WEB-001]` ou uma referência identificável a checklist anterior. Use os marcadores `[Gap]`, `[Ambiguity]`, `[Conflict]` e `[Assumption]` para indicar a origem de uma pendência ou de uma premissa quando pertinente. Um marcador também conta como referência de rastreabilidade, e somente uma citação documental pode provar que um item automático está satisfeito. Em checklist genérico, explicite premissas e fontes ausentes e fundamente o que puder ser avaliado. Use os IDs e os trechos reais disponíveis para citar documentos.

Garanta rastreabilidade em pelo menos 80% dos itens. Conte um item rastreável uma única vez, mesmo que tenha várias referências. Priorize por risco ou impacto e use 40 itens por domínio como limite orientativo. Consolide verificações equivalentes e agregue casos extremos de baixo impacto quando houver mais de cinco. Ao ampliar um arquivo existente, compare também com seus itens anteriores para evitar duplicatas. Preserve os itens anteriores ainda que o arquivo já supere o limite orientativo.

### Revisão de critérios existentes

Quando a spec mudar, aplique as [regras de revisão](../../tlf-sdd-3-specification-specify/references/revision-consumption.md). Leia as notas de revisão já existentes e confira se as perguntas, os resultados e as evidências dos `CHK` afetados continuam válidos.

- Reutilize verificações ainda válidas. Se mudar a pergunta, a resposta ou a evidência que a sustenta, acrescente os itens necessários com IDs novos e avalie cada um pelas fontes vigentes. Preserve as marcações anteriores e não as transfira automaticamente.
- Quando houver itens superados, acrescente ao fim do arquivo uma nota de revisão em texto, sem checkbox, identificando a fonte, os `CHK` anteriores e seus sucessores ou o motivo da retirada. Se só parte de um critério perder validade, cubra a parte remanescente antes de considerar o item anterior superado. Uma retirada integral dispensa sucessor.
- Por exemplo, “A revisão 2 de FR-004 substitui CHK007 por CHK014 e CHK015 para avaliar os prazos de cada canal separadamente.” Em nova execução, confira os sucessores e evite duplicar a nota ou os itens. Encaminhe somente pendências vigentes.

## Etapa 4 — Encaminhar pendências

Preserve os marcadores literais e o dono no próprio item, para que os responsáveis possam consumir a pendência pela referência `CHK`. Registre no texto do item novo ou no relatório a ação concreta e o destino de cada pendência aberta.

| Pendência | Destino |
|----------|---------|
| `[Ambiguity]` ou `[Conflict]` funcional | SDD Specification Clarify, com indicação do requisito a esclarecer na spec. |
| Decisão técnica, arquitetura ou contrato ausente ou divergente | SDD Planning Plan, com a decisão necessária. |
| Impacto sobre consumidores ou compatibilidade sem decisão | SDD Planning Plan, com a capacidade afetada e os usos a avaliar. |
| Lacuna no padrão compartilhado ou no manual de uso do componente | SDD Interaction Standards, com a ficha, o exemplo ou a decisão a rever. |
| `[Gap]` de tela, comando, estado, acessibilidade ou rastreabilidade da interação | SDD Planning Interface Design, com a alteração esperada no contrato de interação. |
| `[Gap]` de requisito a ser especificado no backlog | Create Tasks, com ação explícita de definir ou especificar o requisito, referenciando o `CHK`. |
| `{humano}` em aberto | Responsável pela decisão de produto, risco ou outra área pertinente. |

Para uma pendência que exija decisão humana e revisão de documento, identifique o decisor e o artefato a atualizar após a decisão. A entrega pode ter itens abertos. A qualidade da revisão depende de cada um ter destino e ação verificáveis.

## Etapa 5 — Salvar e conferir

Use `<domain>.md` na pasta correspondente. Para arquivo novo, use o cabeçalho do template com o objetivo, a data local confirmada e a referência à feature. Em revisão genérica, descreva a ausência de spec como parte do alcance. Aplique a [curadoria de checklists](checklists-curation.md) antes da primeira gravação autorizada.

Em arquivo existente, prepare um acréscimo ao final. Use IDs a partir do maior `CHK` de item já existente. Preserve os bytes do conteúdo anterior, incluindo os itens marcados, seus textos, IDs, datas, encoding e quebras de linha. Se houver conteúdo novo, confirme a versão atual antes de acrescentar. Recalcule numeração e duplicatas se o arquivo mudar. Se não houver novidade pertinente, preserve o arquivo e informe `unchanged`.

Confira os itens novos antes de gravar e depois confira o arquivo efetivamente entregue. Verifique a sequência dos IDs adicionados, o dono no fim de cada item novo, a ausência de duplicação, as evidências dos itens automáticos resolvidos e o destino das pendências. Verifique pelo menos 80% de rastreabilidade nos itens novos e no conjunto final. Se o histórico preservado impedir atingir o mínimo no conjunto, informe a situação e peça orientação antes da gravação afetada. Em revisões, registre no relatório os itens antigos que exijam correção ou decisão.

## Etapa 6 — Relatar o resultado

Em revisões, discrimine os itens superados no relatório. Mantenha `total_items` e `traceability_percent` sobre todos os itens do arquivo. Para `auto_resolved_count`, `pending_human_count` e `open_findings_count`, considere apenas os itens vigentes. Se o único acréscimo for uma nota, avalie a rastreabilidade apenas no conjunto do arquivo e use `appended` com `items_added` igual a zero.

Entregue um relatório com arquivo, domínio, escopo, áreas de foco, fontes, ação realizada nesta execução, itens novos, resolução automática, pendências humanas e achados abertos. Descreva uma nova chamada ou revisão como próximo passo quando for pertinente. Identifique cada pendência pelo `CHK`, com ação e próximo responsável. Indique, quando pertinente, revisão em outro domínio, criação de tarefas com as pendências restantes e análise de consistência entre spec, plano, interface e tarefas.

- **Checklist pronto** (`checklist_ready`) — Use `completed` quando o checklist final estiver conferido e as pendências tiverem encaminhamento. Devolva `checklist_path` relativo à raiz com `/`, `domain` igual ao nome-base do arquivo e `scope_type` igual a `feature` se fundamentado na spec ou `generic` para revisão genérica. Use `write_action` igual a `created`, `appended` ou `unchanged`. Entregue `items_added`, `total_items`, `auto_resolved_count`, `pending_human_count`, `open_findings_count`, `traceability_percent` e `curation_file_created`. Conte achados abertos por item com `[Gap]`, `[Ambiguity]` ou `[Conflict]`. Um item humano com um desses marcadores pode aparecer nas duas contagens. Arredonde a porcentagem de rastreabilidade para baixo. Devolva o relatório integral em `checklist_report` e uma síntese em `summary`.
- Use `needs_creator` quando faltar escolha, fonte, autorização ou informação indispensável. Informe a ação necessária e a etapa alcançada.
- Use `continue` quando uma etapa puder prosseguir em outra chamada sem resposta do criador. Indique o ponto de retomada.
- Use `failed` quando um impedimento inviabilizar a execução ou uma interação necessária não puder ser retomada. Informe a causa, a etapa e o que foi efetivamente gravado, se houver.
