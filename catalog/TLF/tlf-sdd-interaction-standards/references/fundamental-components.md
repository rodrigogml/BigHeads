# Contratos comuns de mensagens e campos

Use os contratos do catálogo v5. Registre apresentação e isolamento de valores em `messages.md`. Em GUI, registre estrutura, estados e edição dos controles em `gui.md`. Quando um tipo de controle ficar fora do escopo, justifique a aplicabilidade conforme os canais e as superfícies do projeto.

## Bidi e isolamento de dados

Defina a direção de cada valor independente, como nome, texto livre, código ou e-mail, ao apresentar o valor dentro de uma frase, célula ou rótulo. Use direção automática quando a orientação do texto for desconhecida. Para dados técnicos de orientação conhecida, declare a direção conforme o tipo. Na web, um elemento de isolamento como `<bdi>` pode realizar esse contrato. Use o equivalente da plataforma em outros canais.

Isole os valores incorporados individualmente. Preserve os caracteres e a identidade do dado para cópia, processamento e exportação. A direção e o idioma do restante da interface seguem suas próprias decisões. Para `messages.mixed-text`, use uma frase ou linha com um nome em escrita distinta, um código ou e-mail e pontuação perto dos valores. Compare a leitura, a cópia e a exportação disponível com os dados originais.

## Estrutura e estados dos campos

Documente os papéis do rótulo, do indicador de obrigatoriedade, da ajuda e do erro. Associe-os ao controle ou grupo correto por meio da semântica da plataforma, inclusive quando o campo for composto. Mantenha o estado inválido e a mensagem de erro ligados ao controle enquanto a condição persistir. Ao corrigir, atualize o feedback e as associações. A gestão de valor e validação segue o contrato do campo e do formulário.

Em somente leitura, mantenha a leitura e a cópia quando pertinentes, preserve o significado do valor selecionado ou marcado e retire os meios de edição sem função. Inclua uma explicação contextual da restrição quando relevante. Declare como os estados editável, indisponível, carregando e somente leitura são apresentados e qual prevalece quando se combinam. Como referência inicial, indisponibilidade e carregamento prevalecem na interação, e um contorno tracejado pode indicar somente leitura se o projeto adotar esse estilo.

Para `gui.field-presentation`, provoque um erro e inspecione o alvo focável, seu nome, descrição, estado inválido e vínculo com a mensagem. Confira a correção. Para `gui.field-states`, compare os estados, incluindo um valor copiável, um campo de seleção e o resultado quando carregamento e somente leitura coincidem, conforme os controles existentes.

## Carregamento e processamento

A partir da v11, registre `gui.loading` em `gui.md`. Para cada operação aplicável, indique quem a inicia, qual região atualiza, onde o indicador aparece, o que pode ser acionado durante a espera e como a interface retoma em caso de êxito, falha ou cancelamento.

| Situação | Posição e alcance do carregamento |
|---|---|
| Conteúdo de tela, painel ou tabela | Dentro do corpo que receberá o conteúdo. Preserve cabeçalho, navegação e regiões independentes. Na tabela, restrinja o indicador ao corpo dos resultados, preservando cabeçalhos, colunas e as dimensões da grade. |
| Ação iniciada por botão ou link, como salvar, aplicar filtros ou atualizar | Dentro do próprio acionador. Desabilite temporariamente a ação, preserve seu tamanho e explique a espera em um tooltip. |
| Operação que exige indisponibilidade de toda a interface | Em uma modal sobre toda a área da aplicação. Bloqueie a interação com o fundo e mantenha o foco na modal durante a espera. |

### Carregamento no corpo

- Reserve a área útil desde a primeira carga. Na atualização, preserve a estrutura, o contexto de rolagem, os rascunhos e o conteúdo anterior ainda válido quando o fluxo permitir. Use um indicador ou sobreposição contido nessa área. Restrinja eventual bloqueio aos elementos que dependem daqueles dados.
- Na busca automática e na paginação sem um acionador visível, indique a espera no corpo dos resultados. Para uma consulta disparada por botão, mantenha o indicador principal no botão e anuncie o corpo como ocupado quando pertinente. Distinga carregamento, resultado vazio e erro.

