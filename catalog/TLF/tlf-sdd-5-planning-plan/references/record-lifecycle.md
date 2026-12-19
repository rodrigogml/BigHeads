# Ciclo de vida dos registros

Consulte esta referência quando o resultado da feature depender de uma mudança de estado, da vigência, da conservação ou da remoção de um registro. Planeje somente as operações do recorte. Um registro imutável pode dispensar transições e um registro editável pode dispensar um campo de estado.

## Partir do efeito esperado

Localize na spec a regra que muda o que pode ser feito com o registro ou com seus vínculos. Identifique o evento que produz o efeito, quando ele passa a valer e quais operações dependem dele. Confira as decisões do projeto e o comportamento dos caminhos de leitura e escrita envolvidos, inclusive rotinas automáticas e integrações pertinentes.

Separe disponibilidade para novos usos, tratamento de operações em andamento e acesso ao histórico. Uma mesma ação pode ter efeitos diferentes em cada contexto. Se a escolha técnica puder alterar um resultado ainda indefinido, indique a dúvida funcional conforme a [Etapa 1 do planejamento](planning-plan.md#etapa-1--contexto). A existência de um campo ou filtro no código é evidência do comportamento atual, insuficiente por si só para decidir o comportamento pretendido.

## Comparar representações compatíveis

Use as alternativas pertinentes ou outra solução que atenda à spec. Um projeto pode combinar estratégias e aproveitar garantias existentes. Os nomes das ações variam conforme o domínio.

| Necessidade identificada | Alternativas a considerar | O que pode mudar a escolha |
|---|---|---|
| Suspender ou encerrar um uso | Registrar a mudança de estado, encerrar um vínculo específico ou derivar a elegibilidade de uma vigência. | O efeito pode atingir apenas um contexto. Retirar um produto de um catálogo pode preservar sua oferta nos demais. |
| Excluir um registro | Remoção física, exclusão lógica ou retirada da associação que o torna visível no recorte. | Compare o que deve deixar de existir com o que deve continuar recuperável. Um filtro que oculta o registro conserva os dados armazenados. |
| Arquivar ou conservar histórico | Manter o registro na origem, separar o acervo, guardar versões ou preservar os valores relevantes no documento que os utilizou. | Considere o que precisa ser consultado, a data de referência, o prazo e a destinação previstos pelo projeto. |
| Reativar ou restaurar | Retomar a disponibilidade, recuperar uma versão anterior ou restabelecer um vínculo. | Confira a identidade a preservar, os vínculos que podem voltar e as condições atuais que podem impedir o retorno. |
| Corrigir um fato já consolidado | Registrar retificação, versão ou operação compensatória quando a regra exigir preservar o fato original. | Verifique os efeitos já produzidos e quais devem permanecer, ser revertidos ou recalculados. |

## Vínculos e efeitos indiretos

Para cada dependência afetada, confira se a regra permite manter, desvincular, substituir ou remover o vínculo, ou se impede a operação. Diferencie itens pertencentes ao registro de referências compartilhadas. Antes de planejar uma remoção em cascata, confirme o alcance autorizado nos dados dependentes. Não deduza a eliminação de um registro compartilhado a partir da remoção de um vínculo.

Por exemplo, se uma venda concluída deve mostrar a descrição do produto na data da compra, avalie guardar essa descrição no item ou referenciar uma versão preservada. Se a consulta deve refletir a descrição vigente, o vínculo atual pode bastar. Um filtro de produtos disponíveis para venda precisa respeitar essa diferença quando a consulta recupera itens antigos.

Quando houver retorno, avalie o que mudou durante a indisponibilidade. Um nome pode ter sido reutilizado, um vínculo pode ter expirado ou um registro dependente pode ter sido removido por outra operação. Aplique a política aprovada de [unicidade de nomes](name-uniqueness.md) quando pertinente. Se uma nova operação puder disputar a transição, consulte [operações concorrentes](concurrency.md) para planejar a garantia necessária.

## Registrar e verificar a decisão

Use os [entregáveis existentes](planning-plan.md#entregáveis) conforme suas condições de aplicação. Registre apenas as decisões relevantes para a feature.

- Sintetize a abordagem em `plan.md`. Quando couber pesquisa, compare em `research.md` as opções viáveis à luz das restrições do projeto.
- Em `data-model.md`, relacione as transições ou regras de derivação aos campos e vínculos afetados. Na matriz de integridade, quando aplicável, indique como preservar o resultado nos caminhos envolvidos, inclusive diante de falha parcial. Se o modelo mudar, considere os registros existentes e identifique tratamentos que dependam de decisão do responsável.
- Nos contratos afetados, descreva o resultado observável da operação e as condições de recusa. Para um fluxo crítico, escolha em `quickstart.md` um cenário que diferencie os efeitos relevantes. Por exemplo, após a retirada de um produto, confronte uma nova inclusão, a confirmação de um pedido aberto e a consulta de uma venda concluída com os respectivos critérios da spec.
