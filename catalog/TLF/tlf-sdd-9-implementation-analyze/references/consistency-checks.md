# Consistency Checks Reference

Detalhamento dos 9 passes de detecção executados pelo trabalho `implementation-analyze` do SDD Implementation Analyze. Cada pass opera sobre os modelos semânticos construídos na etapa de modelagem.

---

## A. Detecção de Duplicação

**Objetivo**: identificar requisitos near-duplicate que deveriam ser consolidados.

- Comparar requisitos funcionais por similaridade semântica: mesmo verbo, mesmo objeto ou mesmo outcome.
- Marcar fraseado de menor qualidade para consolidação.
- Duplicações entre user stories e functional requirements são comuns e devem ser apontadas quando criarem ambiguidade ou manutenção duplicada.

**Severidade típica**: `HIGH` quando requisitos são duplicados em mais de uma seção; `MEDIUM` quando há apenas near-duplicate com leve diferença de fraseado.

---

## B. Detecção de Ambiguidade

**Objetivo**: encontrar texto vago ou placeholder que impede implementação.

Apontar:

- Adjetivos vagos sem critérios mensuráveis: `rápido`, `escalável`, `seguro`, `intuitivo`, `robusto`, `amigável`, `flexível`.
- Placeholders não resolvidos: `TODO`, `TKTK`, `???`, `<placeholder>`, `[NEEDS CLARIFICATION]`, `XXX`.
- Verbos sem objeto: "Sistema deve suportar" sem dizer o que deve ser suportado.
- Quantificadores vagos: "muitos usuários", "pouco tempo", "alguns casos".
- Exigência de “nome único” sem definição de quais grafias são equivalentes, em que escopo e quais estados reservam o nome. Consultar a política e as exceções aprovadas antes de apontar ambiguidade.
- Regras de cálculo ou conversão que admitem resultados distintos para a mesma entrada. Conferir se uma decisão vigente resolve a dúvida. Por exemplo, arredondar cada parcela pode produzir um total diferente de arredondar apenas a soma.

**Severidade típica**: `HIGH` para segurança/performance ambíguas; `MEDIUM` para os demais casos.

---

## C. Subespecificação

**Objetivo**: detectar requisitos incompletos.

- Requisitos com verbos, mas sem objeto ou outcome mensurável.
- User stories sem critérios de aceite alinhados.
- Tasks referenciando arquivos, componentes ou comportamentos não definidos em spec/plan.
- Success criteria sem threshold numérico quando o resultado precisa ser mensurado.

**Severidade típica**: `HIGH` quando afeta requisito de alto impacto; `MEDIUM` para suporte.

---

## D. Alinhamento com Constitution

**Objetivo**: garantir que design e requisitos respeitam princípios de governança.

- Qualquer requisito ou elemento do plan conflitando com princípio `MUST`.
- Seções obrigatórias ou quality gates da constitution ausentes no plan/tasks.
- Decisões técnicas que violam defaults da constitution sem justificativa explícita.
- Quando houver política de persistência aprovada, avaliar gatilhos, procedimentos e funções pelo que fazem. Distinguir garantias de integridade de decisões de negócio. Recomendações ainda não adotadas e exceções autorizadas pela política vigente não constituem violações.
- Para exceções de persistência, conferir no ADR a autorização conforme a governança, o escopo, a justificativa, o responsável, os efeitos, o comportamento sob concorrência e os testes previstos. Um ADR por si só não suspende um `MUST`.

**Severidade**: violações de constitution são automaticamente `CRITICAL`, independentemente do contexto.

---

## E. Gaps de Cobertura

**Objetivo**: detectar requisitos órfãos e tasks órfãs.

