# Fundamentos de apresentação e comunicação

Use as regras a partir do catálogo v3. Registre em `foundation.md`, `messages.md` e `gui.md` as escolhas efetivas, sua fonte aprovada e como verificá-las. As novas decisões começam como `pending`. Ao confirmar uma escolha, documente valores, escopo e comportamento concretos antes de usar `adopted` ou `adjusted`. Para `n/a`, justifique pelo canal ou comportamento. Valores fixos e suporte a um único idioma, tema ou direção também são decisões válidas.

## Temas, tokens e escalas

Em `gui.md`, declare o tema inicial, os modos suportados, a prioridade entre escolha da pessoa e preferência do dispositivo, quando aplicável, e a fonte dos tokens. Se houver persistência, indique onde e quando a preferência passa a valer. Registre as escalas de texto, espaçamento e controles, com padrões, opções e dimensões afetadas.

Use tokens compartilhados por papel visual. Identifique superfície, texto, borda, foco, ações e estados como sucesso, aviso e erro. Quando houver uma biblioteca ou plataforma com temas próprios, vincule suas convenções e indique a responsabilidade dos componentes. Recomende controlar texto, espaçamento e tamanho dos controles de forma independente quando forem configuráveis.

Para `gui.appearance`, observe uma superfície representativa nos temas e escalas pertinentes. Confira contraste, foco visível, estados, leitura e acesso aos comandos quando o texto cresce. Verifique se as telas consomem a fonte de aparência acordada.

## Controle de tema e escalas

A partir da v9, detalhe o controle de configuração visual de `gui.appearance` quando a pessoa puder alterar a aparência. Registre em `gui.md` as superfícies que oferecem esse controle, as opções de cada uma, os padrões, a aplicação e a persistência. Em projetos com aparência fixa, registre a configuração efetiva, sua fonte e os estados que serão verificados.

- **Tema escolhido e tema efetivo.** Declare se a preferência inicial vem do dispositivo ou do projeto e a precedência da escolha explícita. Recomende acompanhar inicialmente a preferência do dispositivo quando a plataforma a expuser. Um painel rápido pode oferecer Claro e Escuro e indicar qual está efetivamente em uso mesmo quando a preferência armazenada for automática. A escolha explícita prevalece sobre o dispositivo. Se houver uma opção para voltar ao modo automático, nomeie-a e declare o que ela passa a seguir.
- **Escalas e paletas.** Trate tamanho do texto, espaçamento e tamanho dos controles como dimensões independentes. Recomende Compacto, Padrão e Confortável para cada dimensão configurável. Declare as medidas afetadas e o valor padrão. Registre separadamente as opções expostas em cada superfície. Um painel rápido pode reunir tema e as três escalas. Se a paleta estiver na tela completa de configurações, ela usa a mesma fonte visual.
- **Aplicação e persistência.** A recomendação é aplicar cada escolha imediatamente na superfície e usar uma fonte de estado compartilhada. Quando houver armazenamento, defina o escopo por sessão, dispositivo ou conta, a restauração na abertura e o retorno ao padrão quando a preferência não puder ser lida. Mantenha a aparência escolhida durante a sessão se a gravação estiver indisponível. A mudança visual preserva idioma, localidade, moeda e fuso. Preserve as demais preferências visuais válidas ao recuperar um valor inválido.
- **Painel e acessibilidade.** Cada instância mantém identificação, abertura e foco próprios. As escolhas efetivas se refletem nas instâncias da mesma superfície de aplicação. Dê nome ao acionador, anuncie se o painel está aberto e transfira o foco ao abri-lo. Organize as escolhas em grupos com rótulo e seleção exclusiva anunciada. Garanta nome acessível aos botões com ícone, foco visível e navegação por `Tab`. Para o painel de referência, `Escape` e clique fora fecham e devolvem foco ao acionador. Mantenha o painel na área útil, com rolagem interna, alinhamento lógico e posição adequada ao espaço disponível em telas pequenas.

Verifique o controle quando aplicável.

1. Abra duas instâncias e altere uma escala por vez. Confira a aplicação imediata, a indicação nas duas instâncias, a preservação das outras escalas e a independência de idioma e preferências regionais.
2. Exercite início sem preferência, modo do dispositivo e escolha explícita conforme o projeto. Reabra com armazenamento disponível e repita com armazenamento indisponível ou valor inválido. Compare o tema efetivo e as demais preferências preservadas.
3. Use o painel por teclado e toque nos tamanhos e direções de escrita adotados. Confira o anúncio da escolha, fechamento, retorno do foco, rolagem e acesso a comandos em temas e escalas distintos.

## Internacionalização

Em `messages.md`, declare o idioma de referência, as línguas de cada canal, a fonte dos textos e a política de disponibilidade. Em projetos com tradução, defina chaves estáveis, parâmetros nomeados, plurais e responsabilidade editorial. Cubra rótulos, ajuda, nomes acessíveis, erros e demais textos novos ou alterados nos idiomas previstos para a entrega. Registre separadamente cobertura e política de recuperação, incluindo ausência de tradução e falha de carregamento.

