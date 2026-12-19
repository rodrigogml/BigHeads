# Domínio: Requirements (Genérico)

Itens exemplo para checklist de qualidade geral de requisitos. Usar quando o domínio específico não se aplica ou como complemento.

## Completude

- Todos os requisitos funcionais necessários estão documentados? [Completude]
- Requisitos não funcionais estão cobertos (performance, security, observability)? [Completude]
- Declarações explícitas de fora-de-escopo estão documentadas? [Completude]

## Clareza

- Cada requisito usa verbo imperativo testável (MUST, SHOULD)? [Clareza]
- Adjetivos vagos (robusto, escalável, intuitivo) são quantificados? [Clareza]
- Placeholders (TODO, TKTK, ???) foram resolvidos? [Completude]

## Consistência

- Requisitos se alinham sem conflitos entre si? [Consistência]
- Terminologia é consistente (mesmo conceito com mesmo nome)? [Consistência]
- Requisitos não contradizem princípios da constitution? [Constitution Alignment]

## Mensurabilidade

- Success criteria são objetivamente verificáveis? [Mensurabilidade]
- Critérios de aceite podem ser transformados em teste automatizado? [Mensurabilidade]
- Métricas têm threshold definido (não apenas "deve ser rápido")? [Clareza]

## Cobertura de Cenários

- Happy paths estão documentados? [Cobertura]
- Error paths têm comportamento esperado definido? [Cobertura]
- Edge cases (limite, concorrência, timeout) são cobertos? [Edge Case, Gap]

## Persistência e integridade

- A spec identifica a regra que deve continuar válida após a gravação e seu escopo, como a unicidade de um código dentro de cada catálogo? [Clareza]
- O plano e o modelo de dados distinguem quem decide a operação de negócio de quem garante a integridade dos dados, em conformidade com a política aprovada? [Consistência]
- Se uma decisão de negócio for delegada ao banco por exceção, o ADR vinculado identifica escopo, justificativa, autorização, responsável, efeitos, comportamento sob concorrência e testes previstos? [Rastreabilidade]
- Os critérios de aceite definem os resultados admissíveis de gravações concorrentes, como a criação de um único registro quando duas inclusões disputam o mesmo código exclusivo? [Cobertura]
- Quando a regra precisa valer sob concorrência, o plano descreve como garanti-la de forma atômica? [Consistência]
- Em caso de falha parcial, está definido o que permanece gravado e como recuperar a operação sem duplicar efeitos? [Cobertura]
- Se o conflito de integridade for visível à pessoa, o contrato define como orientá-la a prosseguir sem expor detalhes internos ou dados de outro registro? [Clareza]
- Ao mudar uma restrição, o plano prevê o tratamento dos dados existentes que a violariam? [Completude]
- É possível rastrear cada regra até a garantia e o cenário de teste previstos no planejamento e, quando disponíveis, até as tarefas correspondentes? [Rastreabilidade]

## Unicidade de nomes

Use a [referência de unicidade de nomes](../../tlf-sdd-5-planning-plan/references/name-uniqueness.md) para identificar casos relevantes. Cite no checklist apenas os artefatos do projeto. Aplique as perguntas de unicidade somente aos campos abrangidos pela regra.

- A spec identifica quais nomes admitem repetição, quais exigem unicidade, em que escopo e com quais exceções? [Clareza]
- Está definido como fica a grafia exibida e gravada após normalização, inclusive o tratamento de entradas sem caracteres visíveis ou acima do limite? [Completude]
- Os exemplos mostram pares equivalentes e distintos conforme a política de caixa, acentos, espaços, formas Unicode, pontuação e números? [Mensurabilidade]
- A regra define se o nome continua reservado após inativação ou exclusão lógica e como tratar conflitos na reativação ou restauração? [Cobertura]
- Os cenários distinguem alterar apenas a grafia do nome de um registro, duplicá-lo e transferi-lo para um escopo onde o nome já está reservado? [Cobertura]
- A garantia de gravação cobre nomes equivalentes inseridos simultaneamente no mesmo escopo e permite a repetição entre escopos independentes? [Consistência]
- A importação prevê conflitos entre linhas do lote e com nomes já gravados, segundo a mesma regra dos demais canais? [Cobertura]
- O contrato define quem recalcula a chave de comparação na gravação e impede que o cliente determine essa chave? [Consistência]
- O erro de duplicidade é identificável nos canais afetados e, em formulários, associado ao campo sem perda dos dados preenchidos? [Clareza]
- Na adoção ou alteração da política, o plano prevê identificar colisões existentes e obter a decisão do responsável sobre seu tratamento antes de recomendar a migração? [Rastreabilidade]

## Dependências e Premissas

- Dependências externas são explícitas e validadas? [Completude]
- Premissas assumidas estão documentadas? [Clareza]
- Fallbacks em caso de dependência indisponível são definidos? [Completude]

## Rastreabilidade

- User stories se ligam a requisitos funcionais? [Traceability]
- Tasks mapeiam a requisitos/stories? [Traceability]
- Critérios de aceite se ligam a success criteria? [Traceability]

## Ambiguidades

- Marcações `[NEEDS CLARIFICATION]` foram resolvidas? [Ambiguity]
- Requisitos com interpretação múltipla foram refinados? [Ambiguity]