- Requisitos com zero tasks associadas.
- Tasks sem requisito/story mapeado.
- Requisitos não funcionais não refletidos em tasks: performance, security, observability.
- Edge cases da spec sem tarefa correspondente.
- Gaps de checklist não consumidos pelo backlog.
- Confrontar os cenários de `quickstart.md`, quando houver, e as verificações do backlog com as [condições de teste planejadas](../../tlf-sdd-10-implementation-execute-task/references/test-evidence.md#planejar-a-verificação). Apontar quando a única verificação prevista substitui justamente a dependência que deveria comprovar. Nesta análise documental, verificar se o plano permite obter a prova, sem exigir que o cenário já tenha sido executado.
- Após revisão, compare cada aceite com o trabalho que continua aplicável e seus complementos. Uma marca `[x]` ou um ID mantido, por si só, não sustenta o vínculo. Ignore pendências de checklist explicitamente superadas e confira as sucessoras, inclusive nos casos de divisão ou consolidação.
- Para mudanças compartilhadas, rastrear a [análise de impacto](../../tlf-sdd-interaction-standards/references/component-impact.md) até as tarefas de alteração, migração, atualização do manual e regressão aplicáveis. Conferir os consumidores diretos e indiretos, os agrupamentos justificados e o encaminhamento dos usos fora do escopo. Apontar limites do levantamento quando faltarem evidências.
- Para cada regra de persistência afetada, rastrear o requisito pelo plano, pelo modelo de dados aplicável e pelas tarefas. Conferir a camada responsável, a garantia prevista e as verificações planejadas. Ao mudar uma restrição, conferir a cobertura do tratamento dos dados existentes.
- Quando aplicável, procurar cenários com resultados observáveis para gravações concorrentes, conflitos de integridade e falha parcial. Verificar se descrevem o estado final esperado dos dados e a recuperação prevista, sem executar os testes.
- Para nomes únicos, verificar se as tarefas cobrem edição do próprio registro, duplicação, mudança de escopo, reativação, restauração e conflitos dentro do lote de importação conforme o recorte. Ao adotar ou alterar a comparação, conferir se o plano prevê identificar colisões e obter a decisão do responsável antes de recomendar a migração.

**Severidade típica**: `HIGH` para requisitos funcionais core sem cobertura; `MEDIUM` para NFRs parciais.

---

## F. Inconsistência

**Objetivo**: detectar drift entre artefatos.

- **Drift de terminologia**: mesmo conceito nomeado de forma diferente entre artefatos, por exemplo "cliente" na spec, "customer" no plan e "user" nas tasks.
- Entidades referenciadas no plan ausentes na spec, ou vice-versa.
- Verificar se decisões antigas ainda governam contratos, exemplos, cenários ou dependências ativas. Distinguir esse conflito de uma referência histórica ou de uma transição documentada.
- Contradições de ordenação de tasks, como tasks de integração antes de setup sem nota de dependência.
- Confrontar a compatibilidade declarada com os usos documentados. Por exemplo, uma alteração de valor padrão pode mudar o comportamento de quem omite a propriedade. Em caso de quebra, conferir se a ordem das tarefas preserva os consumidores até a migração prevista.
- Requisitos conflitantes, por exemplo uma seção requer Next.js e outra especifica Vue.
- State transitions na spec divergentes do data model no plan.
- Confrontar as garantias de integridade exigidas com o mecanismo previsto no modelo e nas tarefas. Por exemplo, se duas gravações concorrentes disputam a mesma chave, uma consulta prévia isolada não oferece a garantia atômica de unicidade.
- Para [unicidade de nomes](../../tlf-sdd-5-planning-plan/references/name-uniqueness.md), confrontar os pares de nomes da spec com a matriz de integridade, os contratos e os cenários planejados. Comparar a grafia preservada, a equivalência e o escopo nas gravações e nas consultas por equivalência. Apontar, por exemplo, uma restrição global que impeça homônimos permitidos em catálogos distintos. A busca aproximada pode ter critérios próprios. Fundamentar o achado nos artefatos do projeto.

**Severidade típica**: `HIGH` para contradições; `MEDIUM` para drift de terminologia.

---

## G. Convenções de Borda

**Objetivo**: detectar divergência entre convenções declaradas e uso real nos artefatos.

- Comparar `plan.md` seção `Convenções de Borda` contra `data-model.md`, `contracts/*.md`, exemplos de payload e tasks.
- Rastrear um valor representativo da spec pelos contratos, modelo, interações e tarefas pertinentes. Conferir se cada representação comporta a faixa e a precisão exigidas e preserva as distinções relevantes, como campo omitido, nulo e zero. Verificar se os cenários previstos detectariam uma perda indevida. Avaliar o efeito das conversões conforme a regra aprovada, sem exigir tipos idênticos ou matriz própria.
- Para falhas, confrontar os resultados publicados com os que cada consumidor declara tratar. Conferir significado, escopo, parâmetros, alvos e recuperação nas versões suportadas. Quando houver códigos, apontar reutilização incompatível ou dependência de código retirado. Distinguir a identidade do erro de uma eventual referência da ocorrência.
- Se o plan declara DB em `snake_case`, mas `data-model.md` cita coluna `userName`, apontar `HIGH`.
- Se contracts declaram payload em `camelCase`, mas exemplo usa `user_name`, apontar `HIGH`.
- Se tasks atravessam fronteiras sem subtarefa de mapper ou validação de paridade, apontar `MEDIUM` ou `HIGH`, conforme risco.
- Para nomes únicos, conferir se a chave de comparação permanece interna e se todos os caminhos que gravam o nome preveem recalculá-la. Verificar se o conflito por duplicidade tem identificação estável, inclusive sob concorrência.

**Severidade típica**: `HIGH` quando o drift afeta payload, persistência, contrato externo ou integração; `MEDIUM` quando é apenas documentação incompleta.

---

## H. Cobertura de Superfícies

**Objetivo**: garantir que toda superfície humana declarada possui especificação e trabalho rastreável proporcionais à cobertura.

- Comparar Interface Coverage da spec, catálogo `interaction-surfaces.md`, plan e `interface-spec.md`.
- Exigir ao menos um `INT-*` para cada superfície `FULL` ou `PARTIAL`.
- Exigir task para cada `INT-*` de superfícies `FULL` ou `PARTIAL`.
- Distinguir uma interação retirada do planejamento de uma remoção a implementar (`REMOVED`). Conferir a tarefa e a verificação da remoção quando esta ainda fizer parte do escopo.
- Verificar se `PARTIAL` e `DEFERRED` explicitam omissões; não inferir paridade automática.
- Apontar tecnologia, form factor, design system ou módulo divergentes do catálogo.
- Não tratar diferença intencional e documentada entre canais como drift.

**Severidade típica**: `CRITICAL` quando uma superfície core `FULL` não possui cobertura que bloqueia a feature baseline; `HIGH` para interação ou task ausente; `MEDIUM` para omissão parcial não bloqueante.

---

## I. Consistência de Interação

**Objetivo**: validar que cada interação possui contrato implementável e coerente com os demais artefatos.

- Comparar inventário e detalhes de cada `INT-*`.
- Verificar estados canônicos definidos ou justificados como N/A.
- Comparar responsividade/adaptação contra form factors do catálogo.
- Comparar acessibilidade contra princípios MUST da constitution.
- Verificar wireframe obrigatório e coerência com o texto, que permanece fonte de verdade.
- Comparar campos e operações consumidos contra `contracts/*.md`.
- Confrontar o efeito declarado da falha com a orientação de `messages.md`, a ação oferecida pela interação e os cenários previstos nas tarefas. Verificar, quando aplicável, a contingência para código desconhecido ou parâmetro ausente, a associação de erros à versão enviada e a confirmação do resultado antes de repetir uma operação de efeito incerto.
- Verificar rastreabilidade `INT-* -> Story/FR -> Contract -> Task`.
- Comparar cada capacidade consumida com a ficha e os exemplos do [manual de uso](../../tlf-sdd-interaction-standards/references/component-usage.md). Distinguir o contrato atual da evolução planejada. Conferir os resultados esperados das regressões sem tratar exemplos ou tarefas previstas como prova de execução. Encaminhar divergências da ficha ao SDD Interaction Standards.
- Verificar se tasks planejam testes, dados reais, inspeção visual ou contrato CLI/TUI conforme aplicável.
- Se um conflito de integridade atingir o usuário, conferir no contrato e na interação a orientação para recuperação, sem expor detalhes internos ou dados de outro registro.
- Para duplicidade de nome em formulário, conferir se a interação vincula o erro ao campo e preserva o rascunho para correção, inclusive após uma indicação preliminar de disponibilidade.

**Severidade típica**: `HIGH` para interação sem detalhe, contrato divergente ou wireframe obrigatório ausente; `MEDIUM` para estado, responsividade ou evidência parcialmente especificados.

---

## Heurística de Severidade

| Severidade | Critério |
|------------|----------|
| `CRITICAL` | Viola princípio `MUST` da constitution, artefato core ausente, requisito com zero cobertura que bloqueia funcionalidade baseline |
| `HIGH` | Requisito duplicado ou conflitante, atributo de segurança/performance ambíguo, critério de aceite não testável, contrato divergente |
| `MEDIUM` | Drift de terminologia, cobertura ausente de requisito não funcional, edge case subespecificado, checklist gap não consumido |
| `LOW` | Melhoria de estilo/redação, redundância menor que não afeta ordem de execução |

---

## Limites Operacionais

- Máximo de 50 findings; overflow vai para resumo.
- Resultados devem ser determinísticos: reexecutar sem mudanças produz os mesmos IDs e contagens.
- Nunca alucinar seções ausentes; reportar como gap.
- Findings devem citar localização concreta sempre que possível.
