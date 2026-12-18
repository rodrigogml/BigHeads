# Interface responsiva

Use `gui.responsive` para definir e auditar a adaptação por superfície gráfica. Registre em `gui.md` as dimensões mínimas, orientações e métodos de entrada suportados e as condições que mudam a disposição ou o acesso às tarefas. Trate web, desktop e aplicativos nativos conforme as capacidades de cada superfície. Em uma superfície de tamanho fixo, registre a área prevista e os métodos de entrada disponíveis.

Na matriz de `gui.md`, associe cada condição à área útil, à adaptação de navegação, conteúdo e ações, à preservação de estado e à evidência esperada. Use a [ficha de layout](components/layouts.md#contrato-de-montagem) para as variantes compartilhadas e a especificação da interação para adaptações próprias. O projeto escolhe pontos de transição, disposição, navegação, modos de ocupação e formas de entrada conforme as tarefas e os componentes compartilhados.

## Área útil, navegação e estado

- Use a largura e a altura disponíveis na área que hospeda a tarefa. Considere orientação, zoom, escala de texto, áreas seguras e regiões ocupadas por barras e controles. Identifique a região responsável pela rolagem e mantenha leitura, foco e acesso aos controles quando o conteúdo exceder o espaço.
- Preserve a ordem de leitura e a coerência da navegação por teclado ao reorganizar regiões. Em uma mudança de condição, preserve rascunhos, filtros, seleção, posição e operações em andamento conforme a tarefa. Mantenha o foco no mesmo alvo quando continuar disponível. Se o alvo sair da composição, encaminhe o foco ao equivalente ou a um destino útil previsto.
- Preserve o acesso à ação principal e aos controles essenciais. Quando agrupar ações secundárias, mantenha seus nomes, estados, permissões, efeitos e alcance por teclado. Mova grupos de controles associados juntos. Use os contratos de [composição de ações](components/action-composition.md) e [atalhos](visual-guidelines.md#atalhos-de-teclado).
- Declare os métodos de entrada por superfície independentemente da faixa de tamanho. Onde houver toque ou teclado, ofereça caminhos explícitos para as ações que também usam hover, arraste ou duplo clique. Defina os alvos de toque separadamente da dimensão visual dos ícones.

## Sobreposições, tabelas e formulários

- Ao trocar a apresentação de uma sobreposição, preserve a tarefa e seus dados. Registre como um painel ou diálogo em uso se comporta ao mudar de condição. Aplique as regras de foco, fechamento, bloqueio do fundo e retorno de foco conforme a apresentação escolhida. Consulte [diálogos de mensagem](components/message-dialogs.md#foco-teclado-e-fila).
- Em tabelas, preserve a relação entre rótulos e valores, a identificação e a seleção dos registros e o acesso a ordenação e ações. Use rolagem localizada quando a tarefa exigir comparação espacial entre colunas. Se o projeto adotar outra apresentação, documente como acessar os mesmos dados e comandos relevantes. Consulte a [Tabela de dados](components/data-table.md).
- Ao reorganizar grupos de um formulário, preserve valores, estados, rótulos, ajudas e erros associados a seus campos. Para um erro em região oculta, revele a região e torne o alvo alcançável antes de mover o foco. Aplique o [contrato de Formulário](components/form.md#validação-e-submissão).

## Teclado virtual

Em celulares e tablets, toda tela de preenchimento, diálogo ou prompt com entrada de texto deve se ajustar à área útil restante quando o teclado virtual abrir. Recalcule a disposição quando ele abrir, fechar ou mudar de tamanho e considere barras fixas e áreas seguras. Use o espaço realmente visível e livre para posicionar os controles.

- Mantenha o campo em foco visível e editável, com o cursor acessível em textos longos. Mantenha seu rótulo, ajuda e erro alcançáveis. Preserve foco, texto, posição do cursor e seleção durante o ajuste de área.
- Quando o conteúdo exceder a área útil, permita rolar com o teclado aberto. A pessoa deve poder alcançar e tocar outro campo diretamente, corrigir um erro e acessar os comandos de confirmação e saída com o teclado aberto. O ajuste de área deve funcionar mantendo o foco no campo e o teclado disponível durante a edição.
- Declare qual região rola e como o espaço de cabeçalhos e comandos entra no cálculo. Um diálogo pode rolar o corpo enquanto cabeçalho e comandos ocupam regiões próprias. Em altura muito reduzida, permita rolar a composição inteira quando necessário para alcançar todos os controles.

## Verificação

- Exercite as condições declaradas em `gui.md` e compare os dois lados dos pontos de transição. Inclua mudança de condição com menu ou diálogo aberto e com rascunho em edição. Confira alcance dos comandos, foco e rolagem, estado dos painéis e preservação dos dados. Combine orientação, zoom, textos longos, áreas seguras e métodos de entrada quando se aplicarem.
- Para cada tipo de interação aplicável, como tela, diálogo ou prompt, escolha um fluxo de entrada de texto representativo. Abra o teclado virtual na plataforma móvel e foque um campo próximo à borda inferior. Com o teclado aberto, role até outro campo e toque nele. Quando houver validação, revele um erro fora da área visível e confira o foco. Alcance os comandos e feche o teclado, verificando a preservação dos valores. Exercite uma mudança de altura útil com o teclado aberto quando suportada. Use dispositivo ou ambiente que reproduza a área ocupada pelo teclado da plataforma e registre a plataforma e a condição observadas.
- Registre o cenário, o resultado esperado e a evidência por superfície. Identifique o comportamento confirmado, o planejado e o que permanece sem verificação. Uma simulação que só reduz a largura fornece evidência para a adaptação por largura. A cobertura de teclado virtual depende da execução do cenário com o teclado aberto.
