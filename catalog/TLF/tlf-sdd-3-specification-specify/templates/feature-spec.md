# Feature Specification: [FEATURE NAME]

**Feature**: `[short-name]`
**Created**: [DATE]
**Status**: Draft

## Interface Coverage

| Surface | Type | Actors | Coverage | Functional Behavior | Excluded or Deferred Behavior |
|---------|------|--------|----------|---------------------|-------------------------------|
| [canonical surface name] | [CLI/TUI/Desktop/Web/Mobile Web/Android/iOS/Other] | [roles] | [FULL/PARTIAL/DEFERRED/N/A] | [what users can accomplish] | [explicit omissions] |

Do not include frameworks, languages, routes, components or implementation details in this table.

## User Scenarios & Testing

### User Story 1 - [Brief Title] (Priority: P1)

[Descrição da jornada do usuário em linguagem natural]

**Why this priority**: [Valor entregue e por que tem esta prioridade]

**Independent Test**: [Como testar esta story independentemente]

**Acceptance Scenarios**:

1. **Given** [estado inicial], **When** [ação], **Then** [resultado esperado]
2. **Given** [estado inicial], **When** [ação], **Then** [resultado esperado]

---

### User Story 2 - [Brief Title] (Priority: P2)

[Descrição da jornada]

**Why this priority**: [Justificativa]

**Independent Test**: [Como testar]

**Acceptance Scenarios**:

1. **Given** [estado], **When** [ação], **Then** [resultado]

---

### User Story 3 - [Brief Title] (Priority: P3)

[Descrição da jornada]

**Why this priority**: [Justificativa]

**Independent Test**: [Como testar]

**Acceptance Scenarios**:

1. **Given** [estado], **When** [ação], **Then** [resultado]

---

### Edge Cases

<!-- Se outra ação puder alterar o resultado da jornada, descreva o efeito esperado de cada tentativa e o estado final conforme as regras do projeto. -->

- What happens when [condição de contorno]?
- How does system handle [cenário de erro]?

## Requirements

### Functional Requirements

<!-- Quando o acesso afetar a jornada, vincule aos requisitos os atores, operações, dados, condições e resultados permitidos ou recusados. Use uma matriz de permissões apenas se facilitar a comparação. -->

<!-- Para nomes únicos, declare o campo, o escopo, os estados que reservam o nome, a grafia exibida e as regras de equivalência. Inclua nos cenários de aceite exemplos de nomes equivalentes e distintos e o resultado esperado em caso de conflito. -->

<!-- Se a precisão ou a representação alterar o resultado, vincule ao requisito a regra de negócio aplicável. Use no aceite uma entrada que permita conferir o valor preservado, calculado ou exibido e os limites de qualquer perda autorizada. -->

- **FR-001**: System MUST [capacidade específica]
- **FR-002**: System MUST [capacidade específica]
- **FR-003**: Users MUST be able to [interação chave]
- **FR-004**: System MUST [requisito de dados]
- **FR-005**: System MUST [comportamento]

### Key Entities (include if feature involves data)

<!-- Quando o ciclo de vida afetar a jornada, descreva os estados e vínculos relevantes. Explicite nos requisitos e cenários os efeitos sobre novos usos, operações em andamento e histórico, conforme o caso. -->

- **[Entity 1]**: [O que representa, atributos chave sem implementação]
- **[Entity 2]**: [O que representa, relacionamentos]

## Success Criteria

### Measurable Outcomes

- **SC-001**: [Métrica mensurável, ex: "Usuários completam cadastro em menos de 2 minutos"]
- **SC-002**: [Métrica mensurável, ex: "Sistema suporta 1000 usuários concorrentes"]
- **SC-003**: [Métrica de satisfação, ex: "90% dos usuários completam a tarefa na primeira tentativa"]
