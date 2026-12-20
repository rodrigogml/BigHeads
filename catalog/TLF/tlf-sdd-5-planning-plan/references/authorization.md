# Permissões e autorização

Use esta referência para planejar como aplicar as regras de acesso da feature. Parta da spec e da política aprovada, estejam elas expressas em requisitos, cenários ou em uma matriz. Se o acesso já estiver resolvido, identifique a garantia reaproveitada e confira se cobre o novo caminho. Uma operação pública pode exigir apenas a delimitação dos dados que expõe.

## Reconstruir a decisão

Para cada regra de acesso distinta, identifique quem solicita a operação, em nome de quem ela é executada, qual recurso será lido ou alterado e que condições influem no resultado. Distinga a comprovação de identidade da permissão para realizar aquela operação. Verifique de onde vêm os dados usados na decisão e quem pode modificá-los. Por exemplo, a unidade selecionada por uma pessoa indica onde pretende atuar. Confirme o vínculo que lhe permite atuar ali.

Se duas regras se sobrepuserem, procure a precedência definida pelo projeto, inclusive para exceções e delegações. Se faltar uma decisão funcional indispensável, siga a [Etapa 1 do planejamento](planning-plan.md#etapa-1--contexto). Preserve o escopo aprovado. Não deduza concessões da presença de um comando na interface, da ausência de uma linha na matriz ou dos privilégios técnicos de um serviço.

## Avaliar o modelo adotado

Compare alternativas apenas quando houver uma escolha técnica relevante. Os exemplos podem ser combinados ou substituídos por uma abordagem própria do projeto.

| Alternativa | Quando considerar | O que conferir |
|---|---|---|
| Política existente da plataforma ou do domínio | As mesmas regras já protegem operações equivalentes. | Cobertura dos novos recursos, campos, canais e identidades de serviço. |
| Papéis ou perfis (RBAC) | Responsabilidades estáveis agrupam operações. | Como se combinam os papéis e em quais unidades ou contextos cada um vale. |
| Atributos (ABAC) | A decisão varia com características do ator, do recurso ou do contexto. | Origem e atualização dos atributos, condições ausentes e precedência das regras. |
| Vínculos ou concessões por recurso | Propriedade, participação, compartilhamento ou delegação determinam o acesso. | Alcance, validade, herança e efeito da remoção do vínculo. |

## Aplicar a regra nos caminhos afetados

Localize a camada que pode impedir a leitura, a entrega ou a alteração. Planeje a verificação em cada caminho protegido, inclusive quando a operação puder ser chamada diretamente. A visibilidade de comandos na interface pertence ao desenho da interação. Se a autorização exigida não puder ser confirmada, indique como impedir a operação protegida e comunicar a falha sem expor dados restritos.

- **Consultas e saídas** — Delimite registros e campos em consultas individuais, listagens, relatórios, impressões e exportações. Considere o que filtros, totais, contagens, arquivos e mensagens de recusa podem revelar. Aplique a regra prevista para cada operação, inclusive quando consultar e exportar tiverem alcances distintos.
- **Alterações** — Identifique quais campos podem ser recebidos e quais podem mudar. Quando a operação alterar o próprio escopo, como numa transferência entre unidades, avalie as condições de origem e destino. Relacione as restrições por estado ao [ciclo de vida dos registros](record-lifecycle.md).
- **Lotes e integrações** — Identifique o ator efetivo e o alcance de cada item. Para um conjunto com itens autorizados e restritos, use o resultado integral ou parcial previsto na spec. Delimite os efeitos confirmados e o que o retorno pode informar sobre os demais itens.
- **Mudanças de acesso** — Se a permissão puder expirar ou ser revogada, identifique quando a mudança produz efeito e onde reavaliar a autorização. Considere sessões, decisões em cache, [operações concorrentes](concurrency.md) e trabalhos enfileirados conforme o risco. Em uma entrega posterior, distinga a solicitação, a geração e o acesso ao resultado.

## Registrar e verificar

Use os [entregáveis aplicáveis](planning-plan.md#entregáveis). Vincule os requisitos aos pontos de aplicação em `plan.md` e registre alternativas em `research.md` quando houver pesquisa. Se a decisão depender de dados ou vínculos modelados, indique sua origem em `data-model.md`. Nos contratos afetados, descreva os limites de entrada e saída e o resultado observável da recusa. Evite copiar a matriz funcional para cada artefato.

Para fluxos críticos, planeje em `quickstart.md` os resultados previstos na spec. Quando a operação admitir tanto uma concessão quanto uma recusa, varie uma condição decisiva mantendo as demais iguais. Por exemplo, para uma edição restrita à própria unidade, compare dois registros equivalentes de unidades diferentes. Para uma consulta pública, pode bastar conferir quais dados são entregues. Verifique o resultado, os dados retornados e a ausência de efeitos indevidos.
