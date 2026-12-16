# Contratos comuns de mensagens e campos

Use os contratos do catálogo v5. Registre apresentação e isolamento de valores em `messages.md`. Em GUI, registre estrutura, estados e edição dos controles em `gui.md`. Quando um tipo de controle ficar fora do escopo, justifique a aplicabilidade conforme os canais e as superfícies do projeto.

## Bidi e isolamento de dados

Defina a direção de cada valor independente, como nome, texto livre, código ou e-mail, ao apresentar o valor dentro de uma frase, célula ou rótulo. Use direção automática quando a orientação do texto for desconhecida. Para dados técnicos de orientação conhecida, declare a direção conforme o tipo. Na web, um elemento de isolamento como `<bdi>` pode realizar esse contrato. Use o equivalente da plataforma em outros canais.

Isole os valores incorporados individualmente. Preserve os caracteres e a identidade do dado para cópia, processamento e exportação. A direção e o idioma do restante da interface seguem suas próprias decisões. Para `messages.mixed-text`, use uma frase ou linha com um nome em escrita distinta, um código ou e-mail e pontuação perto dos valores. Compare a leitura, a cópia e a exportação disponível com os dados originais.

## Estrutura e estados dos campos

Documente os papéis do rótulo, do indicador de obrigatoriedade, da ajuda e do erro. Associe-os ao controle ou grupo correto por meio da semântica da plataforma, inclusive quando o campo for composto. Mantenha o estado inválido e a mensagem de erro ligados ao controle enquanto a condição persistir. Ao corrigir, atualize o feedback e as associações. A gestão de valor e validação segue o contrato do campo e do formulário.

Em somente leitura, mantenha a leitura e a cópia quando pertinentes, preserve o significado do valor selecionado ou marcado e retire os meios de edição sem função. Inclua uma explicação contextual da restrição quando relevante. Declare como os estados editável, indisponível, carregando e somente leitura são apresentados e qual prevalece quando se combinam. Como referência inicial, indisponibilidade e carregamento prevalecem na interação, e um contorno tracejado pode indicar somente leitura se o projeto adotar esse estilo.

Para `gui.field-presentation`, provoque um erro e inspecione o alvo focável, seu nome, descrição, estado inválido e vínculo com a mensagem. Confira a correção. Para `gui.field-states`, compare os estados, incluindo um valor copiável, um campo de seleção e o resultado quando carregamento e somente leitura coincidem, conforme os controles existentes.

## Seletores de idioma e região

Quando existirem, vincule os seletores à fonte de opções publicadas no projeto. Registre a dimensão editada, o código canônico único, o nome apresentado, os metadados de escrita e a disponibilidade. Declare como mostrar e validar uma opção previamente salva que perca disponibilidade. A seleção publica a escolha da dimensão correspondente. A preparação, persistência e aplicação efetiva seguem a política regional da fundação.

Para `gui.regional-selectors`, altere só a região e confira que idioma e fuso seguem as decisões próprias. Exercite uma opção indisponível ou despublicada e verifique apresentação, validação, foco e valor efetivo. Para um projeto com escolhas fixas sem seletor, registre `n/a` com a fonte da decisão.

## Apresentação de mensagens

Defina o contrato entre a origem, a resolução e a apresentação. Quando usarem identidade estável, as origens fornecem chave ou código e parâmetros. Resolva a frase inteira de acordo com a política de idioma. Preserve os parâmetros incorporados como dados e apresente valores como texto, com isolamento por valor quando necessário. Mantenha a possibilidade de texto simples para mensagens que já chegam resolvidas.

A interação define se a mensagem aparece em campo, resumo, diálogo ou outro canal. A apresentação compartilhada aplica o mesmo significado a cada contexto, com as adaptações próprias do canal. Para `messages.presentation`, compare a mesma mensagem em dois locais pertinentes, quando houver, como campo e resumo de validação. Verifique texto, parâmetros, escopo do feedback e vínculo ao alvo nos casos aplicáveis.

## Entrada e composição de texto

Use o controle nativo de uma ou mais linhas quando atender ao contrato. Declare o comportamento de foco, seleção e colagem. Registre os momentos de mudança do rascunho, validação, formatação, busca e confirmação. Quando o sistema usar máscaras ou formato regional, preserve o rascunho intermediário e só aplique a transformação no momento definido pelo campo.

Durante composição por método de entrada, preserve o texto intermediário, o cursor e a seleção. Use a confirmação da composição antes de iniciar efeitos dependentes do texto. Para `gui.text-input`, exercite edição, colagem e composição, incluindo a confirmação da composição em um formulário. Confira o estado do rascunho, o foco e se a tecla de confirmação do texto preservou o formulário e o momento de submissão definido. Registre `n/a` quando a GUI do projeto for somente de consulta e não oferecer edição de texto.