Quando houver troca de idioma, defina como os recursos são preparados e como a mudança preserva valores, foco e rascunhos. Especifique o comportamento de texto persistente e de mensagens transitórias já emitidas, como toasts e diálogos. Para canais assíncronos, registre de qual destinatário e em que momento se resolve o idioma, quando pertinente.

Para `messages.localization`, confira o lote alterado nos idiomas da entrega, incluindo parâmetros, plural, rótulos e erros. Exercite a troca no meio de uma interação e o cenário de recuperação quando suportados. Registre lacunas mesmo quando a recuperação permitir seguir.

## Preferências regionais

Em `foundation.md`, registre separadamente idioma de apresentação, localidade de formatação e fuso. Para cada dimensão, indique valor inicial, fontes, precedência, escopo e aplicação. Quando houver edição, distinga proposta, preferência salva e contexto efetivo. Defina aplicação imediata, prévia ou recarga confirmada conforme o projeto, com tratamento explícito de trabalho em andamento.

Use a moeda, o país de endereço ou documento e o fuso próprio do evento conforme o contrato de domínio. Uma pessoa pode usar mensagens em inglês, formatos brasileiros e um fuso escolhido individualmente. Para `foundation.regional-preferences`, reproduza uma combinação distinta das três dimensões quando houver suporte. Confira que alterar uma delas preserva as demais dimensões, o rascunho e o contexto previsto.

## Formatação e entrada de dados

Em cada canal, avalie quais valores dependem de [precisão e representação](../../tlf-sdd-5-planning-plan/references/data-representation.md). Ao definir a matriz de `foundation.md`, vincule os tipos pertinentes às fontes vigentes do projeto, como a regra da spec e o contrato da operação. Encaminhe dúvidas sobre o resultado esperado ao Specification Clarify e divergências técnicas ao Planning Plan. Na auditoria, considere as decisões efetivamente adotadas.

- **Leitura.** Distinga o valor canônico da leitura regional. Declare precisão, escala, arredondamento visual, unidade ou moeda conforme a fonte de domínio. Quando a apresentação abreviar o valor, preserve nos cálculos e reenvios a precisão prevista no contrato.
- **Edição.** Declare o texto aceito, os limites, o momento da validação e o efeito de uma alteração explícita. Sem edição, mudar de foco, trocar a localidade ou salvar outro campo preserva o valor confirmado, salvo transformação prevista pelo domínio. Se o canal receber apenas uma aproximação, defina como obter o valor autorizado para edição ou como preservar o original no envio.
- **Conversão.** Diante de ambiguidade, excesso de casas ou valor fora do intervalo, aplique somente a transformação aprovada, indicando seu efeito. Em caso de recusa, preserve o rascunho e oriente a correção. Diferencie manter, limpar e substituir conforme o significado de omissão, nulo, vazio, zero e falso. Trate a entrada inválida separadamente.

Para identificadores e outros dados com formato estrutural, aplique o [contrato de validadores e formatadores](structured-data.md) e registre o tipo e os canais aplicáveis na matriz própria de `foundation.md`. Preserve zeros iniciais significativos.

Distinga data civil, hora civil, instante e agendamento com fuso. Data civil conserva o dia, e instante é exibido com o fuso declarado. Registre o comportamento para horários locais ambíguos ou inexistentes quando o projeto converter agendamentos. Defina como os mesmos valores chegam a campos, tabelas, relatórios e saídas. Para automação, mantenha o formato estável previsto pelo contrato do canal.

Para `foundation.data-formatting`, confira entrada, validação, transmissão e leitura com valores representativos. Quando pertinente, salve e reabra um decimal informado no formato regional, compare uma data civil e um instante e verifique a saída consumida por automação. Uma exportação para reimportação deve permitir recuperar o valor ou a equivalência prevista no contrato, mesmo que o relatório para pessoas mostre menos casas.

## Escrita e direção

Em `gui.md`, declare escritas e direções suportadas. Use início e fim lógicos para layout, menus e painéis quando houver mais de uma direção. Preserve sequência de leitura e de foco. Para ícones, declare o espelhamento daqueles cujo significado muda com a direção e vincule a decisão à iconografia aprovada.

Em `messages.md`, declare como parâmetros, nomes, identificadores e trechos de outras escritas são apresentados e isolados. Preserve o valor original e trate sua direção no contexto de apresentação. Aplique a política também a relatórios e outros artefatos pertinentes. Considere grafemas e composição durante a edição quando forem parte do escopo.

Para `gui.writing-direction`, teste menus, ordem de foco, textos mistos e ícones direcionais nas direções aprovadas. Para `messages.mixed-text`, use uma mensagem ou saída do canal com nome, código ou e-mail e sinais ao redor, conferindo a leitura, o valor original e a exportação quando aplicável.
