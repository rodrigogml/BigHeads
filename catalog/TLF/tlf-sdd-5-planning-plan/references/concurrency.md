# Operações concorrentes

Use esta referência no planejamento quando a ordem ou a sobreposição de operações puder afetar um resultado da spec. As alternativas a seguir são exemplos. Escolha, combine ou descarte estratégias conforme o requisito, a arquitetura e as restrições do projeto. Pode haver soluções diferentes para operações sobre a mesma entidade.

## Identificar a garantia necessária

Parta de um cenário da spec. Reconstrua o que cada operação conhece ao começar, o que pode mudar antes de ela terminar e quais resultados o projeto admite. Inclua caminhos que possam interferir na operação, como importações, sincronização de dispositivos, rotinas agendadas ou outra sessão da mesma pessoa.

Delimite o que precisa permanecer válido. Em um pedido, observações independentes podem coexistir enquanto alterações em itens distintos podem consumir o mesmo limite do pedido. Até pedidos diferentes podem disputar a última unidade de um produto. Use a regra de negócio para determinar se a garantia abrange um campo, um item, uma coleção ou um conjunto de registros.

Se a spec permitir interpretações com efeitos diferentes para o negócio, indique a decisão que falta e siga a [Etapa 1 do planejamento](planning-plan.md#etapa-1--contexto). Por exemplo, “somar três unidades” e “fixar o total em três” produzem resultados diferentes quando a quantidade muda durante a edição. A escolha técnica depende dessa distinção.

## Comparar alternativas pertinentes

Confira as garantias existentes nos caminhos de escrita relevantes e os limites de cada uma. Compare apenas alternativas viáveis. Considere a frequência de disputa, a duração da operação, o custo de esperar ou refazer trabalho e as consequências de perder uma alteração.

| Alternativa | Quando pode servir | O que conferir |
|---|---|---|
| Reaproveitar o comportamento existente | As operações são independentes ou a arquitetura já assegura o resultado. | Verifique a premissa nos caminhos afetados. Um único processo pode receber uma edição baseada em dados antigos. |
| Operação atômica ou transação | Um comando aplica uma mudança relativa ou preserva uma regra entre vários dados. | Avalie se a condição e a escrita são indivisíveis e se o isolamento escolhido cobre a disputa real, inclusive entre registros distintos. |
| Controle otimista por versão ou condição | A operação depende do estado observado no início e pode ser recusada ou reavaliada se ele mudar. | Defina o alcance da revisão e quais mudanças a invalidam. A escrita deve verificar a condição no mesmo ato em que aplica a alteração. |
| Bloqueio pessimista | Uma etapa curta requer acesso exclusivo ao recurso. | Compare o custo da espera com o de repetir a operação. Avalie duração, ordem de aquisição, liberação e recuperação após falha. |
| Reserva temporária | A exclusividade precisa durar enquanto alguém conclui uma ação. | Delimite titularidade, expiração, renovação e o efeito de uma confirmação que chega depois de o recurso ser reservado novamente. |
| Reconciliação de alterações | O domínio admite combinar contribuições independentes. | Compare o estado de origem, o atual e as propostas quando disponíveis. Em coleções, considere identidade, remoção e ordem relevante. Avalie como validar o conjunto se houver nova alteração durante a resolução. |
| Edição colaborativa | Vários participantes precisam construir um resultado comum durante a edição. | Avalie como representar e combinar operações, manter a convergência e recuperar participantes após desconexão. |
| Prevalência segundo uma ordem definida | O negócio admite substituir um valor anterior sem conciliação. | Identifique qual ordem vale, como resolver empates e que informação pode ser perdida. A ordem de chegada pode divergir da ordem de edição. |

Para processos automatizados, diferencie duas intenções independentes de duas entregas do mesmo comando. Se houver repetição, considere a idempotência e os efeitos externos já produzidos. Uma tentativa com resultado desconhecido pode ter sido concluída. Avalie como confirmar seu efeito antes de repeti-la.

## Registrar e verificar a escolha

Use os [entregáveis aplicáveis](planning-plan.md#entregáveis) e vincule a decisão ao requisito. Se a garantia existente bastar, indique a evidência no trecho pertinente do plano quando isso for relevante. Se a sobreposição não afetar o recorte, dispense o assunto. Evite reproduzir o catálogo de alternativas no projeto.

- Em `plan.md`, sintetize a abordagem. Quando houver pesquisa, registre em `research.md` a justificativa e as alternativas efetivamente consideradas.
- Quando a garantia afetar a integridade dos dados, use a matriz de persistência e integridade de `data-model.md`. Quando uma interface externa estiver envolvida, detalhe nos contratos as condições de aceitação, os resultados distinguíveis e a recuperação permitida.
- Para um fluxo crítico, descreva em `quickstart.md` uma sequência que coloque a garantia à prova. Indique o que cada participante observa, a ordem relevante, os efeitos de cada tentativa e o estado final esperado. Escolha o cenário pelo risco do projeto.

Por exemplo, considere um saldo inicial de dez unidades. Se duas entradas independentes acrescentarem uma unidade cada, o saldo esperado será doze. Se o mesmo lançamento de uma unidade chegar duas vezes e o projeto exigir efeito único, o saldo esperado será onze. A semelhança dos dados recebidos, por si só, não resolve qual cenário se aplica.