### Processamento em botão ou link

- Mostre o indicador dentro da caixa existente. O texto visível pode ceder espaço ao indicador. Preserve largura, altura, espaçamento, alinhamento e nome acessível mesmo quando o texto ou o ícone for ocultado. Ao manter indicador e texto juntos, acomode-os no mesmo espaço. A troca de estado mantém as posições dos elementos vizinhos.
- Enquanto a operação estiver em execução, desabilite a ação e bloqueie duplicação por ponteiro, teclado, toque e atalhos como `Ctrl+Enter`. Controles independentes continuam operáveis. Use a indicação de processamento apenas enquanto a operação estiver em curso. Ao concluir ou falhar, restaure o conteúdo do acionador e recalcule a disponibilidade da ação. Para erros corrigíveis de entrada, mantenha o fluxo dos [botões](buttons.md).
- Mantenha uma **dica obrigatória (tooltip)** vinculada ao acionador durante a espera. Informe a causa e o que a pessoa pode esperar, por exemplo, **Aplicar filtros está indisponível enquanto a consulta é processada. Aguarde a conclusão.** A dica deve permanecer alcançável pelos meios de entrada suportados, inclusive por foco onde houver teclado. Use também um estado ou descrição acessível associado à ação para a informação ficar disponível com a dica fechada.
- Na web, se um controle nativamente desabilitado deixar de receber foco ou eventos, use um alvo de dica acessível dentro da mesma caixa, ou mantenha o acionador focável com indisponibilidade semântica e bloqueio real da ativação. Para links de ação, preserve a identificação e bloqueie a navegação durante o processamento. Mostrar a dica nunca executa a ação.

### Bloqueio integral por modal

- Use somente quando a operação exigir indisponibilidade de toda a interface. Cubra a área da aplicação com a modal, mantenha o fundo inerte e preserve a geometria e os dados de fundo. Nomeie a operação, anuncie o estado e restrinja o foco e os atalhos ao contexto ativo.
- Apresente Cancelar e informe seu efeito quando a operação oferecer cancelamento. Ao terminar, encerrar ou falhar, apresente o resultado ou a recuperação no contexto adequado. Retorne o foco ao acionador ainda válido ou ao próximo destino útil quando o contexto tiver mudado.

### Geometria, acessibilidade e verificação

- Reserve o carregamento nos espaços existentes. Indicador, tooltip e modal podem sobrepor sua região sem participar do fluxo que define a posição dos demais elementos. Preserve as dimensões na mesma largura, escala e idioma. Mantenha rótulo acessível para carregamento indeterminado, use percentuais apenas quando houver medição e respeite a preferência por movimento reduzido.
- Compare as dimensões do acionador e as posições dos vizinhos antes, durante e depois, inclusive na menor largura e maior escala previstas. Verifique se a região correta fica ocupada e as independentes seguem disponíveis. No acionador, tente repetir por clique, toque, teclado e atalho e confira a explicação com ponteiro, foco e tecnologia assistiva conforme a plataforma. Exercite sucesso e falha. Se houver modal, confira fundo inerte, restrição e retorno do foco e cancelamento quando aplicável.

## Seletores de idioma e região

Quando existirem, vincule os seletores à fonte de opções publicadas no projeto. Registre a dimensão editada, o código canônico único, o nome apresentado, os metadados de escrita e a disponibilidade. Declare como mostrar e validar uma opção previamente salva que perca disponibilidade. A seleção publica a escolha da dimensão correspondente. A preparação, persistência e aplicação efetiva seguem a política regional da fundação.

Para `gui.regional-selectors`, altere só a região e confira que idioma e fuso seguem as decisões próprias. Exercite uma opção indisponível ou despublicada e verifique apresentação, validação, foco e valor efetivo. Para um projeto com escolhas fixas sem seletor, registre `n/a` com a fonte da decisão.

Use o [contrato de seleção de idioma](components/language-selection.md) para a troca de idioma da interface pelo seletor global.

## Apresentação de mensagens

Defina o contrato entre a origem, a resolução e a apresentação. Quando usarem identidade estável, as origens fornecem chave ou código e parâmetros. Resolva a frase inteira de acordo com a política de idioma. Preserve os parâmetros incorporados como dados e apresente valores como texto, com isolamento por valor quando necessário. Mantenha a possibilidade de texto simples para mensagens que já chegam resolvidas.

