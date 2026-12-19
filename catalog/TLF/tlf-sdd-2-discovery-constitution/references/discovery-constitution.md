# Discovery Constitution

## Visão geral

Crie ou atualize a constituição do projeto, o documento de princípios de governança que orienta decisões de arquitetura, qualidade e processo.

Use este trabalho para definir princípios de governança, regras não negociáveis, critérios de qualidade, limites arquiteturais, processo de alteração da governança ou atualização formal de uma constituição existente. Para decisões técnicas pontuais ou escolhas localizadas de implementação, recomende um ADR.

O briefing é recomendado. A constituição deriva princípios da visão, das prioridades e das restrições do projeto. Sem briefing, use outros insumos suficientes para fundamentar os princípios.

## Entradas e recursos

- `project_root` é obrigatório e deve apontar para a raiz acessível do projeto consumidor. Resolva um caminho relativo a partir do diretório de trabalho.
- `request` é opcional. Pode indicar o contexto, os princípios desejados, a quantidade de princípios ou a emenda solicitada. Trate um valor em branco como omitido.
- `briefing_path` é opcional. Se fornecido, use o documento indicado como fonte de contexto. Resolva um caminho relativo a partir de `project_root`. Se o recurso indicado estiver inacessível, peça outra fonte ou confirmação de que é possível prosseguir sem ele.
- `message_to_creator` e `creator_response` são campos opcionais de retomada. Omita ambos na chamada inicial. Na mesma sessão, retome com a resposta do criador. Sem a sessão original, forneça novamente as entradas, a solicitação e a resposta correspondentes, além do contexto necessário para verificar a decisão e a versão da proposta. Se faltar contexto que afete o trabalho, solicite o necessário antes de prosseguir.
- A execução exige leitura do template e das fontes pertinentes e capacidade de gravar no diretório curado. Verifique a disponibilidade dos recursos antes da etapa que depende deles.

## Contrato de saída

Crie ou atualize `docs-tlf/constitution/constitution.md` com princípios declarativos, testáveis e versionados. Inclua o relatório de impacto no próprio Markdown. Em toda atualização, confira o SemVer, as datas em formato ISO e a lista de artefatos que precisam de sincronização. Entregue o relatório da execução na resposta.

## Fluxo de trabalho

1. **Contexto** — Leia o briefing, a constituição vigente, as specs e os artefatos relevantes.
2. **Coleta** — Identifique princípios fornecidos, inferidos e pendentes.
3. **Geração** — Preencha o template com conteúdo concreto.
4. **Propagação** — Verifique o impacto sobre instruções, specs, planos, interfaces e tarefas.
5. **Salvamento** — Salve a constituição e relate a versão, as mudanças e as pendências.

### Etapa 1 — Contexto

#### 1.1 Detectar o projeto

Leia, se existirem, o `README.md`, o `AGENTS.md` do projeto, os manifestos de stack `pom.xml`, `package.json`, `go.mod`, `pyproject.toml` e `Cargo.toml`, além dos artefatos documentais pertinentes. Consulte as instruções de diretório aplicáveis e a [referência de curadoria](constitution-curation.md).

Se `briefing_path` estiver ausente, procure briefings em `docs-tlf/discovery/`, em modo de leitura. Considere os arquivos `YYYYMMDD-briefing.md` e `YYYYMMDD-briefing-NN.md`. Use a versão mais recente pertinente ao pedido quando ela for identificável. Se houver mais de um briefing plausível e a escolha afetar a constituição, peça ao criador que indique qual usar. Na ausência de briefing, prossiga com as outras fontes e esclareça somente as lacunas relevantes.

Identifique specs e outros artefatos relevantes nos materiais indicados pelo criador, nas convenções do projeto ou em `docs-tlf/`. Registre os caminhos das fontes efetivamente consultadas. Os documentos de contexto servem de evidência e não ampliam o escopo de gravação.

#### 1.2 Verificar a constituição vigente

