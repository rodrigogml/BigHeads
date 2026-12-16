# Componentes básicos da GUI

Use este contrato a partir do catálogo v7. Em `gui.md`, registre os componentes existentes ou previstos com a fonte de design, o comportamento efetivo e a verificação. Para um componente fora do escopo da GUI, justifique `n/a`. Para componentes aplicáveis, vincule os contratos comuns de [campos](fundamental-components.md) e [botões](buttons.md) conforme o controle.

## Tooltip e entrada de tags

- **Tooltip (`gui.tooltip`).** Use texto curto e complementar. O controle conserva nome e identificação essenciais por conta própria, e erros ou instruções de correção ficam disponíveis na própria interação. Registre gatilhos, disponibilidade e fechamento para os modos de interação suportados. Quando houver toque longo para ler a dica, a soltura preserva o comando para um acionamento deliberado. Verifique com a dica fechada e teste a sequência completa nos dispositivos pertinentes.
- **Entrada de tags (`gui.tag-input`).** Defina separadores ou confirmação, duplicatas, entrada parcial, ordenação e quais dados a cópia usa. Distinga o rótulo exibido do valor de cópia. Para arraste, declare o efeito na origem e no destino, como reordenar no mesmo campo ou copiar entre campos. Teste digitação, colagem, remoção e transferência conforme o contrato.

## Controles de escolha

- **Checkbox (`gui.checkbox`).** Use para escolhas independentes ou múltiplas. Em seleção em massa, declare o conjunto abrangido e o efeito da ativação em cada estado. Derive o indeterminado do conjunto parcialmente marcado. Confira a transição entre nenhum, alguns e todos e o anúncio do estado.
- **Switch (`gui.switch`).** Use um rótulo estável para uma configuração ligada ou desligada. Defina se a mudança vale imediatamente ou depende de confirmação. Se houver gravação assíncrona, o padrão é mostrar a solicitação pendente mantendo o estado confirmado até o resultado. Verifique processamento, aceitação e recusa.
- **Radio (`gui.radio`).** Use para escolher uma única opção de um grupo visível. Declare obrigatoriedade, início vazio, limpeza e opções indisponíveis. Confira nome do grupo, foco, navegação por teclado e exclusividade.
- **Select (`gui.select`).** Use valores canônicos estáveis e rótulos próprios. Vincule a fonte das opções e declare o que acontece quando a escolha está vazia, indisponível ou deixa de existir depois de salva. Confira validação na edição e a representação legível e copiável em somente leitura, inclusive para um valor salvo fora da lista atual.

## Tabelas e abas

- **Tabela (`gui.data-table`).** Em tabelas interativas, registre separadamente o cursor de navegação, a seleção visual e a marcação usada por comandos. Nomeie o escopo de **Selecionar tudo** e faça a operação corresponder à página, aos itens carregados ou à consulta inteira conforme a decisão. Declare o tratamento de marcações fora do filtro. Use a identidade da linha ao alterar a ordenação, filtrar ou voltar de uma edição. Audite uma consulta com linhas além da página e compare o alcance anunciado com o conjunto efetivo.
- **Abas (`gui.tabs`).** Declare a política de foco e ativação e use identidades estáveis para as abas. Preserve rascunhos e validações ao alternar painéis. Revele o painel de um campo com erro antes de mover o foco. Verifique o caminho de teclado, o retorno ao rascunho e o acesso a rótulos e alvos em largura reduzida.

## Campo de texto

Para `gui.text-input`, complete o contrato comum de entrada por tipo de campo. Registre teclado, entrada de uma ou várias linhas conforme o tipo, máscara ou formatação, valor canônico, vazio e momento de validação. Reutilize os contratos regionais da fundação quando aplicáveis. Preserve o rascunho, o cursor e a seleção durante composição por método de entrada. Relacione cada erro externo à identidade do campo e limpe o estado de validação preservando o valor. Teste entrada parcial, colagem, composição, erro externo e a limpeza do erro.
