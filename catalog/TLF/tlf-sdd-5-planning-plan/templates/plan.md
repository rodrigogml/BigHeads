# Implementation Plan: [FEATURE]

**Feature**: `[feature-short-name]` | **Date**: [DATE] | **Spec**: [link relativo]

## Summary

[Requisito primário + abordagem técnica da pesquisa]

## Technical Context

**Language/Version**: [ex: Java 21, Go 1.24, Python 3.11, TypeScript 5.x ou NEEDS CLARIFICATION]
**Primary Dependencies**: [ex: Spring Boot, Chi v5, FastAPI, React 18 ou NEEDS CLARIFICATION]
**Storage**: [ex: PostgreSQL, Redis, files ou N/A. Vincule a matriz de persistência e integridade de data-model.md quando aplicável.]
**Testing**: [ex: JUnit, go test, pytest, vitest ou NEEDS CLARIFICATION]
**Target Platform**: [ex: Kubernetes, Vercel, mobile ou NEEDS CLARIFICATION]
**Project Type**: [ex: library, cli, web-service, mobile-app ou NEEDS CLARIFICATION]
**Performance Goals**: [ex: 1000 req/s, 60 fps ou NEEDS CLARIFICATION]
**Constraints**: [ex: <200ms p95, <100MB memory ou NEEDS CLARIFICATION]
**Scale/Scope**: [ex: 10k users, 1M LOC ou NEEDS CLARIFICATION]

<!-- Quando a representação puder alterar o resultado, registre a estratégia, a fonte da regra e os vínculos com o modelo de dados e os contratos aplicáveis. Para um fluxo interno sem esses artefatos, indique aqui as transformações autorizadas e o resultado esperado. -->

## Contratos de erros

[Decisão sobre o uso do catálogo, motivo e fonte oficial no escopo da feature. Vincule o catálogo, o registro existente ou os contratos aplicáveis. Quando não houver erro relevante, justifique.]

<!-- Registre o modelo de comunicação e as convenções adotadas ou referencie a fonte que já os define. Em fluxos internos sem contrato externo, identifique condições observáveis, parâmetros, efeitos e recuperação. -->

## Interaction Surface Architecture

**Surface Catalog**: [link para docs-tlf/planning/interaction-surfaces.md ou N/A — sem superfície humana]
**Interface Design Applicability**: [REQUIRED ou N/A — motivo]

| Surface ID | Feature Coverage | Technology Decision | Module/Repository | Notes |
|------------|------------------|---------------------|-------------------|-------|
| SURF-WEB-ADMIN | FULL/PARTIAL/DEFERRED/N/A | [language, framework and runtime] | [real path] | [design system or constraints] |

## Impacto em componentes compartilhados

<!-- Omita esta seção se a feature não criar, alterar, substituir ou remover um componente compartilhado de GUI. Agrupe apenas consumidores com o mesmo impacto e verificação. -->

| Componente e capacidade | Consumidores e evidência | Compatibilidade e decisão | Manual e regressões |
|---|---|---|---|
| [Origem, identidade pública, capacidade e mudança] | [Uso direto ou indireto, caminho, SURF-* e INT-* existentes ou jornada] | [Antes e depois, compatibilidade, migração ou encaminhamento] | [Ficha e exemplos afetados, teste e resultado esperado] |

<!-- Registre os limites da busca e o que falta confirmar. Não atribua IDs futuros às interações. -->

## Comunicação com o usuário

| Canal | Situação | Recorte |
|-------|----------|--------|
| [gui, console, reports, emails ou notifications] | [NEW ou EXISTING] | [Fluxo afetado e referência à fundação quando houver] |

## Constitution Check

*GATE: Deve passar antes do Phase 0. Rechecar após Phase 1.*

| Princípio | Status | Notas |
|-----------|--------|-------|
| [Nome] | PASS / FAIL / N/A | [Detalhes] |

## Project Structure

### Documentation (this feature)

```text
docs-tlf/
├── specs/<feature-short-name>/
│   └── spec.md                   # Functional specification
└── planning/
    ├── interaction-surfaces.md  # Shared catalog, when applicable
    ├── error-catalog.md         # Shared error definitions or index, when adopted
    └── <feature-short-name>/
        ├── plan.md               # This file
        ├── research.md           # Phase 0, when applicable
        ├── data-model.md         # Phase 1, when applicable
        ├── quickstart.md         # Phase 1, when applicable
        └── contracts/            # Phase 1, when applicable
```

### Source Code (repository root)

[Árvore de diretórios real do projeto, com paths concretos]

**Structure Decision**: [Decisão documentada sobre estrutura escolhida]

## Convenções de Borda

[Preencher quando a feature atravessa fronteiras entre camadas. Se não aplicar: "N/A — single-layer".]

## Complexity Tracking

> Preencher APENAS se Constitution Check tem violações que precisam justificativa.

| Violação | Por Que Necessário | Alternativa Simples Rejeitada Porque |
|----------|-------------------|--------------------------------------|
| [ex: 4o serviço] | [necessidade] | [por que 3 são insuficientes] |