A interação define se a mensagem aparece em campo, resumo, diálogo ou outro canal. A apresentação compartilhada aplica o mesmo significado a cada contexto, com as adaptações próprias do canal. Para `messages.presentation`, compare a mesma mensagem em dois locais pertinentes, quando houver, como campo e resumo de validação. Verifique texto, parâmetros, escopo do feedback e vínculo ao alvo nos casos aplicáveis.

Quando a mensagem exigir uma decisão ou ciência antes de prosseguir, aplique o [contrato de diálogos de mensagem](components/message-dialogs.md). Registre em `messages.md` o título, o corpo e os rótulos de ação localizados, incluindo os parâmetros do alvo e da consequência quando incidirem.

Para uma mensagem breve que permite continuar a tarefa, aplique o [contrato de toasts](components/toast-messages.md). Registre em `messages.md` a frase localizada, os parâmetros e o evento que autoriza a emissão.

### Conflitos de integridade

Quando um conflito afetar a pessoa, use o resultado informado pelo serviço para aplicar `messages.failure` e, quando adotada, `messages.outcomes` em cada canal pertinente. Registre em `messages.md` a operação ou o campo afetado, o efeito confirmado e o próximo passo autorizado. Omita detalhes internos, como nomes de restrições e mensagens do banco, e dados do outro registro. Se a própria existência dele for restrita, preserve esse sigilo.

Quando a recusa estiver confirmada e for permitido informar a indisponibilidade do código, a mensagem pode dizer **O item não foi salvo porque esse código está indisponível. Escolha outro código e salve novamente.**

Em falha parcial, indique o que foi concluído e o que precisa de correção. Oriente a repetir apenas a parte que falhou, quando for seguro. Se o resultado for incerto, explique como confirmá-lo antes de repetir a operação.

#### Duplicidade de nomes

Nos campos sujeitos à [unicidade de nomes](../../tlf-sdd-5-planning-plan/references/name-uniqueness.md), siga o escopo e os exemplos de equivalência da especificação. A consulta de disponibilidade, quando autorizada, antecipa uma orientação. Descarte respostas de uma consulta se o nome, o registro ou o escopo mudar. A busca aproximada sugere nomes semelhantes sem bloquear a gravação. Somente o serviço confirma a duplicidade ao gravar. A interface nunca solicita, envia ou exibe a chave técnica de comparação.

Em `messages.md`, vincule o erro estável do serviço ao campo e à orientação permitida por canal. No [formulário](components/form.md#validação-e-submissão), revele o campo, associe o erro de forma acessível e preserve a grafia digitada e os demais dados autorizados para correção. No console ou em uma importação, identifique o argumento ou a linha e o campo afetados quando possível. Após o sucesso, apresente a grafia confirmada pelo serviço.

- Quando a existência do outro registro puder ser comunicada, use uma orientação como **Já existe um item com esse nome nesta categoria. Informe outro nome.**
- Quando a existência for restrita, use a resposta comum às recusas que exigem a mesma correção, como **Não foi possível salvar com esse nome. Escolha outro nome e tente novamente.** Preserve o sigilo também nas sugestões e nas consultas de disponibilidade.

## Entrada e composição de texto

Use o controle nativo de uma ou mais linhas quando atender ao contrato. Declare o comportamento de foco, seleção e colagem. Registre os momentos de mudança do rascunho, validação, formatação, busca e confirmação. Quando o sistema usar máscaras ou formato regional, preserve o rascunho intermediário e só aplique a transformação no momento definido pelo campo.

Durante composição por método de entrada, preserve o texto intermediário, o cursor e a seleção. Use a confirmação da composição antes de iniciar efeitos dependentes do texto. Para `gui.text-input`, exercite edição, colagem e composição, incluindo a confirmação da composição em um formulário. Confira o estado do rascunho, o foco e se a tecla de confirmação do texto preservou o formulário e o momento de submissão definido. Registre `n/a` quando a GUI do projeto for somente de consulta e não oferecer edição de texto.
