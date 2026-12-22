# Contracts: [FEATURE]

Contratos de interface externa (APIs, CLI, eventos). Um arquivo por grupo de endpoints quando aplicável.

## [Endpoint/Command/Event]

**Method**: POST /api/v1/resource

**Authentication**: [Como a identidade é verificada, se exigida pelo projeto]

**Authorization**: [Requisito e escopo da operação, incluindo os dados permitidos ou o alcance público previsto]

<!-- Quando pertinente, indique nos campos de entrada e saída as restrições por ator e contexto. Descreva o resultado da recusa sem revelar dados protegidos. -->

<!-- Para valores sujeitos a conversões, declare a representação transmitida, a unidade, os limites, a distinção entre omissão, nulo e valores explícitos e como tratar excedentes. Vincule a regra e dê exemplos de entrada e saída que permitam verificar o valor interpretado nas duas pontas. -->

### Request

| Field | Type | Required | Validation |
|-------|------|----------|------------|
| name | string | yes | min 3, max 100 |

### Response (200)

| Field | Type | Description |
|-------|------|-------------|
| id | uuid | Created resource ID |

### Error Responses

<!-- Adapte o sinal de erro e a representação ao protocolo e à decisão do plano. Vincule a definição compartilhada pelo escopo e pelo identificador quando houver. Mantenha aqui a definição local quando esta operação for a fonte oficial. -->

| Sinal ou status | Identidade ou condição e origem | Parâmetros e alvo permitidos | Efeito confirmado e recuperação |
|---|---|---|---|
| [Resposta, evento, saída ou exceção] | [Código e referência ou condição reconhecível] | [Tipos, obrigatoriedade, campo ou item, se aplicável] | [O que ocorreu e o que pode ser feito] |

<!-- Quando pertinente, descreva a associação ao envio e à versão dos valores, múltiplas falhas, referência de ocorrência, texto de contingência autorizado e reação a resposta desconhecida ou incompleta. Inclua exemplos compatíveis com os dados permitidos ao consumidor. -->
