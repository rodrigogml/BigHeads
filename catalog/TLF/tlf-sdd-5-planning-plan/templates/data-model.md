# Data Model: [FEATURE]

## Entity: [Name]

<!-- Ajuste os campos ao modelo do projeto. Inclua estado persistido apenas quando adotado e confira a correspondência com as transições descritas. -->

| Field | Type | Constraints | Notes |
|-------|------|-------------|-------|
| id | UUID | PK | Auto-generated |
| name | string | NOT NULL, min 3 chars | |
| created_at | timestamp | NOT NULL | Auto-set |

### Relationships

- [Entity A] 1:N [Entity B] via `entity_a_id`
- [Entity C] N:M [Entity D] via `entity_c_entity_d` join table

### State Transitions (if applicable)

<!-- Omita a seção quando não houver transições relevantes. Para estado derivado, indique a regra e os dados de origem. -->

- [Requisito] — [Condição de origem] → [ação ou evento e condições de aceite] → [resultado e efeitos sobre vínculos e histórico]

## Precisão e representação de dados

<!-- Matriz opcional. Use apenas quando facilitar o confronto entre valores ou transformações relevantes. Omita se os campos ou uma fonte vinculada já registrarem as decisões. Agrupe campos com a mesma regra. -->

| Requisito e dado | Significado e unidade | Representação, limites e precisão | Cálculo, conversão e excedentes | Saída e verificação |
|---|---|---|---|---|
| [ID e campos] | [Grandeza ou identidade e estados distintos] | [Tipo, faixa, precisão total e escala quando pertinentes] | [Regra, precisão intermediária, etapa e modo de arredondamento ou recusa] | [Vínculo ao contrato, restrição de apresentação e exemplo esperado] |

<!-- Para alterações, indique a vigência, o efeito nos registros anteriores e o tratamento autorizado. Vincule a análise existente quando houver. -->

## Persistência e integridade

<!-- Use uma matriz por modelo quando houver garantias de integridade afetadas. Omita a seção nos demais casos. -->

| Requisito, regra e escopo | Decisão de negócio e camada responsável | Garantia de integridade e mecanismo | Verificação planejada e resultado esperado |
|---|---|---|---|
| [ID e condição que deve permanecer válida] | [Quem decide a operação e sob quais condições] | [Como a persistência assegura a regra, inclusive sob concorrência] | [Cenário, resultado por tentativa e estado final] |

<!-- Para nome único, identifique na linha da regra o campo, o escopo, os estados participantes e a reutilização permitida. Registre a grafia normalizada, a derivação da chave interna, a garantia atômica e pares de nomes equivalentes e distintos. Vincule exceções e o tratamento das colisões existentes nos itens abaixo. -->

<!-- Vincule os itens aplicáveis às respectivas regras. Use links para decisões e cenários já detalhados. -->

- **Governança** — [Princípio aplicável e vínculo com o ADR de eventual exceção]
- **Falha parcial e recuperação** — [Limite da operação, efeitos confirmados, reversão ou retomada segura]
- **Dados existentes** — [Detecção de incompatibilidades, tratamento autorizado e verificação da migração]
