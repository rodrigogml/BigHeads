# Componentes da GUI

Use este índice para definir e auditar controles básicos, compostos e o Picker. Aplique os [estados e contratos comuns de campos](fundamental-components.md) e os [tipos e atalhos de botão](buttons.md) conforme o controle. Em `gui.md`, registre onde cada componente é usado ou previsto, a fonte de design e a regra efetiva. Justifique `n/a` com o cenário que está fora do projeto. O catálogo v7 usa as decisões básicas em `gui.md`. A partir da v8 os contratos detalhados abaixo orientam também a publicação e a auditoria por capacidade.

Para conferir o comportamento efetivo de um componente, consulte o design system, a implementação, as superfícies e os testes do projeto consumidor em escopo. A definição e a auditoria registram seus resultados nos destinos curados daquele projeto.

Antes de criar uma variante, consulte o [manual de uso](component-usage.md) e procure uma configuração ou composição pública que atenda ao caso. Para mudanças no contrato ou no comportamento compartilhado, siga a [análise de impacto](component-impact.md).

## Controles simples

- **Tooltip (`gui.tooltip`).** Use texto curto e complementar. O controle conserva seu nome e as instruções de correção ficam na interação. Defina gatilhos e fechamento para os meios suportados. Na referência, o ponteiro estacionário abre a dica após 1 s. Movimento reinicia a espera e sair do alvo fecha a dica. Quando habilitado, o toque longo abre após 500 ms e mantém a dica por até 1,5 s após soltar. Movimento acima de 10 px, rolagem, cancelamento ou perda da janela interrompem o gesto. O foco por teclado preserva o nome acessível e `Escape` fecha a dica aberta quando o menu não detém a tecla. A soltura após um toque longo informativo preserva a ação para um acionamento deliberado. Verifique identificação com a dica fechada e reproduza a sequência por dispositivo.
- **Checkbox (`gui.checkbox`).** Use para escolhas independentes ou múltiplas. Em seleção em massa, declare o conjunto afetado, derive o estado indeterminado da marcação parcial e defina a transição entre nenhum, alguns e todos. Confira os estados visível e anunciado e a ativação por teclado.
- **Switch (`gui.switch`).** Use rótulo estável para uma configuração ligada ou desligada. Em gravação assíncrona, indique o processamento e apresente, por padrão, o estado confirmado até o resultado. Confira aceitação, recusa e teclado.
- **Rádio (`gui.radio`).** Use para alternativas visíveis e mutuamente exclusivas. Declare obrigatoriedade, início vazio, limpeza e opções indisponíveis. Confira nome do grupo, navegação por teclado, foco, exclusividade e tratamento da ausência de valor.
- **Select (`gui.select`).** Use valores canônicos estáveis com rótulos localizados. Vincule o catálogo e trate o vazio e opções indisponíveis ou removidas. Confira escolha por teclado, validação e a representação legível e copiável do valor salvo em somente leitura.