Procure a constituição em `docs-tlf/constitution/constitution.md`. Se encontrada, carregue o conteúdo atual, identifique placeholders `[ALL_CAPS_IDENTIFIER]` não preenchidos, confira a versão e as regras vigentes de emenda e proponha ou aplique atualizações com base no pedido e na autorização disponível. Se estiver ausente, siga para a coleta de princípios da primeira constituição.

### Etapa 2 — Coleta de princípios

#### 2.1 Fontes de princípios

Analise o pedido atual do usuário e o contexto coletado.

1. **Descrição do projeto** — Infira princípios a partir do contexto.
2. **Lista de princípios** — Use diretamente os princípios fornecidos.
3. **Número de princípios** — Respeite a quantidade solicitada.
4. **Entrada vazia ou vaga** — Infira a partir do contexto do projeto e pergunte somente sobre lacunas relevantes.

##### Persistência e integridade

Em projetos com persistência, consulte a política vigente. Ao definir ou rever os princípios de arquitetura, proponha a separação abaixo. Registre o princípio somente se adotado pelo projeto, com o alcance e a obrigatoriedade (`SHOULD` ou `MUST`) aprovados.

> O domínio concentra as decisões de negócio em regras versionadas e testáveis. A persistência protege a integridade dos dados, inclusive sob gravações concorrentes. Por exemplo, o banco pode limitar os estados válidos de um pedido. O domínio decide quem pode aprová-lo e em quais condições.

Avalie gatilhos, procedimentos e funções pela responsabilidade que exercem. Se o projeto admitir uma exceção para uma decisão de negócio no banco, por arquitetura ou legado, defina em `Governance` quem pode autorizá-la e como registrá-la em uma decisão arquitetural (ADR). Exija escopo, justificativa, responsável, efeitos, comportamento sob concorrência e testes. Uma exceção precisa seguir as regras de emenda quando contrariar um princípio sem previsão de dispensa.

##### Normalização e unicidade de nomes

Quando o projeto usar nomes únicos em cadastros, ofereça uma política comum com base na [referência de unicidade de nomes](../../tlf-sdd-5-planning-plan/references/name-uniqueness.md). Registre na constituição o padrão adotado, seu alcance, a força do princípio e como justificar variações por campo ou idioma. Preserve as decisões específicas de cada entidade na spec.

> Para nomes declarados únicos, preserve a grafia na apresentação. Por padrão, considere equivalentes variações de caixa, acentuação e espaçamento dentro do escopo definido para cada nome. Preserve diferenças de pontuação e numeração. Registros inativos continuam reservando o nome. Todos os canais seguem a mesma regra.

Avalie separadamente nomes que admitam homônimos, nomes legais, códigos, identificadores, endereços eletrônicos e nomes de usuário. O rótulo “Nome” por si só não determina unicidade. Se a política mudar, inclua no relatório de impacto os contratos afetados e o risco de colisões entre registros existentes.

#### 2.2 Derivar valores

Para cada placeholder do template, use o valor fornecido pelo criador quando disponível. Se for inferível do contexto, derive e documente a inferência. Para um valor ainda desconhecido, registre `TODO(<CAMPO>): explicação` no lugar do placeholder e inclua a pendência no relatório.

#### 2.3 Datas e versionamento

- `RATIFICATION_DATE` é a data original de adoção. Preserve a data existente em uma emenda. Se for desconhecida, consulte o criador ou registre um TODO justificado. Use o formato ISO `YYYY-MM-DD` para datas conhecidas.
- `LAST_AMENDED_DATE` é a data da alteração aplicada. Na primeira constituição, use a data de adoção quando conhecida. Se ainda não houver data confirmada, registre a pendência correspondente.
- `CONSTITUTION_VERSION` usa SemVer. Na primeira constituição, use a versão indicada pelo criador ou pela convenção vigente. Na ausência de ambas, use `1.0.0`.
- **MAJOR** — Remoção ou redefinição incompatível de princípios.
- **MINOR** — Novo princípio ou expansão material de seção.
- **PATCH** — Clarificações, correções de texto e refinamentos sem mudança de sentido.

