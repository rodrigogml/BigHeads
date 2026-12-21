# Backlog após uma revisão funcional

Use esta referência ao encontrar uma mudança de requisito ou uma exclusão de tarefa no backlog. O Create Tasks mantém a estrutura. O Execute Task continua limitado ao item solicitado e às atualizações permitidas pela curadoria. Analyze e Review Task consultam o backlog em leitura.

## Identificar o trabalho vigente

1. Compare a finalidade e os critérios de cada item afetado com a spec vigente, inclusive os aceites. Em um backlog independente, use a fonte que define o escopo. Siga os vínculos de `Ref:`, as dependências e os sucessores indicados nas fontes. Diferencie uma referência de origem de uma obrigação atual.
2. Confira `Escopo Excluído`. Uma linha que identifica em `Item` uma tarefa `N.M` cancelada ou substituída abrange todas as suas subtarefas. A exclusão de `N.M.K` alcança só essa subtarefa. Use o ID exato no próprio backlog. Citar um ID na justificativa ou excluir apenas um requisito não cancela toda tarefa relacionada.
3. Preserve as definições originais dos itens retirados, com IDs, marcas e evidências. Esses itens ficam fora da execução, dos bloqueios, da cobertura e das recomendações vigentes. Se uma dependência ainda apontar para um deles, confira qual obrigação permanece e se há sucessor que a satisfaça. Relate o conflito se a resposta faltar.
4. Para o trabalho que permanece, identifique que parte a evidência comprova nas condições atuais e o que falta demonstrar. Um resultado anterior pode comprovar só um dos sucessores. Uma exclusão de escopo também pode exigir trabalho novo, como retirar uma funcionalidade já entregue, quando a regra vigente assim determinar.

Uma entrega concluída continua no progresso atual na medida em que o resultado ainda seja exigido. Por exemplo, se o CSV continua obrigatório e ganha um filtro, mantenha a geração do arquivo e vincule o complemento do filtro. Se a única entrega de um item era ordenar por data e essa ordem foi integralmente substituída pela ordem por valor, o item anterior fica apenas no histórico. Registre essa substituição em `Escopo Excluído` ao revisar a estrutura. A existência de um complemento por si só não decide se o item de origem continua vigente.

## Atualizar a estrutura com Create Tasks

| Situação encontrada | Alteração no recorte autorizado |
|---|---|
| Pendente ou bloqueada com a mesma finalidade | Ajuste o critério, a verificação e as dependências no ID existente. Preserve a marca e registre em `Ref:` a origem e a alteração relevante. Indique qualquer bloqueio a reavaliar. |
| Em andamento | Confronte a execução parcial com o novo critério. Mantenha as partes aproveitáveis e suas evidências. Delimite o que resta no próprio item ou separe o trabalho novo quando exigir outra entrega. |
| Concluída | Preserve a entrega e sua marca. Se faltar implementação ou prova, vincule a ela por `Ref:` um complemento pendente com ID próprio, restrito ao que falta. Quando a tarefa inteira já estiver concluída, use outra tarefa para o complemento. Se tudo continuar comprovado, evite criar trabalho. |
| Cancelada ou substituída | Registre a retirada em `Escopo Excluído`, com ID, motivo, fonte da revisão e sucessores quando existirem. Para retirada parcial, selecione apenas as subtarefas atingidas. Se nenhuma permanecer, registre a exclusão da tarefa inteira. |
| Inclusão, divisão ou consolidação | Relacione origens e destinos em `Ref:`. Reaproveite itens de mesma finalidade. Dê IDs livres a entregas novas e represente cada obrigação compartilhada uma única vez. |

Uma tarefa com subtarefas em estados diferentes exige a comparação de cada uma. Reserve todo ID já usado, inclusive em uma retirada. Mantenha as quatro marcas do backlog. Preserve o estado registrado ao atualizar a estrutura, sem reabertura automática ou conclusão fictícia.

Na tabela existente de `Escopo Excluído`, uma substituição pode ser registrada assim.

| Item | Descrição | Motivo |
|---|---|---|
| 2.1.3 | Substituída por 2.1.5 | Revisão 3 da spec, FR-004 passou a exigir exportação por unidade |

Confira a matriz, o escopo coberto e a cobertura de interfaces só com os vínculos vigentes. Mantenha os totais estruturais do `Resumo Quantitativo` e das saídas compatíveis com os itens registrados. Havendo retiradas, discrimine no resumo os itens históricos e os totais vigentes por nível. Calcule a situação atual do pai apenas pelas subtarefas vigentes e pelas verificações exigidas. Uma tarefa sem trabalho vigente por retirada fica fora do progresso atual.

Antes de acrescentar um item, vínculo ou nota, procure a mesma decisão pelo critério, pela revisão disponível e pelos IDs de origem e destino. Se já estiver representada, preserve o registro. Em caso de divergência material, exponha o ponto para decisão antes de mudar o escopo.
