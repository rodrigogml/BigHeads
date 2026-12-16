# Menu contextual

Use para expor comandos diretos sobre um alvo identificado, como uma linha ou coluna. A tela fornece a identidade do alvo, as ações permitidas, o ponto de ancoragem, o elemento proprietário do foco e os nomes localizados. O menu apresenta as ações do mesmo catálogo de [botões](../buttons.md), incluindo o destaque semântico de perigo nos temas adotados.

## Alvo e apresentação

- Reúna apenas comandos disponíveis para o alvo atual. A escolha de uma ação emite a intenção para aquele alvo. O consumidor valida disponibilidade e permissão no momento da execução.
- Use semântica de menu e itens de comando. Informe um nome acessível para o conjunto. Quando faltarem pistas visuais, como em um cabeçalho truncado, inclua o nome completo do alvo no cabeçalho do menu. O cabeçalho é informativo.
- Ancore o menu no ponto do gesto ou no controle ativo. Mantenha-o dentro da área visível, ajustando posição e rolagem conforme o espaço, inclusive após mudanças de tamanho.
- Para controles flutuantes que selecionam valores ou apresentam uma estrutura hierárquica, aplique o contrato específico de interação, como [ComboBox](combobox.md) ou [ComboBox hierárquico](tree-combobox.md).

## Teclado, fechamento e foco

- Ofereça abertura pelo gesto contextual e pelas teclas Menu e Shift+F10 onde disponíveis. Em uma tabela, use a célula ativa como âncora visual e o grid como referência para restaurar foco. Uma abertura contextual apresenta um único menu.
- Mova o foco ao primeiro item disponível. Use setas para percorrer os itens e Home e End para alcançar os extremos.
- Feche ao selecionar, pressionar Escape ou clicar fora. Escape devolve o foco ao elemento proprietário. No grid, preserve a célula ativa. Clique fora mantém o destino natural do foco. A escolha encaminha o foco de acordo com a ação executada, como abrir um diálogo.

## Critérios de aceitação

- Abra o menu por ponteiro e teclado para um mesmo alvo. Confira comandos, rótulos, anúncio da identidade e destaque de perigo.
- Abra perto dos limites da viewport e com espaço reduzido. Confira alcance dos comandos, rolagem e ausência de concorrência com o menu nativo.
- Compare Escape, clique fora e escolha de ação. Num grid, confira que as setas retomam a navegação na célula anterior após Escape.
