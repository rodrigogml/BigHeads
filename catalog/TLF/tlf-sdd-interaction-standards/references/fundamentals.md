# Fundamentos de apresentação e comunicação

Use as regras a partir do catálogo v3. Registre em `foundation.md`, `messages.md` e `gui.md` as escolhas efetivas, sua fonte aprovada e como verificá-las. As novas decisões começam como `pending`. Ao confirmar uma escolha, documente valores, escopo e comportamento concretos antes de usar `adopted` ou `adjusted`. Para `n/a`, justifique pelo canal ou comportamento. Valores fixos e suporte a um único idioma, tema ou direção também são decisões válidas.

## Temas, tokens e escalas

Em `gui.md`, declare o tema inicial, os modos suportados, a prioridade entre escolha da pessoa e preferência do dispositivo, quando aplicável, e a fonte dos tokens. Se houver persistência, indique onde e quando a preferência passa a valer. Registre as escalas de texto, espaçamento e controles, com padrões, opções e dimensões afetadas.

Use tokens compartilhados por papel visual. Identifique superfície, texto, borda, foco, ações e estados como sucesso, aviso e erro. Quando houver uma biblioteca ou plataforma com temas próprios, vincule suas convenções e indique a responsabilidade dos componentes. Recomende controlar texto, espaçamento e tamanho dos controles de forma independente quando forem configuráveis.

Para `gui.appearance`, observe uma superfície representativa nos temas e escalas pertinentes. Confira contraste, foco visível, estados, leitura e acesso aos comandos quando o texto cresce. Verifique se as telas consomem a fonte de aparência acordada.

## Internacionalização

Em `messages.md`, declare o idioma de referência, as línguas de cada canal, a fonte dos textos e a política de disponibilidade. Em projetos com tradução, defina chaves estáveis, parâmetros nomeados, plurais e responsabilidade editorial. Cubra rótulos, ajuda, nomes acessíveis, erros e demais textos novos ou alterados nos idiomas previstos para a entrega. Registre separadamente cobertura e política de recuperação, incluindo ausência de tradução e falha de carregamento.

Quando houver troca de idioma, defina como os recursos são preparados e como a mudança preserva valores, foco e rascunhos. Especifique o comportamento de texto persistente e de mensagens transitórias já emitidas, como toasts e diálogos. Para canais assíncronos, registre de qual destinatário e em que momento se resolve o idioma, quando pertinente.

Para `messages.localization`, confira o lote alterado nos idiomas da entrega, incluindo parâmetros, plural, rótulos e erros. Exercite a troca no meio de uma interação e o cenário de recuperação quando suportados. Registre lacunas mesmo quando a recuperação permitir seguir.

## Preferências regionais

Em `foundation.md`, registre separadamente idioma de apresentação, localidade de formatação e fuso. Para cada dimensão, indique valor inicial, fontes, precedência, escopo e aplicação. Quando houver edição, distinga proposta, preferência salva e contexto efetivo. Defina aplicação imediata, prévia ou recarga confirmada conforme o projeto, com tratamento explícito de trabalho em andamento.

Use a moeda, o país de endereço ou documento e o fuso próprio do evento conforme o contrato de domínio. Uma pessoa pode usar mensagens em inglês, formatos brasileiros e um fuso escolhido individualmente. Para `foundation.regional-preferences`, reproduza uma combinação distinta das três dimensões quando houver suporte. Confira que alterar uma delas preserva as demais dimensões, o rascunho e o contexto previsto.

## Formatação e entrada de dados

Em `foundation.md`, registre os tipos pertinentes com o formato canônico, a leitura regional e, se houver edição, o texto aceito e o momento de validação. Inclua precisão, escala, arredondamento, unidade ou moeda conforme a fonte de domínio. Explicite ausente, zero e inválido. Preserve identificadores e seus zeros iniciais conforme o contrato do tipo.

Distinga data civil, hora civil, instante e agendamento com fuso. Data civil conserva o dia, e instante é exibido com o fuso declarado. Registre o comportamento para horários locais ambíguos ou inexistentes quando o projeto converter agendamentos. Defina como os mesmos valores chegam a campos, tabelas, relatórios e saídas. Para automação, mantenha o formato estável previsto pelo contrato do canal.

Para `foundation.data-formatting`, confira entrada, validação, transmissão e leitura com valores representativos. Quando pertinente, salve e reabra um decimal informado no formato regional, compare uma data civil e um instante e verifique a saída consumida por automação.

## Escrita e direção

Em `gui.md`, declare escritas e direções suportadas. Use início e fim lógicos para layout, menus e painéis quando houver mais de uma direção. Preserve sequência de leitura e de foco. Para ícones, declare o espelhamento daqueles cujo significado muda com a direção e vincule a decisão à iconografia aprovada.

Em `messages.md`, declare como parâmetros, nomes, identificadores e trechos de outras escritas são apresentados e isolados. Preserve o valor original e trate sua direção no contexto de apresentação. Aplique a política também a relatórios e outros artefatos pertinentes. Considere grafemas e composição durante a edição quando forem parte do escopo.

Para `gui.writing-direction`, teste menus, ordem de foco, textos mistos e ícones direcionais nas direções aprovadas. Para `messages.mixed-text`, use uma mensagem ou saída do canal com nome, código ou e-mail e sinais ao redor, conferindo a leitura, o valor original e a exportação quando aplicável.
