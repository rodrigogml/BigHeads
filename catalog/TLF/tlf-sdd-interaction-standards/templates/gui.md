# Interface gráfica

## Superfícies e modelos

<!-- Referencie o catálogo de superfícies, o design system, a navegação, os modelos e as variações por dispositivo. -->

<!-- Registre navegação e adaptação gerais aqui. Quando houver composições reutilizáveis, indique as superfícies que as usam e vincule o Catálogo de layouts em Contratos de componentes. Para composições exclusivas, registre a decisão nesta seção ou na especificação de interface da feature. -->

<!-- Identifique onde o modelo Telas e janelas se aplica, como em fluxos operacionais recorrentes, e quais superfícies seguem modelos próprios. Detalhe na ficha de layout as telas compartilhadas que ocupam a área útil de uma página ou janela. A decisão sobre janelas de trabalho é registrada separadamente em gui.base-window. -->

<!-- Para gui.base-window, indique as superfícies com janelas de trabalho, a política de instâncias, os pontos de ativação e fechamento e a proteção de rascunhos e operações. Vincule o contrato da Janela Base e a ficha visual aplicável. -->

<!-- Para gui.listing-screen, indique as superfícies que adotam o modelo de listagem operacional e vincule o contrato em Contratos de componentes. Indique a ficha de layout quando a composição visual for compartilhada. -->

<!-- Para gui.registration-screen, indique as superfícies e os modos de cadastro adotados e vincule o contrato em Contratos de componentes. Indique a ficha de layout quando a composição visual for compartilhada. -->

<!-- Para gui.registration-management, indique as superfícies que adotam a jornada de listagem, consulta, edição e retorno. Vincule o contrato em Contratos de componentes e indique as variações de entrada e retorno que se aplicam por superfície. -->

<!-- Quando a fundação tiver iconografia, vincule iconography.md e refira as chaves aprovadas para as superfícies. -->

## Responsividade e adaptação

| Superfície | Condição e área útil | Meios de entrada | Adaptação, acesso às ações e estado preservado | Verificação e evidência |
|---|---|---|---|---|

<!-- Para gui.responsive, use os IDs SURF-* e registre as dimensões mínimas suportadas e os limites de mudança da composição. Considere altura, orientação, zoom e áreas seguras. Identifique a região que rola, os meios de entrada, a navegação, os comandos e o foco em cada condição. Vincule a ficha compartilhada de layout ou a especificação da interação e distinga observado, planejado e sem evidência. -->

<!-- Para telas de preenchimento, diálogos e prompts com entrada de texto em celulares e tablets, registre a condição de teclado virtual aberto. Defina como ajustar à área restante, revelar o campo em foco e rolar até tocar outro campo ou alcançar os comandos com o teclado aberto. Verifique em ambiente que reproduza o teclado da plataforma. -->

## Temas, tokens e escalas

<!-- Registre temas, padrão inicial, política de preferência, fonte dos tokens e escalas de texto, espaçamento e controles. -->

<!-- Quando houver configuração visual, indique para cada superfície as opções disponíveis, o tema preferido e o efetivo, o momento de aplicação, o escopo de persistência e a recuperação quando ela falhar. Descreva a navegação e como as instâncias refletem a mesma escolha. -->

## Tipografia

| Papel | Família e alternativas | Tamanho, peso e entrelinha | Escala, quebra e truncamento | Fonte ou referência |
|---|---|---|---|---|

<!-- Registre cobertura por escrita, fallback, carregamento e origem das fontes distribuídas, conforme a política do projeto. -->

## Escrita e direção

<!-- Registre escritas e direções suportadas, ordem de leitura e foco, ancoragem e política para ícones direcionais. -->

## Atalhos de teclado

<!-- Declare a política de teclado, inclusive quando usar somente os controles nativos. Para atalhos próprios, documente resolução, conflitos e descoberta. -->

| Intenção | Combinação por plataforma | Escopo e prioridade | Disponibilidade em edição | Descoberta e alternativa |
|---|---|---|---|---|

## Estrutura e estados dos campos

<!-- Registre vínculos de rótulo, ajuda, obrigatoriedade e erro. Defina precedência dos estados, controles de edição, leitura, cópia e explicação das restrições. -->

## Seletores de idioma e região

<!-- Quando houver, registre fontes de opções por dimensão, códigos, rótulos, disponibilidade e tratamento de opções salvas despublicadas. -->

<!-- Para gui.language-selection, indique as superfícies com seletor global, a política de aplicação e persistência e o contrato aplicável. -->

## Entrada e composição de texto

<!-- Registre por tipo de campo o teclado, a máscara, o valor canônico e o tratamento do vazio. Defina foco, seleção, colagem, composição, momento de validação, associação de erros externos e preservação do valor ao limpar a validação. -->

## Tipos de botão

| Tipo | Uso padrão |
|---|---|
| `primary` | Ação principal, com no máximo uma por tela e `Ctrl+Enter` como atalho padrão. |
| `danger` | Ações de risco, geralmente com destaque vermelho. |
| `default` | Comandos gerais do sistema. |

<!-- Registre componentes, tokens, variações de teclado aprovadas e os contratos próprios de toggle buttons, barras de ferramentas e botões sem borda. -->

## Carregamento e processamento

<!-- Para gui.loading, registre cada região ou ação aplicável, a posição do indicador, o alcance do bloqueio e a retomada. Para botões e links, indique como preservar a geometria e apresentar a dica obrigatória enquanto a ação estiver indisponível. Justifique o bloqueio em modal quando a aplicação inteira precisar ficar indisponível. -->

## Diálogos de mensagem

<!-- Para gui.message-dialogs, registre por superfície os tipos adotados, a ação segura inicial, o efeito de fechar ou cancelar e a restauração do foco. Detalhe a interação no contrato aplicável e registre as mensagens localizadas em messages.md. -->

## Mensagens toast

<!-- Para gui.toast-messages, indique as superfícies e tipos utilizados. Vincule o contrato de posição, duração, fechamento, foco e fila. Registre os textos localizados em messages.md. -->

## Componentes básicos

| Componente | Onde se aplica | Comportamento e fonte | Verificação |
|---|---|---|---|

<!-- Registre os componentes usados ou previstos. Para tooltip e tags, indique gatilhos e operações. Para checkbox, switch, radio e select, indique escolha, estados e valores. Para tabela e abas, indique navegação, alcance de seleção e preservação de estado. Justifique n/a na decisão correspondente quando o componente estiver fora do escopo. -->

<!-- Para busca e filtros, declare a modalidade adotada por superfície na decisão gui.filter e vincule os critérios detalhados no contrato aplicável. -->

{{component_usage}}

{{component_index}}

## Decisões

| Regra | Estado | Obrigatoriedade | Decisão | Verificação |
|---|---|---|---|---|
{{decisions}}

## Variações aprovadas

| Regra | Canal | Superfície | Obrigatoriedade | Decisão | Verificação | Origem |
|---|---|---|---|---|---|---|

<!-- Quando houver, cite ID da regra, canal ou superfície, escolha, motivo e origem da decisão. -->
