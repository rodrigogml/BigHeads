# Quickstart: [FEATURE]

Cenários de teste que validam a implementação end-to-end. Um cenário por fluxo crítico (happy path + pelo menos um error case).

<!-- Em cada cenário aplicável, associe o critério ao resultado observável. Indique as condições que afetam a conclusão e compartilhe as comuns entre cenários. -->

<!-- Quando a representação afetar o resultado, inclua um caso que diferencie as alternativas. Compare a entrada e os valores esperados ao longo das conversões e na releitura, respeitando a exatidão ou a tolerância aprovada. Verifique também o estado após uma recusa quando pertinente. -->

## Condições de verificação

| Cenário e critério | Alvo e como reconhecê-lo | Condições e dependências reais necessárias | Simulações permitidas e limites da prova |
|---|---|---|---|
| [Cenário e requisito] | [Versão, serviço ou módulo, conforme o risco] | [Condições que mudam o resultado] | [O que pode ser substituído e o que fica sem comprovação] |

<!-- Omita a tabela quando os passos já registrarem essas condições. Registre aqui o que será verificado. Os resultados da execução pertencem ao trabalho que realizar a verificação. -->

## Scenario 1: [Happy Path]

1. [Passo]
2. [Passo]
3. **Expected**: [Resultado]

## Scenario 2: [Error Case]

1. [Passo]
2. **Expected**: [Erro esperado]

## Scenario 3: Roundtrip End-to-End (obrigatório para features com borda backend <-> frontend)

Cenário que valida que o payload real do backend casa com o contrato declarado em `contracts/*.md` e com o tipo consumido pelo frontend. Não use mock/fixture; chame o backend de verdade.

1. Subir backend localmente (ex: `npm run dev` ou `make run`).
2. Fazer requisição real ao endpoint crítico (ex: `curl -s http://localhost:3000/api/foo`).
3. Capturar payload e comparar shape contra o contrato:
   - Nomes de campo (case style: camelCase? snake_case?).
   - Tipos (string vs number vs boolean, sem coerção silenciosa).
   - Valores após a leitura pelo consumidor (precisão, unidade, identidade ou ausência, conforme o contrato).
   - Enums (valores literais batem com o schema compartilhado?).
4. Frontend consome o mesmo payload e parseia com schema sem erros.
5. **Expected**: zero divergência entre payload real, contrato declarado e tipo no frontend.

## Scenario 4: Human Interaction Roundtrip (obrigatório quando Interface Design for REQUIRED)

1. Iniciar pela superfície e ação crítica declaradas na spec.
2. Executar a operação real sem substituir o contrato por fixture ou mock.
3. Observar o estado final, erro ou feedback esperado pelo usuário.
4. **Expected**: comportamento funcional, payload real e estado observável permanecem coerentes.
