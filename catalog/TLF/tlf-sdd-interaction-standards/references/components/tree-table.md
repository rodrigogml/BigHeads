# Tabela hierárquica

Use este contrato para `gui.tree-table` quando a relação entre pais e filhas deve permanecer visível durante exploração, consulta ou escolha. Aplique o contrato de [Tabela de dados](data-table.md) para colunas, larguras, ordenação múltipla, navegação e marcação. A fonte e a resolução seguem [Fonte e sessão de hierarquia](hierarchy-session.md).

## Entradas, saídas e apresentação

- Receba a sessão hierárquica, o catálogo de colunas, as identidades marcadas, a finalidade, os estados de interação e nomes acessíveis. Comunique mudanças no cursor e na seleção explícita, preferências de coluna, falhas de seleção e intenções de ativação ou reordenação. Use semântica de grade em árvore com nível, posição, expansão e estado de marcação.
- Use o recuo e o controle estrutural de expansão na primeira coluna de dados visível. O prefixo acompanha ocultação ou mudança na ordem das colunas. A coluna de marcação conserva posição e largura próprias. Um gesto no controle estrutural expande ou recolhe somente o ramo correspondente. A ativação do conteúdo comum da linha segue o contrato da tela.
- Carregue raízes e filhas diretas conforme expansão e visibilidade. Solicite a próxima página de irmãs quando a respectiva faixa se aproxima do limite. Um ramo inicialmente desconhecido pode se revelar vazio. Em falha localizada, apresente tentativa novamente no próprio ramo e preserve as outras faixas, suas marcas e suas âncoras. A virtualização revela a linha ativa e mantém a posição relativa anunciada.
- Busque em toda a árvore autorizada. Mostre o caminho de resultados ainda em ramos fechados e indique correspondências escondidas ao recolher. Diferencie correspondência, ancestral contextual e seleção explícita preservada fora do filtro. A seleção geral opera sobre a consulta elegível inteira e exclui os ancestrais puramente contextuais. Os critérios da tabela ordenam conjuntos de irmãs na fonte.

## Navegação, marcação e ordem entre irmãs

- Separe expansão, cursor, intervalo visual e registros marcados. Marcar um pai afeta somente aquele ID. Recolher um ramo preserva as marcas e move o cursor ocultado ao pai. Em retorno à mesma sessão válida, preserve âncora e cursor por identidade. Em mudança do escopo da sessão, descarte os alvos antigos.
- Preserve setas, `Shift` e `Espaço` da grade. Use `Alt` + seta direita para expandir e `Alt` + seta esquerda para recolher desde a grade, mantendo coluna, foco e marcas. Quando o controle estrutural tem foco, os gestos atuam em sua linha. Direita ou `Enter` expande, esquerda recolhe ou volta ao pai e `Escape` devolve foco à grade. Esses atalhos são físicos no padrão de referência, inclusive em RTL. Respeite teclas já usadas por um campo interno ou por composição. Abra o menu da linha ativa por `Menu`, `Shift+F10` ou gesto contextual aplicável.
- Habilite reordenação manual somente quando for decisão de domínio, entre irmãs completamente carregadas e na consulta atual sem filtro ou ordenação. A intenção inclui item, referência de inserção, pai e revisão esperada. A fonte valida e aplica ou recusa. Uma aplicação preserva a subárvore e informa a nova revisão. Restaure o foco por identidade mesmo quando o consumidor atualizar a fonte logo após o gesto.

## Critérios de aceitação

1. Oculte a primeira coluna de dados, confira que o recuo e a expansão acompanham a próxima e que a largura da coluna de marcação continua fixa. Ordene por mais de um critério e confira a ordem entre irmãs na fonte inteira.
2. Expanda, pagine e recolha um ramo com o cursor dentro dele. Confira que as marcas continuam independentes, que o cursor volta ao pai e que teclado, toque e ponteiro atuam na linha correta. Faça uma página de um ramo falhar enquanto outro continua legível.
3. Busque em ramos fechados e selecione todos com parte do resultado fora da faixa carregada. Compare os IDs elegíveis com a marcação, inclusive diante de ancestral contextual e referência explicitamente preservada.
4. Reordene irmãs numa consulta válida, depois tente com filtro, ordenação, carregamento parcial, destino de outro pai ou acesso revogado. Confira recusa, preservação da árvore e retorno do foco conforme a ação.
