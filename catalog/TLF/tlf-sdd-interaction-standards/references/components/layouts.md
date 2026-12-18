# Composição e catálogo de layouts

Use `gui.layout-composition` para descobrir, definir e verificar composições reutilizáveis da GUI do projeto atendido. Um layout organiza regiões, responsabilidades e comportamento ao longo da interação. O projeto escolhe a navegação, as regiões, o padrão visual e os componentes que atendem às suas tarefas. Use `gui.page-layout` e `gui.responsive` como base para as decisões gerais em `gui.md`.

## Aplicabilidade

Decida por superfície e pela tarefa que a pessoa realiza. O modelo de [Telas e janelas](#telas-e-janelas) é recomendado para fluxos operacionais recorrentes, comuns em ERPs, sistemas administrativos e outras interfaces de gestão. Considere o modelo quando houver uma área de trabalho que organize tarefas como consultar registros, editar dados ou alternar entre etapas de uma operação. Uma página pode hospedar essas telas mesmo em sistemas sem janelas próprias.

Em portais de conteúdo, jogos e painéis de acompanhamento, parta da navegação, da dinâmica de jogo ou das necessidades de leitura da própria superfície. Essas superfícies podem ter composições compartilhadas no catálogo com seu próprio modelo. Aplique Telas e janelas onde um fluxo justificar essa divisão de responsabilidades, como na área administrativa de um portal. Registre em `gui.md` a incidência por superfície e use `n/a` para `gui.layout-composition` quando o projeto dispensar composições compartilhadas.

## Descoberta e escolha

1. **Parta das tarefas e das superfícies.** Em um projeto existente, compare telas representativas, documentação, código, design system e evidências de uso. Registre as capacidades observadas, as variações intencionais e as diferenças entre o comportamento e o contrato. Em um projeto novo, parta das jornadas, dos dispositivos, dos métodos de entrada e das restrições do plano e proponha a composição mínima para os fluxos reais. Encaminhe ao criador divergências ou escolhas materiais de navegação, sequência ou acesso às ações.
2. **Compare arranjos pelo comportamento.** Identifique as regiões que se repetem, suas responsabilidades, a ordem de leitura e o comportamento em diferentes tamanhos. Reuse a ficha quando as tarefas seguirem uma jornada equivalente e as responsabilidades permanecerem estáveis. Use os pontos de extensão registrados para trocar conteúdo, dados e comandos. Registre uma variante quando uma condição previsível alterar a disposição ou a presença de uma região mantendo a finalidade. Use uma ficha própria quando mudarem de forma relevante a sequência da tarefa, a navegação ou a responsabilidade por regiões e ações. Uma composição de uso único pode ficar na especificação da feature.
3. **Adote o catálogo conforme o reúso.** Registre em `gui.md` as decisões de estrutura e as superfícies que as utilizam. Use `components/layouts.md` para composições que já se repetem ou cujo reúso esteja previsto em fluxos concretos. Uma configuração simples pode ser descrita em `gui.md`.

## Telas e janelas

Uma janela ou página delimita a área útil da tarefa. Um modelo de tela descreve como a pessoa opera dentro dela. A mesma janela ou página pode apresentar telas diferentes conforme a etapa, como consulta e edição. Registre o que permanece ao mudar de tela e o que precisa ser recuperado ao voltar, incluindo foco, rolagem, filtro, seleção e rascunho conforme a tarefa.

- **Janela ou página.** Identifica e delimita a área de trabalho. Quando houver uma [Janela Base](base-window.md), a moldura concentra o título e os comandos de janela. A tela usa a área útil para o título e os comandos da tarefa, sem duplicar a moldura ou seu fechamento. Descreva a composição visual da moldura na ficha de layout correspondente.
- **Modelo de tela.** Organiza regiões, blocos de conteúdo, componentes, ordem de foco, rolagem e apresentação das ações recorrentes. Encaminha as ações solicitadas à feature. Associe carregamento, vazio, erro, mensagens e recuperação à região ou ao acionador pertinente. Preserve a posição e o acesso às demais regiões quando esses estados mudarem. Registre quais regiões e ações podem variar e o efeito previsto da ausência de cada região opcional.
- **Feature.** Fornece dados e comandos efetivos, como colunas, campos e critérios de busca. Decide permissões e validações de negócio, executa as operações solicitadas e fornece o estado e o resultado para a tela apresentar. Defina na especificação da feature as transições e regras específicas da tarefa.

## Contrato de montagem

Quando a composição definir a moldura de uma janela de trabalho, descreva na ficha as regiões visuais e vincule o [contrato da Janela Base](base-window.md) para identidade, ativação, preservação do estado e fechamento.

Para uma composição que adotar o [modelo de Tela de listagem](listing-screen.md), vincule o contrato de listagem do projeto para a coordenação entre consulta, marcações, ações e detalhes. Registre na ficha o arranjo das regiões e suas variantes.

Para uma composição que adotar o [modelo de Tela de Cadastro](registration-screen.md), vincule o contrato de cadastro do projeto para os modos e o ciclo do rascunho. Registre na ficha as regiões de conteúdo e comandos, a adaptação e os responsáveis pela rolagem.

Se listagem, consulta e cadastro fizerem parte do modelo de [Gestão de Cadastros](registration-management.md), vincule o contrato da jornada do projeto para as transições e o retorno. Descreva na ficha as regiões que cada etapa ocupa e como a disposição se adapta.

- **Regiões e responsabilidades.** Identifique quem define a área da aplicação, quem organiza as regiões e quem fornece dados, ações, navegação e estado. Para cada região, registre finalidade, condição de presença, conteúdo aceito e como a montagem se comporta quando ela estiver ausente ou vazia. Declare quem controla rolagem, foco e fechamento quando aplicável. Use os [fundamentos](../fundamentals.md) e os [componentes adotados](../basic-components.md) como fonte de tokens, semântica e comportamento.
- **Adaptação e estados.** Aplique a [política de Interface responsiva](../responsive-interface.md) e detalhe na ficha as variantes da composição. Para cada condição de uso relevante, especifique a disposição das regiões, a ordem de leitura e foco, a permanência ou mudança de lugar das ações e o responsável pela rolagem. Registre o que acontece com dados digitados, seleção, posição e foco ao mudar a composição. Defina os destinos do [carregamento](../fundamental-components.md#carregamento-e-processamento), das mensagens e da recuperação aplicáveis. Quando houver entrada de texto em celulares e tablets, especifique como o conteúdo e os comandos ocupam a área restante com o [teclado virtual](../responsive-interface.md#teclado-virtual) aberto.
- **Interface pública.** Quando houver um elemento reutilizável, registre configurações, valores padrão, regiões configuráveis e eventos públicos pertinentes, com as responsabilidades de quem usa a composição. Vincule o contrato ou o exemplo de uso do próprio sistema. Identifique se a interface descrita está adotada, prevista ou ainda sem evidência. Use descrições e diagramas para propostas que ainda não tenham interface pública.

## Catálogo, exemplos e evolução

Mantenha um índice em `docs-tlf/interaction-standards/components/layouts.md` com uma ficha por composição adotada. Use um identificador estável como título de nível três em **Fichas de layout**. Separe os termos por hífen e use letras minúsculas ASCII e dígitos em cada termo. Vincule o nome de apresentação a essa âncora no índice. Preserve o identificador ao alterar o nome de apresentação. Registre referências às superfícies e às features que usam a composição.

Inclua um esquema ou exemplo mínimo e o resultado esperado. Acrescente uma variante quando ela esclarecer um comportamento diferente. Em uma consulta, por exemplo, lista e detalhe podem ocupar regiões lado a lado em espaço amplo e seguir em sequência em espaço restrito. Nesse caso, registre como voltar à lista recuperando filtros, posição e foco. Em um formulário de uma coluna, descreva a posição da ação e dos estados conforme o fluxo real. Use exemplos do próprio projeto ou exemplos genéricos, com o estado e a evidência correspondentes.

Ao encontrar uma necessidade nova, verifique primeiro se uma configuração ou uma variante do layout existente atende ao fluxo. Quando a mudança afetar um padrão compartilhado, encaminhe a revisão ao SDD Interaction Standards e atualize a ficha e seus vínculos. O [SDD Planning Interface Design](../../../tlf-sdd-6-planning-interface-design/references/planning-interface-design.md) aplica o layout à interação, referencia sua âncora e descreve na especificação da feature as regiões, os estados, as adaptações e o wireframe daquela aplicação.

## Verificação

- Compare ao menos um uso representativo com a ficha. Em layouts compartilhados, compare dois usos quando disponíveis ou consulte os exemplos planejados. Confira se as diferenças cabem nas extensões e variantes registradas.
- Exercite a presença e a ausência de uma região opcional e as transições aplicáveis de tamanho, navegação ou estado. Confira ordem de leitura, alcance das ações, rolagem, foco e preservação do contexto.
- Em Telas e janelas, exercite o fluxo em uso normal, carregamento, vazio e erro conforme a incidência. Em espaço reduzido, verifique acesso às ações, foco e rolagem, além da recuperação ao voltar de outra tela. Confira se a janela preserva a moldura com os comandos do ciclo de vida e se uma ação da tela segue a operação e a autorização definidas pela feature.
- Registre cenário, decisão, resultado esperado e evidência em `## Capacidades`. Use `confirmed` para comportamento demonstrado, `planned` para comportamento previsto, `unverified` para evidência insuficiente e `n/a` para exclusão justificada. Um wireframe ou plano evidencia a proposta. Evidências de execução sustentam a confirmação do comportamento.
