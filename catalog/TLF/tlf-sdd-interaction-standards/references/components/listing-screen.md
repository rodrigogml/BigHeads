# Tela de listagem

Adote `gui.listing-screen` por superfície quando o projeto precisar de um padrão para consultas operacionais recorrentes que combinem resultados, seleção e comandos sobre registros. A listagem pode ocupar uma página ou a área útil de uma janela. Uma lista simples pode seguir os contratos dos componentes que usa, com `n/a` justificado para este modelo em `gui.md`. Registre posição, regiões e variantes visuais na ficha de [layout](layouts.md#telas-e-janelas).

## Consulta, resultados e seleção

- Declare o contexto autorizado, os critérios fixos, a modalidade de busca, a ordenação e a forma de carregar resultados. Alinhe linhas, totais, paginação e alcance da seleção à mesma consulta aplicada. Enquanto uma nova busca estiver em curso, identifique a consulta a que pertencem os resultados visíveis. Distinga carregamento, ausência de registros, ausência de correspondências e falha. Em erro, informe a próxima ação e preserve os resultados anteriores ainda autorizados quando aplicável. [Busca e filtros](filter.md) · [Tabela de dados](data-table.md) · [Carregamento e processamento](../fundamental-components.md#carregamento-e-processamento)
- Escolha marcação simples, múltipla ou dispensada conforme os comandos. Diferencie a linha em foco, o conjunto marcado e o item em detalhes pela identidade dos registros. Retire da exibição e das marcas os registros que deixarem o contexto autorizado. Se houver seleção em lote, declare se o alcance é a página, a consulta elegível inteira ou outro conjunto explícito. Informe quantos serão afetados e quantos estão fora da exibição, quando houver. Combine as ferramentas abaixo conforme a tarefa.

| Ferramenta | Comportamento |
|---|---|
| **Manter seleção** | Conserva as marcas elegíveis por identidade ao mudar página ou consulta, conforme a política do projeto. |
| **Exibir selecionados** | Restringe a exibição aos registros marcados no recorte aplicável. A marcação permanece registrada. |
| **Incluir selecionados fora do filtro** | Acrescenta à exibição os marcados que ficaram fora dos critérios editáveis, respeitando o contexto, a autorização e os critérios fixos. Identifique essa inclusão e seu efeito nas contagens e nos comandos. |
| **Limpar seleção** | Remove as marcas no alcance anunciado. Diferencie a limpeza global de desmarcar o conjunto da consulta ou página. |

## Comandos, confirmação e resultado

- Declare o alvo, a cardinalidade e a disponibilidade de cada ação. A barra usa o conjunto marcado para operações sobre seleção. O comando direto usa a identidade da linha que o originou e preserva as demais marcas. A inserção em geral dispensa marcação. Consultar, duplicar e alterar geralmente operam sobre um registro. Ações em lote operam sobre um ou mais registros conforme o domínio. Preserve as regras de elegibilidade e os efeitos do comando entre barra, menu e atalhos. Quando uma seleção estiver inválida, explique a condição e como corrigir. [Barra de ações](action-composition.md#barra-de-ações) · [Botões](../buttons.md) · [Menu contextual](context-menu.md)
- Antes de pedir confirmação, associe a intenção ao comando, aos IDs, ao contexto autorizado e à revisão relevante da seleção e dos registros. Ao efetivar a operação, revalide esse conjunto, a elegibilidade, as versões e a autorização atual. Invalide a intenção se uma condição relevante mudar enquanto a confirmação estiver aberta. Trocar IDs mantendo a quantidade, ou alterar e restaurar a seleção, invalida a confirmação original. Apresente os alvos atuais para uma nova decisão quando a pessoa retomar a operação. Cancelar preserva a seleção que continuar válida. [Diálogos de mensagem](message-dialogs.md#confirmação-cancelamento-e-processamento)
- A feature executa a operação com os alvos validados e fornece o resultado. Evite ativação duplicada enquanto o comando estiver em processamento. Declare se um lote é integral ou pode ter sucesso parcial. Atualize resultados, totais e marcas com os efeitos confirmados. Em falha parcial, comunique quais alvos exigem providência e qual é o próximo passo. Em resultado incerto, verifique o estado antes de oferecer nova tentativa. Se a listagem servir à escolha de um campo, siga as ações de confirmar e cancelar do [Picker](picker.md#confirmação-cancelamento-e-retorno).

### Duplo clique na linha

A partir da v18, um duplo clique no conteúdo da linha executa **Alterar** para o registro clicado quando a ação estiver disponível. Quando **Alterar** estiver indisponível, execute **Consultar** se a ação estiver disponível para aquele registro. Se nenhuma estiver disponível, mantenha a pessoa na listagem. Resolva a disponibilidade pela identidade, pelo estado e pelas permissões vigentes do registro. Preserve as marcações existentes e os comandos próprios dos controles dentro da linha. Ofereça acesso às ações por teclado pelo menu ou por um comando equivalente.

Se a ação abrir uma [Tela de Cadastro](registration-screen.md) adotada pelo projeto, encaminhe a identidade do registro e o modo correspondente. Use o contexto da listagem para o retorno.

## Detalhes, adaptação e retorno

- Quando houver detalhes, associe-os ao ID que originou a consulta e mantenha essa identidade ao paginar, ordenar ou mudar a disposição da tela, conforme a tarefa e a autorização. Em espaço reduzido, a ficha pode prever regiões empilhadas ou navegação entre lista e detalhe. Preserve nomes acessíveis e acesso à busca, aos comandos e à seleção em cada variante. Se houver divisão redimensionável entre painéis, indique como operá-la por teclado.
- Declare, para cada superfície, os componentes usados, a forma de abrir detalhes, os pontos de adaptação, as ações e permissões do domínio e o comportamento em operações parciais. Ao retornar à lista, restaure critérios, página, posição, foco e marcas ainda aplicáveis conforme a jornada. Se o alvo original já não existir ou perder elegibilidade, leve o foco a um destino útil previsto para a lista.

Quando a superfície adotar [Gestão de Cadastros](registration-management.md), vincule seus destinos de consulta, edição e retorno ao contrato da jornada do projeto.

## Verificação

Registre cada comportamento aplicável em **Capacidades** com um cenário, o resultado esperado e a evidência correspondente.

1. Aplique um filtro que altera páginas e totais. Exercite as ferramentas de seleção adotadas, incluindo uma marca que saiu do filtro e um registro que perdeu autorização. Confira as contagens, os alvos de uma ação em lote e o alcance de limpar. Simule uma falha de consulta e verifique a indicação do estado dos resultados preservados.
2. Marque um registro e acione o menu de outro. Confira que a ação direta recebe só a identidade da linha e que a barra continua usando o conjunto marcado. Repita com o acionamento por teclado. Em uma seleção insuficiente ou excessiva, confira a explicação e o caminho de correção.
3. Abra uma confirmação para um conjunto de registros e troque um ID preservando a quantidade. Repita alterando e restaurando as marcas, mudando a versão de um registro ou revogando uma permissão. Confira se a intenção anterior é invalidada e se apenas uma nova ação explícita sobre alvos válidos pode prosseguir.
4. Exercite cancelamento, tentativa de repetir durante o processamento e resultado parcial ou incerto, conforme a política. Confira atualização coerente de resultados, totais e marcas, preservação da seleção ao cancelar e indicação da próxima ação nos casos de falha.
5. Abra detalhes em largura ampla e reduzida. Confira a identidade exibida, o acesso por teclado e a recuperação dos critérios, da página, da rolagem e do foco no retorno. Repita com o registro removido para conferir o destino alternativo do foco.
6. Com outra linha marcada, dê duplo clique no registro quando ambas as ações estiverem disponíveis, quando só **Consultar** estiver disponível e quando nenhuma estiver. Confira que o primeiro caso abre **Alterar**, o segundo abre **Consultar** e o terceiro preserva a listagem. Confira o ID enviado, as marcas preservadas e a disponibilidade dos mesmos comandos por teclado. Repita sobre um controle com ação própria na linha.
