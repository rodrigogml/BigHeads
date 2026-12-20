# Contracts: [FEATURE]

Contratos de interface externa (APIs, CLI, eventos). Um arquivo por grupo de endpoints quando aplicável.

## [Endpoint/Command/Event]

**Method**: POST /api/v1/resource

**Authentication**: [Como a identidade é verificada, se exigida pelo projeto]

**Authorization**: [Requisito e escopo da operação, incluindo os dados permitidos ou o alcance público previsto]

<!-- Quando pertinente, indique nos campos de entrada e saída as restrições por ator e contexto. Descreva o resultado da recusa sem revelar dados protegidos. -->

### Request

| Field | Type | Required | Validation |
|-------|------|----------|------------|
| name | string | yes | min 3, max 100 |

### Response (200)

| Field | Type | Description |
|-------|------|-------------|
| id | uuid | Created resource ID |

### Error Responses

| Status | Code | Description |
|--------|------|-------------|
| 400 | VALIDATION_ERROR | Invalid input |
| 409 | CONFLICT | Resource already exists |