Para uma ação indisponível enquanto está em execução, use também a [dica obrigatória de processamento](fundamental-components.md#processamento-em-botão-ou-link).

## Componentes básicos com contrato próprio

| Componente | Regra | Contrato |
|---|---|---|
| Botões | `gui.button-types` | [Tipos, comando primário e atalho](buttons.md), registrados em `gui.md`. |
| Entrada de tags | `gui.tag-input` | [Tags, listas e transferência](components/tag-input.md). |
| Tabela de dados | `gui.data-table` | [Colunas, ordenação, navegação e seleção](components/data-table.md). |
| Abas | `gui.tabs` | [Ativação, foco e preservação dos painéis](components/tabs.md). |
| Campo de texto | `gui.text-input` | [Valor, edição e validação](components/text-field.md). |

## Componentes compostos

| Componente | Regra | Contrato |
|---|---|---|
| Barra de ações | `gui.action-bar` | [Composição de ações, barra](components/action-composition.md#barra-de-ações). |
| Associações | `gui.associations` | [Composição de ações, associações](components/action-composition.md#associações). |
| Split Button | `gui.split-button` | [Composição de ações, Split Button](components/action-composition.md#split-button). |
| CEP | `gui.cep-field` | [Campos especializados, CEP](components/specialized-fields.md#cep). |
| Idioma | `gui.language-field` | [Campos especializados, idioma](components/specialized-fields.md#idioma). |
| Região | `gui.region-field` | [Campos especializados, região](components/specialized-fields.md#região). |
| Editor de coleção | `gui.collection-editor` | [Rascunho, rótulos e reordenação](components/collection-editor.md). |
| Repetidor | `gui.repeater` | [Instâncias, campos e foco](components/repeater.md). |
| ComboBox | `gui.combobox` | [Pesquisa, opções e confirmação](components/combobox.md). |
| ComboBox hierárquico | `gui.tree-combobox` | [Pesquisa por caminho e elegibilidade](components/tree-combobox.md). |
| Menu contextual | `gui.context-menu` | [Alvo, comandos e foco](components/context-menu.md). |
| Seleção de arquivos | `gui.file-selection` | [Seletor nativo, arraste e campo](components/file-selection.md). |
| Upload | `gui.file-upload` | [Fila, progresso e recuperação](components/file-upload.md). |
| Formulário | `gui.form` | [Validação, foco e submissão](components/form.md). |
| Controle de formulário | `gui.form-control` | [Controle associado ao formulário](components/form.md#controle-de-formulário). |
| Galeria de mídia | `gui.media-gallery` | [Prévia, seleção e paginação](components/media-gallery.md). |
| Visualizador de mídia | `gui.media-viewer` | [Reprodução e alternativa autorizada](components/media-viewer.md). |
| Tabela hierárquica | `gui.tree-table` | [Ramos, consulta e ordem entre irmãs](components/tree-table.md). |

## Componentes do sistema

- **Configuração de tema (`gui.appearance`).** Registre as opções e o comportamento por superfície em `gui.md`. Use o [contrato de tema e escalas](fundamentals.md#controle-de-tema-e-escalas).
- **Busca e filtros (`gui.filter`).** Escolha por superfície busca simples, busca textual com sintaxe ou filtro estruturado. Use o [contrato de busca e filtros](components/filter.md) para definir critérios, edição, aplicação e verificação.
- **Seleção de idioma (`gui.language-selection`).** Use o [contrato do seletor de idioma da interface](components/language-selection.md) para escolhas fora de formulário, aplicação efetiva e recuperação.
- **Carregamento (`gui.loading`).** Registre em `gui.md` o [contrato de carregamento e processamento](fundamental-components.md#carregamento-e-processamento), incluindo a posição do indicador e o alcance do bloqueio.
- **Diálogos de mensagem (`gui.message-dialogs`).** Use o [contrato de diálogos](components/message-dialogs.md) para escolher o tipo pelo efeito, delimitar confirmação e cancelamento e definir o foco inicial e de retorno.
- **Mensagens toast (`gui.toast-messages`).** Use o [contrato de toasts](components/toast-messages.md) para sucessos confirmados e informações que permitem continuar a tarefa. Defina posição, duração, fila e dispensa.
- **Picker (`gui.picker`).** Use o [contrato de pesquisa rápida e seleção avançada](components/picker.md) para escolher registros planos ou hierárquicos. A [fonte e sessão hierárquica](components/hierarchy-session.md) é referência comum do Picker, da Tabela hierárquica e do ComboBox hierárquico.

## Layouts do projeto

- **Composição de layouts (`gui.layout-composition`).** Use o [método de descoberta, composição e documentação](components/layouts.md) para registrar arranjos reutilizáveis que atendam às jornadas do próprio sistema. Vincule o catálogo em `gui.md` quando houver composições compartilhadas.

## Janelas

- **Janela Base (`gui.base-window`).** Use o [contrato de ciclo de vida da janela](components/base-window.md) para identificar instâncias de trabalho, preservar seu contexto e proteger o fechamento. Vincule a composição visual à ficha de layout aplicável.

## Modelos de tela

- **Tela de listagem (`gui.listing-screen`).** Use o [contrato de listagem](components/listing-screen.md) onde o projeto adotar esse modelo operacional. Registre como a consulta, as marcações, os comandos e a visualização de detalhes se relacionam. Vincule a ficha de layout para a composição visual compartilhada.
- **Tela de Cadastro (`gui.registration-screen`).** Use o [contrato de cadastro](components/registration-screen.md) onde o projeto adotar o modelo operacional de criação, edição ou consulta de registros. Registre os modos, o ciclo do rascunho e as ações de confirmação, salvamento e saída. Vincule a ficha de layout para a composição visual compartilhada.

## Jornadas operacionais

- **Gestão de Cadastros (`gui.registration-management`).** Use o [contrato da jornada de gestão](components/registration-management.md) para encadear listagem, consulta, edição e retorno onde o modelo for adotado. Registre os destinos dos comandos, a política de cópia e as consequências de excluir ou inativar.

## Registro no projeto

Para cada regra de componente com contrato próprio adotada ou ajustada, publique um Markdown em `docs-tlf/interaction-standards/components/` e vincule-o na seção **Contratos de componentes** de `gui.md`. Um arquivo compartilhado cobre só as regras efetivas do projeto. Use o nome do arquivo da referência correspondente. As referências acima definem o padrão de partida. Os documentos do projeto registram as capacidades aplicáveis, suas decisões efetivas, as verificações e as evidências. Cite decisões e testes canônicos do projeto quando já existirem. Encaminhe requisitos novos ou incompatibilidades ao criador e registre as variações aprovadas em `gui.md`.

Na adoção, confronte cada capacidade com interfaces, código, testes e documentação existentes. Registre os comportamentos preservados e as lacunas por capacidade, inclusive quando a implementação ou a homologação estiver pendente. Leia os [procedimentos de geração e publicação](foundation.md) e os [critérios da auditoria](audit.md).
