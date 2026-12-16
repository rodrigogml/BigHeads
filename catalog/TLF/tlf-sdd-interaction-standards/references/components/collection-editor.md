# Editor de coleção

Use quando uma coleção pertencer ao rascunho do formulário pai e a pessoa selecionar um item por vez para editar em outra região, janela ou diálogo. A composição inclui uma [tabela de dados](data-table.md) de uma coluna de resumo e a [faixa de comandos associados](action-composition.md). Use o [repetidor](repeater.md) para editar os campos de vários itens diretamente na coleção.

## Dados e apresentação

- Receba a coleção e a seleção controladas pelo consumidor. Cada item precisa de identidade estável e resumo para a coluna e para o nome acessível de seleção. A região e a tabela têm um nome acessível localizado. Se o item selecionado sair da coleção, solicite limpar a seleção. O consumidor posiciona seu editor e aplica a alteração.
- Use moldura arredondada, marcação simples e estado vazio localizado. A tabela controla o cursor, o foco e sua própria área de rolagem. A faixa de comandos fica abaixo dela. O formulário consumidor controla o espaçamento e a posição do editor e reorganiza o conjunto conforme a largura disponível.
- No modo comum, **Adicionar** e **Remover** dividem a largura. Ordenar pelo resumo altera somente a projeção em memória. No modo de ordem funcional, a sequência recebida é a exibida e o resumo conserva a ordem definida no rascunho. A faixa mostra **Adicionar**, **Subir**, **Descer** e **Remover** nessa ordem. Subir e Descer são comandos de ícone com nome acessível. Adicionar e Remover repartem o restante da largura e usam rótulos compactos em espaços estreitos. Ao trocar de modo, descarte a ordenação visual transitória.

## Operações

- Adicionar solicita um novo item. Depois de incluir, o consumidor seleciona o item e pode focar o primeiro campo do editor. Remover valida a seleção, usa a confirmação padrão e comunica a identidade escolhida somente após confirmação. Depois de retirar o item, o consumidor leva o foco à linha lógica ou a Adicionar. Dados, identidade nova, dependências e persistência pertencem ao formulário e ao domínio.
- No modo de ordem funcional, Subir, Descer e arrastar realizam a mesma operação. Depois de retirar a posição anterior, solicite inserir o item antes de uma identidade de destino ou no final. O consumidor aplica a ordem preservando objetos e identidades. Um gesto sem efeito, cancelado com `Escape` ou com item ou destino já indisponível preserva a ordem. Arraste aceita somente itens da própria coleção e apresenta o ponto de inserção.
- Mantenha os comandos acionáveis e explique impedimentos como ausência de seleção ou tentativa de mover além do início ou fim. Preserve a seleção por identidade após mover. Ao recuperar o foco, confira se a seleção e a ordem ainda correspondem à solicitação e se a pessoa continua interagindo com a coleção.

## Verificação

- Compare a sequência de IDs antes e depois de ordenar pelo resumo e de alternar o modo. Confirme que ordenar a apresentação preserva o rascunho e que mover altera a sequência recebida após aceite do consumidor.
- Verifique inclusão com foco no editor, remoção cancelada e confirmada, impedimento explicado, arraste cancelado, ação no início e no fim da lista e equivalência entre arraste e comandos por teclado e toque. Simule atualização assíncrona e confirme que o foco de um editor já em uso é preservado.
- Registre o modo adotado, os controles verificados, a fonte da ordem funcional e os pontos de evidência por superfície.
