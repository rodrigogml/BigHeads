# Composição e catálogo de layouts

Use `gui.layout-composition` para descobrir, definir e verificar composições reutilizáveis da GUI do projeto atendido. Um layout organiza regiões, responsabilidades e comportamento ao longo da interação. O projeto escolhe a navegação, as regiões, o padrão visual e os componentes que atendem às suas tarefas. Use `gui.page-layout` e `gui.responsive` como base para as decisões gerais em `gui.md`.

## Descoberta e escolha

1. **Parta das tarefas e das superfícies.** Em um projeto existente, compare telas representativas, documentação, código, design system e evidências de uso. Registre as capacidades observadas, as variações intencionais e as diferenças entre o comportamento e o contrato. Em um projeto novo, parta das jornadas, dos dispositivos, dos métodos de entrada e das restrições do plano e proponha a composição mínima para os fluxos reais. Encaminhe ao criador divergências ou escolhas materiais de navegação, sequência ou acesso às ações.
2. **Compare arranjos pelo comportamento.** Identifique as regiões que se repetem, suas responsabilidades, a ordem de leitura e o comportamento em diferentes tamanhos. Use o mesmo layout quando a composição permanecer estável e apenas conteúdo, dados ou comandos mudarem. Registre uma variante quando uma condição previsível alterar a disposição mantendo a finalidade. Considere outro layout quando mudarem de forma relevante a navegação, o fluxo de leitura ou a responsabilidade por regiões e ações. Uma composição de uso único pode ficar na especificação da feature.
3. **Adote o catálogo conforme o reúso.** Registre em `gui.md` as decisões de estrutura e as superfícies que as utilizam. Use `components/layouts.md` para composições que já se repetem ou cujo reúso esteja previsto em fluxos concretos. Uma configuração simples pode ser descrita em `gui.md`. Quando o catálogo ficar fora do escopo, justifique a não aplicabilidade de `gui.layout-composition`.

## Contrato de montagem

Quando a composição definir a moldura de uma janela de trabalho, descreva na ficha as regiões visuais e vincule o [contrato da Janela Base](base-window.md) para identidade, ativação, preservação do estado e fechamento.

- **Regiões e responsabilidades.** Identifique quem define a área da aplicação, quem organiza as regiões e quem fornece dados, ações, navegação e estado. Para cada região, registre finalidade, condição de presença, conteúdo aceito e como a montagem se comporta quando ela estiver ausente ou vazia. Declare quem controla rolagem, foco e fechamento quando aplicável. Use os [fundamentos](../fundamentals.md) e os [componentes adotados](../basic-components.md) como fonte de tokens, semântica e comportamento.
- **Adaptação e estados.** Para cada superfície e condição de uso relevante, especifique a disposição das regiões, a ordem de leitura e foco, a permanência ou mudança de lugar das ações e o responsável pela rolagem. Registre o que acontece com dados digitados, seleção, posição e foco ao mudar a composição. Defina os destinos do [carregamento](../fundamental-components.md#carregamento-e-processamento), das mensagens e da recuperação aplicáveis. Considere teclado, toque, zoom, nomes acessíveis e direção de escrita conforme os meios suportados.
- **Interface pública.** Quando houver um elemento reutilizável, registre configurações, valores padrão, regiões configuráveis e eventos públicos pertinentes, com as responsabilidades de quem usa a composição. Vincule o contrato ou o exemplo de uso do próprio sistema. Identifique se a interface descrita está adotada, prevista ou ainda sem evidência. Use descrições e diagramas para propostas que ainda não tenham interface pública.

## Catálogo, exemplos e evolução

Mantenha um índice em `docs-tlf/interaction-standards/components/layouts.md` com uma ficha por composição adotada. Use um identificador estável como título de nível três em **Fichas de layout**. Separe os termos por hífen e use letras minúsculas ASCII e dígitos em cada termo. Vincule o nome de apresentação a essa âncora no índice. Preserve o identificador ao alterar o nome de apresentação. Registre referências às superfícies e às features que usam a composição.

Inclua um esquema ou exemplo mínimo e o resultado esperado. Acrescente uma variante quando ela esclarecer um comportamento diferente. Em uma consulta, por exemplo, lista e detalhe podem ocupar regiões lado a lado em espaço amplo e seguir em sequência em espaço restrito. Nesse caso, registre como voltar à lista recuperando filtros, posição e foco. Em um formulário de uma coluna, descreva a posição da ação e dos estados conforme o fluxo real. Use exemplos do próprio projeto ou exemplos genéricos, com o estado e a evidência correspondentes.

Ao encontrar uma necessidade nova, verifique primeiro se uma configuração ou uma variante do layout existente atende ao fluxo. Quando a mudança afetar um padrão compartilhado, encaminhe a revisão ao SDD Interaction Standards e atualize a ficha e seus vínculos. O [SDD Planning Interface Design](../../../tlf-sdd-6-planning-interface-design/references/planning-interface-design.md) aplica o layout à interação, referencia sua âncora e descreve na especificação da feature as regiões, os estados, as adaptações e o wireframe daquela aplicação.

## Verificação

- Compare ao menos um uso representativo com a ficha. Em layouts compartilhados, confira usos diferentes ou os exemplos planejados que demonstram o reúso.
- Exercite a presença e a ausência de uma região opcional e as transições aplicáveis de tamanho, navegação ou estado. Confira ordem de leitura, alcance das ações, rolagem, foco e preservação do contexto.
- Registre cenário, decisão, resultado esperado e evidência em `## Capacidades`. Use `confirmed` para comportamento demonstrado, `planned` para comportamento previsto, `unverified` para evidência insuficiente e `n/a` para exclusão justificada. Um wireframe ou plano evidencia a proposta. Evidências de execução sustentam a confirmação do comportamento.
