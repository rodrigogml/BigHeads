# Auditar especialista

Examine o diretório indicado pelo chamador em modo de leitura. Identifique a versão da Estrutura do Especialista usada como referência. A auditoria aceita qualquer pacote acessível e entrega seu próprio parecer, inclusive quando o pacote foi criado por outra pessoa ou agente.

Identifique pelos insumos ou com o chamador o consumidor previsto de cada esquema. Confira na documentação da versão e da configuração aplicáveis o dialeto e o subconjunto de JSON Schema aceitos, inclusive as restrições efetivamente aplicadas pelo consumidor.

## 1. Inventariar e cruzar os arquivos

1. Confira o nome do diretório, a abertura de `specialist.md`, o nome e o slug do manifesto, os arquivos obrigatórios e o formato e as dimensões de `profile.png`.
2. Cruze os IDs dos trabalhos nas duas direções entre `specialist.toml` e o roteamento de `specialist.md`. Para cada referência, confira existência, acesso, pertinência e condições de leitura. Verifique se as instruções específicas respeitam as regras gerais, o escopo e as permissões do trabalho.
3. Para cada trabalho, compare as entradas nas referências, no `startup_prompt` e no seu `input-schema.<work-id>.json`. Verifique se nome, significado, obrigatoriedade, tipos e restrições são coerentes. Confira também os recursos exigidos, as condições de esclarecimento e a portabilidade das instruções.
4. Cruze as condições de conclusão, os IDs de `outcome` e as variáveis de saída entre as referências, o manifesto e `output-schema.json`. Verifique se o esquema representa cada resultado previsto e exige os campos corretos em cada variante. Confira `result` e `summary` na raiz, as variantes dentro de `result` e os campos próprios de cada estado.
5. Se algum trabalho declarar `needs_creator`, verifique se suas instruções delimitam as situações de uso, se o esquema de saída exige `message_to_creator` e se o esquema de entrada daquele trabalho prevê a pergunta e a resposta como campos opcionais. Confira as regras de retomada com e sem a sessão original.

## 2. Avaliar todos os mandamentos

Avalie cada mandamento da versão consultada, pelo título, e registre uma conclusão para cada um. Além dos contratos de entrada e saída, verifique se cada trabalho define resultado esperado, entregáveis, critérios de aceite, procedimento, técnicas, pontos de verificação e correção. Avalie também a independência dos insumos, a fundamentação das conclusões, o tratamento de conflitos, a preservação de artefatos e as regras de aprovação.

Classifique cada critério como **Conforme**, **Não conforme**, **Não verificável** ou **Não aplicável**, com justificativa. Para cada achado, indique o trabalho afetado, o arquivo e o trecho ou teste que sustenta a conclusão. Quando houver uma divergência, explique seu efeito e indique a correção recomendada.

## 3. Validar os contratos e emitir o parecer

Analise o TOML e valide os esquemas segundo o Draft 2020-12. Valide exemplos de entrada e saída para os trabalhos e estados aplicáveis. Verifique casos inválidos, como campo obrigatório ausente, tipo incompatível ou `outcome` fora dos IDs declarados.

Teste também o esquema final no consumidor previsto. Use dados fictícios e a menor chamada sem efeitos que exercite a aceitação do esquema e o contrato da integração. Para uma saída consumida pelo Codex CLI, use `codex exec --output-schema <arquivo>` com o esquema completo, peça uma resposta representativa sem acionar o trabalho e confira o JSON efetivamente retornado. Registre o consumidor e sua versão ou configuração relevante, o caso exercitado, o resultado e eventuais mensagens de erro. Se o consumidor estiver indisponível, classifique a compatibilidade como **Não verificável** e informe o impedimento. Distinga no parecer os resultados normativos, os observados no consumidor e os obtidos por leitura.

Entregue em `outputs.audit_report` um parecer em Markdown com o alvo, a referência normativa, os arquivos examinados, a avaliação de cada mandamento, as divergências, as recomendações e as limitações. Confira se a conclusão global é sustentada pelas avaliações individuais.

- **Conforme** (`compliant`) — Os requisitos aplicáveis foram verificados e atendidos.
- **Requer correções** (`changes_required`) — Há pelo menos uma não conformidade comprovada.
- **Evidência insuficiente** (`insufficient_evidence`) — Foi possível emitir um parecer, mas falta evidência para concluir a conformidade e nenhuma não conformidade foi comprovada.

Retorne `completed` ao entregar o parecer com um desses resultados. Use `failed` quando um impedimento inviabilizar a realização da auditoria e identifique a causa em `reason`.
