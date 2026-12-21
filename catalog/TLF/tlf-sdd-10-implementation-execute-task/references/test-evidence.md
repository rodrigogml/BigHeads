# Validade das evidências de teste

Uma evidência sustenta uma afirmação sobre um cenário e um alvo. Para decidir se ela atende ao critério, verifique o que precisaria ser diferente para mudar o resultado. Detalhe somente as condições que influenciam essa conclusão. Siga as exigências do projeto e do trabalho em execução.

## Planejar a verificação

- Identifique o critério, a ação e o efeito observável que distingue sucesso de falha. Inclua o estado final quando a resposta inicial não bastar.
- Indique as condições determinantes, como versão de um serviço, mecanismo de persistência, configuração, perfil de acesso, canal ou dispositivo. Explique como reconhecer o alvo correto quando houver risco de confusão.
- Separe as dependências que precisam participar de verdade daquelas que podem ser simuladas. Dados sintéticos podem exercitar uma integração real. Um substituto que produza a própria resposta a verificar limita o que o cenário demonstra.
- Proponha um método proporcional ao risco. Preserve as verificações reais já exigidas pelo contrato. Registre as condições no cenário ou na tarefa existente, sem exigir um ambiente, ferramenta ou documento adicional para todo projeto.

## Conferir o que foi exercitado

Na execução autorizada, confirme o alvo antes de interpretar o resultado. Em revisão ou auditoria, use apenas fontes permitidas pelo trabalho. Esta referência não autoriza executar testes, implantar versões, mudar configurações, acessar serviços ou gravar arquivos.

1. **Versão efetiva.** Para um teste local sobre fontes, identifique o módulo e o estado testado, incluindo alterações locais relevantes. Para um artefato compilado, serviço ou aplicação carregada, procure uma ligação verificável com a versão em exame, como a identificação do build servido, o manifesto carregado ou um registro da geração e inicialização usadas no teste. O commit local, o nome do ambiente ou uma URL, isoladamente, não identificam o que respondeu.
2. **Condições observadas.** Compare o ambiente efetivo e as dependências reais, simuladas ou indisponíveis com as condições do cenário. Se houver diferença, mostre por que o mecanismo exigido continua representado ou delimite a lacuna. Por exemplo, uma base temporária pode servir quando exercita o mesmo mecanismo de integridade e a configuração relevante do cenário.
3. **Resultado observado.** Confirme que o caso foi selecionado e executado. Compare o resultado e o estado final com o esperado. Distinga aprovação, falha, bloqueio, caso ignorado e ausência de execução. Um comando pode terminar com código zero sem executar o caso necessário. Uma falha de preparação pode impedir a observação do comportamento.
4. **Alcance.** Identifique o que a prova confirma, o que contradiz e o que permanece em aberto. Se o alvo estiver incorreto ou incerto, preserve o fato observado no seu contexto e indique a menor verificação que resta no alvo exigido. Ausência de prova não demonstra defeito.

## Registrar e reaproveitar

No relatório ou registro já previsto, vincule o critério ao alvo, às condições relevantes, ao comando ou procedimento e ao esperado e observado. Inclua a evidência localizável, os limites e eventual verificação pendente. Agrupe condições comuns e cite o registro de origem para evitar duplicação. Em tentativas distintas, associe cada resultado ao respectivo alvo, sem combinar provas de versões incompatíveis. Preserve apenas trechos necessários, omitindo credenciais, dados pessoais e valores sensíveis.

Antes de reutilizar uma prova, compare o critério vigente, o caminho exercitado e as mudanças posteriores ao teste. Após correção, novo build ou troca de ambiente, refaça as verificações afetadas quando a execução estiver autorizada e for necessária. Em leitura, indique quais precisam ser repetidas. Uma diferença de versão por si só não invalida uma prova independente da mudança. Quando o critério exigir uma entrega específica, comprove essa entrega.

| Situação | Conclusão sustentada |
|---|---|
| Teste unitário com repositório simulado | Pode comprovar a decisão de recusar uma entrada inválida antes da gravação. Uma garantia de unicidade sob concorrência exige evidência do mecanismo real adotado. |
| Aplicação aberta mostra o fluxo correto, mas o manifesto carregado é anterior à correção | O resultado descreve a versão anterior. Falta verificar o fluxo na versão corrigida. |
| A suíte terminou com sucesso e o caso de integração foi ignorado | Os casos executados conservam seus resultados. A integração continua sem comprovação. |
