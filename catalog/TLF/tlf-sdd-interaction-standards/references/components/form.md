# Formulário

Use quando um conjunto de campos deve ser validado e confirmado em conjunto. O formulário recebe controles registrados por nome estável, valores, estado de participação, validadores locais e de grupo e mensagens externas. Após validação, entrega ao consumidor uma solicitação de submissão ou os problemas encontrados com seus alvos. O módulo controla domínio, persistência e descarte de rascunho.

## Registro e estados

- Exija nome único para cada campo montado. Use a identidade pública do campo para relacionar valores, mensagens e foco. Ao desmontar um campo, retire-o do registro. Um campo oculto apenas pela apresentação pode continuar participando, como em [abas](tabs.md).
- Valide somente campos participantes. Em regra, desabilitado, carregando ou excluído da operação fica fora. Somente leitura preserva participação e acesso ao valor. Aplique o [contrato de estados](../fundamental-components.md) e documente os casos em que um campo visível fica fora do envio.
- Em celulares e tablets com entrada de texto, aplique o [contrato de teclado virtual](../responsive-interface.md#teclado-virtual) no formulário em página, janela ou diálogo. Defina a região rolável e como revelar o campo em foco, seu erro e os demais campos e comandos com o teclado aberto.

## Validação e submissão

- Valide os campos e aguarde a consolidação dos valores normalizados antes das regras de grupo e da submissão. Durante composição por método de entrada, preserve o rascunho e exija uma solicitação válida após o fim da composição.
- Associe erros locais, externos e de grupo ao controle ou ao resumo global. Adapte erros de serviço pelo nome estável do campo. Mensagens sem campo conhecido continuam acessíveis no resumo. Confira o [alvo e a validade da resposta](../error-messages.md#alvo-e-validade-da-resposta) antes de substituir o lote de erros, inclusive em coleções reordenadas. Ao limpar a validação, preserve valores.
- Mostre problemas no campo e, conforme o fluxo, em um resumo ou [diálogo de validação](message-dialogs.md). Ao escolher um item com alvo, revele o contêiner, aguarde a atualização e foque o controle que ainda corresponde à solicitação atual. Preserve a correção e a orientação de [mensagens](../fundamental-components.md#apresentação-de-mensagens).
- Solicite submissão por botão, ativação de botão focado ou comando explícito. Uma execução em andamento bloqueia submissão concorrente. Preserve a validade do contexto até entregar a solicitação. O servidor continua responsável por revalidar domínio, integridade e permissões.
- Por padrão, Enter em campo simples preserva edição. Habilite submissão por Enter em campo simples somente para busca ou aplicação explícita de filtros. Textarea e composição conservam suas teclas, e seletores e comboboxes conservam as teclas de escolha. Checkbox, switch e rádio operam por Espaço, sem acionar o formulário pai. O atalho primário segue [botões](../buttons.md) e percorre a mesma validação do comando visível.

## Formulário embutido

Use para uma proposta de rascunho com validação própria dentro de outra superfície. Na web, mantenha um único formulário HTML no contexto pai e uma região de validação independente para a composição embutida. Confirme o rascunho apenas por comando explícito. O consumidor decide quando incorporar, salvar ou descartar a proposta e controla o estado da janela.

## Controle de formulário

Use para uma ação visual que representa um valor validável, como escolher uma imagem ou método de entrega. Registre um nome único, rótulo, ajuda quando aplicável, estado de participação e valor observado. Ligue o alvo focável à identificação, à descrição e ao estado inválido. Uma alteração do valor limpa os erros locais e externos da escolha anterior. O comando emite a intenção e o consumidor atualiza o valor. As regras de validação são livres de efeitos colaterais.

## Critérios de aceitação

- Exercite um campo inválido, um erro de grupo e um erro externo, incluindo um com alvo oculto e outro sem alvo. Confira apresentação, navegação, atualização da mensagem e valores preservados ao limpar a validação.
- Compare Enter em cadastro e busca, ativação explícita do botão, atalho primário e composição. Verifique uma única submissão válida com os valores canônicos.
- Valide um rascunho embutido e confirme apenas a ação filha. Teste a mudança de uma escolha por controle composto, vínculo acessível do erro e participação quando campos são ocultados, bloqueados ou desmontados.
