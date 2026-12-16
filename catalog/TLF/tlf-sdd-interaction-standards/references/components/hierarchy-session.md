# Fonte e sessão de hierarquia

Use este contrato compartilhado em [Tabela hierárquica](tree-table.md), [ComboBox hierárquico](tree-combobox.md) e [Picker hierárquico](picker.md). A fonte do domínio determina os dados e caminhos autorizados, a elegibilidade e a revisão. Cada controle usa sessão própria, com contexto, finalidade e duração explícitos.

## Entradas e saídas da fonte

- Mantenha a identidade da fonte e a identidade e tipo de cada registro estáveis. Preserve literalmente IDs textuais válidos. Quando a associação usar inteiros seguros, publique a representação decimal canônica. Formate apenas textos, números exibidos e contagens segundo a preferência regional.
- Separe consulta de raízes, consulta de filhas diretas, busca por correspondências e caminhos, resumo ou resolução de seleção e resolução dos registros correspondentes a uma lista de IDs. A mesma chamada referencia contexto, finalidade, revisão esperada, filtro e ordenação, quando aplicáveis. As páginas usam cursores válidos para a mesma consulta e revisão.
- A busca cobre a fonte autorizada inteira. A projeção distingue correspondências, ancestrais necessários ao caminho e registros selecionados explicitamente, preservados fora do filtro quando permitido. Mostre uma linha por identidade. O ancestral meramente contextual continua navegável para revelar o caminho. A elegibilidade da finalidade determina onde marcar ou executar comandos.
- Resolva seleção geral pelo conjunto elegível da consulta e informe contagens coerentes com esse conjunto. Resolva confirmação pelos IDs exatos na mesma revisão. Verifique cardinalidade, identidades, rótulos exigidos e elegibilidade antes de emitir a seleção. A mesma resolução fornece o conjunto publicado e os dados associados.

## Atualização, falhas e decisão

- Uma nova consulta, fonte, contexto, finalidade ou ciclo de vida invalida operações pendentes do escopo anterior. Considere a transição de volta ao contexto original como nova operação, inclusive numa sequência A → B → A. Cancele quando possível e descarte a resposta mesmo quando a fonte concluir uma chamada já superada. Fechar ou desmontar o controle invalida sua operação pendente.
- Diferencie contrato da fonte inválido, consulta indisponível, revisão incompatível, acesso revogado e seleção inválida. Mantenha os ramos válidos em caso de falha localizada. Em conflito de revisão, bloqueie a confirmação até atualizar. Em revogação de acesso, retire os dados e rascunhos do escopo afetado. Apresente mensagem contextual com nova tentativa explícita, quando permitida.
- Uma resposta parcial, incompatível ou superada preserva o valor publicado anteriormente. A decisão é atômica. Preserve o rótulo de uma referência original inativa somente enquanto sua apresentação continuar autorizada. A condição original permite ler o valor salvo e a elegibilidade atual governa uma nova escolha.

## Critérios de aceitação

1. Busque registros homônimos de ramos ainda fechados. Confira ancestrais autorizados, identidades distintas, seleção explícita e conjunto elegível. Teste paginação de uma ramificação e erro isolado enquanto outra permanece válida.
2. Inicie uma consulta ou confirmação e troque o contexto, incluindo A → B → A. Faça a resposta antiga chegar depois da nova e confira a invalidação. Repita ao fechar a superfície e ao revogar acesso.
3. Simule confirmação com revisão conflitante, ID ausente ou resposta parcial. Confira que somente um conjunto completo e atual publica IDs e os respectivos registros e que a mensagem indica como continuar.
