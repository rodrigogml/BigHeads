# Abas

Use para alternar painéis relacionados na mesma superfície, como seções de um cadastro. A entrada define a lista ordenada de abas, seus identificadores, rótulos e painel ativo. A mudança deliberada de aba solicita ao consumidor a ativação do painel correspondente. Use o contrato de [botões](../buttons.md) para execução de comandos.

## Painéis e responsividade

- Exija identificadores únicos e estáveis por instância, rótulos acessíveis e um painel ativo reconhecido. Ícones opcionais acompanham os rótulos e seguem a [iconografia](../iconography.md).
- Preserve os painéis montados, seus valores, rascunhos e estado de validação ao alternar. Oculte os demais painéis da apresentação e da navegação. Mantenha independentes os estados de instâncias distintas.
- Mantenha a faixa de abas visível durante a rolagem do conteúdo. O painel pode rolar por conta própria ou delegar a rolagem a um filho como uma [tabela](data-table.md). Defina qual elemento rola em cada painel e reserve o espaçamento no conteúdo, onde ele for necessário.
- Em largura reduzida, mantenha rótulos e alvos numa faixa horizontal rolável. Mostre os acionadores laterais apenas onde houver conteúdo oculto. Clique desloca um trecho. Pressionar continuamente desloca a faixa até soltar, cancelar, perder o foco da janela ou chegar ao limite. Toque e trackpad continuam disponíveis. Deslocar a faixa preserva o painel ativo.

## Foco e ativação

- Use ativação manual como padrão. Setas movem o foco conforme a direção de escrita, Home e End alcançam as extremidades e Enter ou Espaço ativa a aba focada. A faixa apresenta um ponto de entrada na sequência de Tab.
- Exponha nomes, estado selecionado e a relação de cada aba com seu painel pela semântica da plataforma. Revele a aba focada na faixa em LTR e RTL.
- Preserve foco e rascunho em atualizações de idioma. Ao ocultar o painel que contém o foco, devolva-o à aba ativa. Antes de focar um campo inválido oculto, solicite a ativação e aguarde a revelação do painel. Se a aba estiver ausente ou a ativação for recusada, mantenha o foco em um alvo disponível.
- A referência usa painéis fixos e ativação deliberada. Documente separadamente qualquer extensão aprovada, como fechamento, reordenação, indisponibilidade de abas ou mudança da apresentação para outro tipo de navegação.

## Critérios de aceitação

- Alterne abas com teclado e ponteiro depois de editar e invalidar um campo. Confira foco, valor, mensagem e revelação pelo [formulário](form.md).
- Abra duas instâncias. Verifique isolamento de rótulos, foco e rascunhos e a preservação do estado ao trocar o idioma.
- Confira largura reduzida, navegação pelo teclado, rolagem da faixa sem trocar a aba e ausência de rolagem duplicada num painel com viewport próprio.
