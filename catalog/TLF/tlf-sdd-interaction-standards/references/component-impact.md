# Impacto em componentes compartilhados

Antes de criar uma solução de interface, consulte o [manual de uso](component-usage.md), os contratos aplicáveis e a implementação disponível. Para o simples uso de uma configuração existente, registre a integração e verifique a interação consumidora. Aplique a análise abaixo quando uma criação, alteração, correção, substituição ou remoção puder mudar o contrato ou o comportamento compartilhado. Inclua mudanças indiretas em dependências, tokens ou valores padrão com efeito observável.

## Decisão de reúso

| Situação observada | Decisão a fundamentar |
|---|---|
| A API já atende ao caso | Reutilizar a configuração ou composição pública e vincular o exemplo. Se faltar documentação, encaminhar a lacuna. |
| A necessidade se repete e pertence à finalidade do componente | Avaliar a evolução compartilhada e a preservação dos usos atuais. |
| O comportamento é próprio de um contexto | Avaliar uma especialização ou composição local sobre a API pública. Manter a regra de negócio no consumidor. |
| A responsabilidade é distinta e as alternativas existentes são insuficientes | Justificar um novo componente, suas fronteiras e a evidência de necessidade. |

## Levantamento e compatibilidade

1. Identifique origem, versão, símbolo público, regra e capacidade afetada, quando houver. Compare o contrato atual e o proposto. Inclua mudanças de comportamento mesmo que a assinatura permaneça igual.
2. Localize consumidores diretos em usos e importações. Siga também reexportações, adaptadores, variantes, componentes compostos e layouts até as telas e funcionalidades que os utilizam. Cruze o código com os contratos, exemplos, testes e referências `SURF-*` e `INT-*` existentes. Registre as fontes examinadas, os limites e os usos dinâmicos ou externos sem confirmação. Uma busca vazia por nome pode deixar consumidores indiretos de fora.
3. Para cada uso, identifique o que muda e o que deve permanecer estável. Compare entradas, tipos, valores omitidos, eventos e sua ordem, extensões, estados, apresentação, acessibilidade e interação conforme o efeito. Classifique a mudança como **compatível**, **incompatível** ou **a confirmar**, com evidência. Para um componente novo sem uso anterior, declare a condição inicial.
4. Para quebra de compatibilidade, proponha uma alternativa que preserve os usos vigentes ou uma migração explícita. Indique sequência, dependências, convivência de versões quando necessária, critérios de retirada e recuperação em caso de falha. Encaminhe decisões materiais ao responsável e delimite o trabalho autorizado. Mantenha visíveis os consumidores fora desse escopo.

## Registro e verificação

Use **Impacto em componentes compartilhados** no plano da feature ou o plano de correção de um bugfix. Para cada consumidor, vincule a mudança aos contratos, exemplos, demonstrações e regressões pertinentes. Agrupe usos equivalentes somente quando o efeito e o teste forem os mesmos e preserve a lista de usos. Aponte a evidência necessária para resolver incertezas. Use as fontes do próprio projeto nas referências dos artefatos gerados.

Planeje e confira separadamente o componente isolado, o uso alterado e usos que devem conservar o resultado anterior. Após a implementação, reveja o levantamento pelo diff efetivo. Registre nas evidências da tarefa os cenários executados, a versão, os resultados e o que ficou sem verificação. Encaminhe ao curador da ficha a API entregue e os exemplos a rever. Um resultado isolado não confirma a integração em todas as superfícies.

Por exemplo, mudar o padrão de seleção de uma tabela pode afetar uma listagem que omite essa opção e um seletor que usa a tabela internamente. Compare os dois fluxos com uma tela que já configura a seleção explicitamente. Se apenas o seletor precisar do novo comportamento, avalie configurá-lo no próprio seletor. Se o padrão compartilhado mudar, cubra também a listagem e a tela que deve permanecer inalterada.