Justifique a versão. Quando houver mais de uma alteração, aplique o incremento que corresponda ao efeito de maior alcance. Se a classificação for ambígua, explique o raciocínio e peça a decisão do criador antes de finalizar. Incremente a versão somente quando houver uma emenda efetiva.

### Etapa 3 — Geração

Use o [template da constituição](../templates/constitution.md) e substitua os placeholders por conteúdo concreto ou por um TODO justificado. Mantenha a hierarquia de títulos e a organização do template.

- **Core Principles** — De três a cinco princípios declarativos e testáveis por padrão. Ajuste a quantidade se o criador pedir mais ou menos.
- **Seções opcionais** — Inclua as que fizerem sentido para o projeto, como Quality Standards ou Architecture Decisions.
- **Governance** — Defina as regras de emenda, versionamento e tratamento de exceções.
- **Rodapé** — Inclua Version, Ratified e Last Amended.

Use MUST ou SHOULD com justificativa quando apropriado. Substitua linguagem vaga por condições verificáveis. Remova comentários de preenchimento do template. Detecte princípios incompatíveis antes de gravar e peça ao criador que resolva a tensão. Quando pertinente, proponha distinguir entre MUST e SHOULD e documentar o trade-off.

### Etapa 4 — Propagação

#### 4.1 Checklist de consistência

Após gerar a constituição, verifique o alinhamento dos artefatos existentes pertinentes:

- [ ] `AGENTS.md` do projeto reflete os princípios que afetam as instruções do projeto.
- [ ] As specs e os planos existentes referenciam os princípios aplicáveis.
- [ ] Se adotada, a política de persistência é rastreável nos planos e modelos de dados pertinentes, incluindo as garantias de integridade e as exceções autorizadas.
- [ ] Se houver política de nomes únicos, as specs e os modelos de dados pertinentes refletem o escopo, a equivalência, os estados participantes e as exceções aprovadas.
- [ ] A arquitetura dos canais respeita os princípios sobre superfícies de interação.
- [ ] As especificações de interface refletem os critérios de aceite aplicáveis.
- [ ] As tarefas refletem os critérios de qualidade da constituição.

Identifique os artefatos pela localização efetivamente consultada e indique o estado da sincronização e a ação pendente. Registre quando um artefato pertinente estiver ausente ou seu alinhamento não puder ser verificado. A sincronização é relatada para execução pelos responsáveis por cada artefato.

#### 4.2 Sync Impact Report

Gere o relatório como comentário HTML no topo da constituição. Na criação, use `inexistente` como versão anterior. Em toda emenda, registre a versão vigente e a nova versão. Confira os artefatos afetados qualquer que seja o incremento e liste os que precisam ser atualizados, em especial após alterações MAJOR ou MINOR.

```markdown
<!--
Sync Impact Report
- Version: old -> new
- Princípios modificados: [lista]
- Seções adicionadas: [lista]
- Seções removidas: [lista]
- Artefatos que precisam atualização: [lista com status]
- TODOs pendentes: [lista]
-->
```

### Etapa 5 — Salvamento

#### 5.1 Validação final

- [ ] Nenhum placeholder `[...]` sem justificativa.
- [ ] Versão consistente com o relatório de impacto e com a mudança aplicada.
- [ ] Datas conhecidas em formato ISO `YYYY-MM-DD`.
- [ ] Princípios declarativos, testáveis e compatíveis entre si.
- [ ] Linhas sem espaços em branco no final.

Respeite as aprovações exigidas pela chamada, pelas instruções aplicáveis ou pelas regras de emenda vigentes. Quando for necessária aprovação, apresente a alteração proposta, seu impacto, a versão e os arquivos a gravar. Inclua a criação da curadoria nas condições da [referência de curadoria](constitution-curation.md).

#### 5.2 Salvar

Antes de gravar, confirme o papel ativo, a curadoria e os caminhos resolvidos. Confira se a constituição continua na versão e no conteúdo que fundamentaram a proposta. Se ela tiver mudado, releia e refaça as verificações afetadas. Se a proposta aprovada mudar materialmente, aguarde nova autorização para a alteração afetada. Em criação, use gravação que preserve qualquer constituição que apareça no intervalo.

