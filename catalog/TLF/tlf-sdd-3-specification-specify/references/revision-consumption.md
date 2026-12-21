# Como usar uma especificação revisada

Use estas regras quando uma mudança funcional alcançar o trabalho solicitado. Mantenha os insumos, os limites de leitura e escrita, as aprovações e os resultados previstos para esse trabalho. A revisão pode chegar em qualquer fase.

## Conferir a regra em vigor

1. Identifique a feature, a seção e os requisitos ou aceites envolvidos. Leia o conteúdo vigente da spec, inclusive edições locais. Use o histórico e as respostas superadas de `Clarifications` para reconstituir decisões anteriores. Em trechos sem ID, use a seção e uma passagem inequívoca.
2. Quando houver `request`, o chamador pode indicar em texto o recorte da [revisão](specification-revise.md) ou da [análise de impacto](../../tlf-sdd-9-implementation-analyze/references/change-impact.md), com a decisão, o alvo, as evidências e os limites conhecidos. Esses resultados são opcionais. Confira a origem e a atualidade do recorte. Mesmo com `applied`, compare o comportamento e os aceites com a spec atual. O `base_sha256` identifica a versão anterior.
3. Separe a hipótese da mudança efetiva. Uma proposta, aplicação parcial ou divergência ainda sem decisão não autoriza incorporar o resultado pretendido. Aponte o trecho incerto e prossiga com o que for independente e autorizado. Se a decisão for indispensável, use a forma de esclarecimento prevista no trabalho. Um impacto confirmado pode já estar atendido.

## Comparar o artefato com a mudança

| Mudança | O que conferir |
|---|---|
| Inclusão | Procure primeiro uma decisão ou trabalho que já atenda ao novo requisito. Identifique o que falta. |
| Alteração | Compare condições, resultado esperado e exceções mesmo quando o ID permanece. Preserve as partes compatíveis. |
| Retirada | Confirme a retirada pela decisão ou pelo histórico. Separe os vínculos encerrados dos usos ainda necessários e do trabalho efetivo de remover algo já entregue. |
| Divisão ou consolidação | Siga cada vínculo entre origens e sucessores. Confira cada aceite separadamente, preservando a procedência sem duplicar trabalho ou transferir aprovação em bloco. |

Confira a aplicabilidade dos documentos preservados. Por exemplo, se a spec e o plano dispensarem uma interface antes apenas planejada, o arquivo antigo de interface permanece como histórico. Se houver uma interação já entregue a remover, a remoção ainda exige especificação e verificação.

Compare cada evidência com o comportamento, a versão e as condições que ela demonstra. Distinga plano de teste, teste disponível e resultado observado. Reutilize a prova ainda válida, delimite a parte coberta quando parcial e mantenha como histórico a prova superada. Indique o que requer nova verificação e qualquer limitação de acesso.

Por exemplo, se uma exportação passa a considerar apenas a unidade selecionada, um resultado anterior pode continuar comprovando o formato do arquivo. Para comprovar o filtro, é preciso distinguir registros de unidades diferentes e conferir quais foram exportados.

## Encerrar o trabalho

Em trabalho de escrita, confira novamente as fontes afetadas antes de gravar. Preserve IDs, decisões, marcas e evidências anteriores conforme a convenção do artefato. Torne inequívoca a regra atual e mantenha a ligação com a revisão ou o trecho de origem. Se o recorte já estiver atendido, preserve os arquivos. Repetir a mesma solicitação não deve gerar novo registro, ID ou tarefa.

Em trabalho de leitura, apresente as diferenças na resposta. Em ambos os casos, informe o que permanece válido, o que mudou e eventuais pendências no formato do trabalho. Indique o responsável por uma providência externa sem executar outro trabalho por conta da revisão.