Salve em `docs-tlf/constitution/constitution.md`. Limite a escrita a esse arquivo e à criação autorizada do `AGENTS.md` de curadoria. Preserve o encoding e o conteúdo fora do escopo nas emendas. Use UTF-8 sem BOM nos arquivos novos. Depois da gravação, releia o documento e confira a versão, o relatório de impacto e os demais critérios de aceite. Corrija os problemas no escopo autorizado e repita as verificações afetadas.

#### 5.3 Relatório

Entregue em Markdown:

- Caminho da constituição, nova versão e justificativa do incremento ou da versão inicial.
- Princípios criados ou modificados, com as inferências relevantes identificadas.
- Artefatos que precisam de atualização manual, seus caminhos e a ação indicada.
- Pendências, fontes consultadas e indicação de criação do `AGENTS.md` de curadoria.
- Sugestão de mensagem de commit, como `docs: create project constitution v1.0.0`.

## Exemplos de princípios

Os exemplos abaixo ilustram o formato. Adapte-os ao domínio do projeto e fundamente os princípios nas fontes.

**Princípios de arquitetura**

- Library-First: features começam como bibliotecas standalone.
- Modularidade: serviços comunicam via contratos, não estado compartilhado.
- Simplicidade: YAGNI, evite abstrações prematuras.

**Princípios de qualidade**

- Test-First (NON-NEGOTIABLE): TDD obrigatório, Red-Green-Refactor.
- Integration Testing: testes contra sistema real, sem mocks.
- Observability: logging estruturado obrigatório em todas as operações críticas.

**Princípios de UX e acessibilidade**

- Component-First: UI construída de componentes reutilizáveis.
- Accessibility: WCAG 2.1 AA como mínimo.
- Progressive Enhancement: funcionalidade core funciona sem JS.
- Cross-Channel Consistency: terminologia e regras de domínio são consistentes entre interfaces, sem exigir paridade funcional implícita.
- Adaptive Interaction: cada superfície declara form factors, métodos de entrada e comportamento responsivo/adaptativo suportados.
- Design System Authority: componentes e tokens vêm de uma fonte de verdade declarada e exceções precisam de justificativa.

**Princípios de segurança e compliance**

- Security: OWASP Top 10 como baseline.
- Deny by Default: permissões explícitas em vez de implícitas.
- Data Minimization: coletar e persistir só o necessário.

**Princípios de processo**

- Documentation: código auto-documentado, comentários para o “por que”.
- Reviewable Changes: PRs pequenos e focados.

## Critérios de aceite e estados

Use `completed` somente após gravar e conferir a constituição. Os princípios, o rodapé e o relatório de impacto devem satisfazer a validação final. A entrega deve identificar as fontes, a versão aplicada e as pendências de sincronização sustentadas pelas fontes.

- **Constituição criada** (`constitution_created`) — Foi gravada e conferida a primeira constituição no diretório curado.
- **Constituição atualizada** (`constitution_amended`) — Uma alteração foi gravada e conferida na constituição vigente, com nova versão e relatório de impacto consistente.

Em ambas as conclusões, devolva `constitution_path` relativo à raiz do projeto com separadores `/`, `constitution_version` como consta no documento, `constitution_report` com o relatório integral em Markdown e `curation_file_created` indicando se houve criação do `AGENTS.md` durante o trabalho. Registre em `summary` a síntese do resultado.

- Use `needs_creator` quando faltar uma informação, escolha ou aprovação indispensável, inclusive em conflito entre princípios, versão ambígua ou dúvida sobre a curadoria. Indique a decisão necessária em `message_to_creator`.
- Use `continue` quando uma etapa pendente puder prosseguir em outra chamada sem resposta do criador. Indique o ponto de retomada em `summary`.
- Use `failed` quando um impedimento inviabilizar a gravação, inclusive se a execução depender de uma resposta e o ambiente não puder retomar. Informe a razão e a etapa alcançada.
