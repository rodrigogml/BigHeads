# Fundar e revisar os padrões de interação

## Seleção e decisões

Resolva `project_root`. Leia as instruções da raiz e de `docs-tlf/interaction-standards/`. Use o plano, a constituição e o catálogo de superfícies como insumos. Quando houver um projeto existente, confira também telas, console, arquivos renderizados, templates, decisões de conteúdo e o design system disponível. Trate os caminhos informados e outros artefatos existentes como fontes de leitura.

Escolha os canais reais entre `gui`, `console`, `reports`, `emails` e `notifications`. Em cada canal, identifique público, superfícies e propósito. Proponha as regras pertinentes do [catálogo vigente](../catalog/v18.json) e explique escolhas materiais, como modelos de página, navegação e comportamento nos tamanhos suportados. Mostre as recomendações antes de formalizá-las. Aproveite decisões comprovadas e responda a dúvidas com evidências. Use `needs_creator` para uma divergência material ou escolha ainda em aberto e guarde a associação da pergunta com a resposta. Em nova sessão, use `message_to_creator` e `creator_response`.

Selecione os padrões operacionais de gestão conforme as tarefas de cada superfície. Mesmo dentro de uma aplicação, áreas com jornadas diferentes podem adotar modelos próprios. Avalie os fundamentos e os contratos de componentes pela interação que cada superfície oferece.

Registre as decisões em `foundation.md`, `messages.md` e nos documentos dos canais aplicáveis. `foundation.md` indica a versão do catálogo e os canais. Cada linha de decisão tem ID, estado, obrigatoriedade, decisão efetiva e verificação. Use `adopted`, `adjusted`, `pending` ou `n/a`. Para `n/a`, cite a razão e o cenário excluído. Para `pending`, registre o que falta e como confirmar. Use `required` para regras obrigatórias efetivas e `recommended` para as demais. Para uma variação aprovada, preencha a tabela no mesmo documento da regra, com o canal, `-` para todo o canal ou o ID `SURF-*` para uma superfície, a regra efetiva, a verificação e a origem da decisão. A variação da superfície prevalece sobre a do canal, seguida da regra geral. Uma mudança de versão depende de revisar as regras novas ou alteradas para o projeto. Complete as referências e seções dos templates com os dados disponíveis.

A partir da v2, inclua `iconography.md` e seu vínculo no campo Iconografia de `foundation.md`. Use a [definição da iconografia](iconography.md) também em projetos textuais, com a justificativa de aplicabilidade correspondente. Registre as variantes iconográficas nas famílias e nas entradas do inventário.

A partir da v3, use os [fundamentos de apresentação e comunicação](fundamentals.md) para preencher os temas, as escalas, a localização das mensagens, as preferências regionais, a formatação e a direção de escrita. Registre as escolhas efetivas e as verificações nos três documentos indicados. A partir da v4, inclua as [decisões de tipografia e atalhos](visual-guidelines.md) em `gui.md` para projetos com GUI.

A partir da v5, use os [contratos comuns de mensagens e campos](fundamental-components.md) para registrar o isolamento e a apresentação em `messages.md` e a estrutura dos campos, os seletores regionais e a edição de texto em `gui.md` conforme a incidência. As regras `messages.mixed-text` e `gui.field-states` mantêm suas chaves e foram detalhadas.

A partir da v6, registre em `gui.md` os [tipos de botão](buttons.md), a ação primária por tela, a função padrão de `Ctrl+Enter` e os estilos próprios dos controles especializados quando usados.

A partir da v7, registre os [componentes básicos](basic-components.md) da GUI conforme a incidência. Complete o contrato `gui.text-input` por tipo de campo, incluindo formato, valor canônico e erros externos.

A partir da v8, abra o [índice de componentes](basic-components.md), leia cada contrato relevante e percorra os requisitos observáveis e os cenários de aceitação. No projeto existente, inventarie cada capacidade atual e preserve-a na proposta, incluindo alternativas, estados e comportamentos condicionais. Distinga capacidades confirmadas, planejadas, ainda sem evidência e excluídas por contexto. Registre a decisão geral em `gui.md` e as capacidades aplicáveis no Markdown canônico em `components/`, referenciado em **Contratos de componentes**. As regras `adopted` ou `adjusted` ativam os contratos associados. Encaminhe divergências materiais antes de mudar uma decisão aprovada. Reúna o que já estiver definido no design system mediante links às fontes existentes e detalhe as decisões específicas que faltarem.

A partir da v9, complete `gui.appearance` com o [contrato de controle de tema e escalas](fundamentals.md#controle-de-tema-e-escalas) quando houver configuração visual. Registre as opções por superfície, a escolha inicial e efetiva, a persistência e a navegação em `gui.md`.

A partir da v10, use o [contrato de busca e filtros](components/filter.md) para escolher as modalidades por superfície e registrar as capacidades efetivas. Use `draft <raiz> --channels gui --components filter` para obter o template e o vínculo em `gui.md`. Se houver busca ou filtro em uma GUI existente, inventarie as capacidades antes de tomar a decisão. Inclua o contrato canônico quando `gui.filter` for adotada ou ajustada. Declare `n/a` com justificativa em projetos sem busca ou filtro na GUI.

A partir da v11, use o [contrato de seleção de idioma](components/language-selection.md) para o seletor global da interface. Obtenha o template e o vínculo em `gui.md` com `draft <raiz> --channels gui --components language-selection`. Adote ou ajuste `gui.language-selection` quando houver esse seletor e declare `n/a` com justificativa quando estiver fora do escopo.

Para `gui.loading`, use o [contrato de carregamento e processamento](fundamental-components.md#carregamento-e-processamento). Registre em `gui.md` o local dos indicadores e o alcance do bloqueio. Para processamento em botão ou link, especifique a preservação da geometria e do nome acessível e a dica obrigatória enquanto o acionador estiver desabilitado. Aplique também `gui.tooltip` a essa dica. Declare `n/a` quando a GUI não tiver esperas ou operações aplicáveis.

A partir da v12, use o [contrato de diálogos de mensagem](components/message-dialogs.md). Registre os tipos aplicáveis por superfície em `gui.md`, as mensagens localizadas em `messages.md` e os efeitos das ações e regras de foco no contrato do componente. Use `draft <raiz> --channels gui --components message-dialogs` para gerar o template e seu vínculo em `gui.md`. Declare `n/a` com justificativa quando a GUI dispensar diálogos de mensagem.

A partir da v13, use o [contrato de mensagens toast](components/toast-messages.md). Registre a aplicabilidade das mensagens transitórias em `gui.md`, os textos localizados em `messages.md` e o comportamento de posição, permanência, fila, anúncio e dispensa no contrato do componente. Use `draft <raiz> --channels gui --components toast-messages` para gerar o template e o vínculo em `gui.md`. Declare `n/a` com justificativa quando a GUI dispensar esse componente.

A partir da v14, use o [método de layouts](components/layouts.md) para descobrir ou projetar composições que se repetem nas jornadas do próprio projeto. Registre navegação e adaptação geral em `gui.md`. Ao adotar ou ajustar `gui.layout-composition`, use `draft <raiz> --channels gui --components layouts` e publique o catálogo com fichas e âncoras estáveis em `components/layouts.md`. Em uma GUI sem composições compartilhadas, registre `n/a` com justificativa e descreva a composição na decisão de GUI ou na especificação da interação. O [Planning Interface Design](../../tlf-sdd-6-planning-interface-design/references/planning-interface-design.md) aplica o layout às interações da feature e encaminha mudanças do contrato compartilhado ao curador.

Para [Telas e janelas](components/layouts.md#telas-e-janelas), decida a incidência por superfície. Priorize esse modelo em fluxos operacionais recorrentes de sistemas de gestão. Registre os modelos próprios que atendem outras jornadas, inclusive quando a mesma aplicação reunir superfícies de naturezas diferentes. O reúso de um layout, o encaixe de uma tela e a adoção da Janela Base são decisões distintas.

A partir da v15, aplique o [contrato da Janela Base](components/base-window.md) às superfícies de trabalho com identidade e estado próprios. Registre em `gui.md` onde elas se aplicam e como são abertas, alternadas e fechadas. Ao adotar ou ajustar `gui.base-window`, use `draft <raiz> --channels gui --components base-window` para gerar o template e o vínculo. Publique `components/base-window.md` com as políticas e verificações e vincule a ficha de layout quando a moldura for compartilhada. Em interfaces sem janelas de trabalho aplicáveis, justifique `n/a`.

A partir da v16, registre `messages.clarity` como obrigatória em `messages.md`. Defina a redação para o público e o vocabulário de cada canal e indique como a pessoa deve compreender a finalidade, as condições e os efeitos relevantes da informação. Vincule as decisões de conteúdo à fonte funcional e use os [critérios de clareza da auditoria](audit.md#clareza-dos-textos-ao-usuário) para definir a verificação. Mantenha a obrigatoriedade nas variações aprovadas e justifique exclusões de escopo na auditoria.

A partir da v17, avalie por superfície a adoção do [modelo de Tela de listagem](components/listing-screen.md) para fluxos operacionais recorrentes. Ao adotar ou ajustar `gui.listing-screen`, use `draft <raiz> --channels gui --components listing-screen` para gerar o template e o vínculo em `gui.md`. Publique `components/listing-screen.md` com a política de consulta, seleção, ações, estados e retorno. Vincule a ficha de layout quando houver composição visual reutilizável. Se o projeto usar apenas listas simples ou composições próprias com requisitos pontuais, justifique `n/a` e documente os comportamentos pertinentes na especificação da interação.

A partir da v18, confira na decisão de `gui.listing-screen` e nas capacidades adotadas a [prioridade do duplo clique](components/listing-screen.md#duplo-clique-na-linha) entre **Alterar** e **Consultar** para o registro clicado.

Ao migrar uma fundação anterior, preserve as decisões e variações aprovadas. Acrescente as linhas e seções aplicáveis à versão vigente e o `iconography.md` se vier da v1. Confira se as decisões das regras revisadas já cobrem o detalhamento. Complete-as ou registre a pendência antes de utilizar o contrato. Publique a nova versão e as alterações necessárias juntas.

## Auxiliar de validação e gravação

Execute o [auxiliar](../scripts/standards.py) com Python 3.11 ou posterior. Resolva o caminho do script a partir do catálogo. Os exemplos usam `<raiz>` para a raiz consumidora.

```text
python -B <script> draft <raiz> --channels gui console
python -B <script> draft <raiz> --channels gui --components data-table picker
python -B <script> validate <raiz>
python -B <script> publish <raiz>
python -B <script> gate <raiz> --plan docs-tlf/planning/<feature>/plan.md
```

`draft` retorna os templates preenchidos com as recomendações para os canais selecionados. Use `--catalog-version` para consultar a versão já adotada. Na v8 ou posterior, `--components` recebe os nomes canônicos sem extensão, inclui os templates dos contratos escolhidos e prepara os vínculos relativos em `gui.md`. Envie à publicação somente os contratos com regras aplicáveis confirmadas como `adopted` ou `adjusted`. No template de cada contrato, dê à capacidade um ID estável, como `largura-da-marcacao`. Em **Estado observado**, use `confirmed` para comportamento demonstrado, `planned` para implementação prevista, `unverified` quando faltar comprovação e `n/a` com a razão da exclusão. Registre a verificação e a origem do estado em cada linha. Para retirar um contrato do escopo vigente, atualize as decisões e remova seu vínculo em `gui.md`. O arquivo anterior pode permanecer como histórico na árvore curada.

`validate` informa `valid`, `missing` ou `invalid` e devolve a revisão do conteúdo. Quando válido, devolve as decisões, os caminhos, a aplicabilidade da iconografia e as capacidades dos componentes aplicáveis. `publish` exige a versão vigente e aceita pela entrada padrão um objeto JSON com `documents` e `expected_revision`. Use em `documents` o mapa de nomes canônicos para o Markdown preparado e em `expected_revision` o valor da última validação, inclusive para recuperar uma fundação incompleta. Para uma árvore nova, use `null`. Valide o resultado devolvido e confirme as gravações.

`gate` lê a tabela de comunicação do plano. Passar `--adoption` identifica a execução de adoção. Um canal novo ou em adoção exige decisões obrigatórias vigentes antes de detalhar a comunicação que depende delas. Um canal existente sem fundação fora da adoção aparece em `legacy_channels` e segue com os contratos vigentes. Quando houver fundação para a comunicação afetada, aplique as decisões obrigatórias correspondentes. A verificação da fundação continua aplicável a relatórios, e-mails e notificações que o plano marque no recorte, inclusive quando o trabalho de Interface Design estiver fora do escopo.

Para canal novo ou adoção, use a versão vigente e resolva as decisões obrigatórias do recorte, incluindo os fundamentos e a iconografia. Em adoção com `N/A` na tabela do plano, registre também a aplicabilidade do catálogo no projeto. Quando o trabalho acrescentar ou alterar ícones, use `iconography_path` para consultar as chaves. Encaminhe à definição do Interaction Standards usos novos, chaves ausentes ou divergências de aplicabilidade.

## Curadoria e resultado

Todos os destinos de gravação do trabalho estão na árvore `docs-tlf/interaction-standards/`. A definição pode gravar os documentos decididos e criar o `AGENTS.md` inicial conforme o [texto de curadoria](../templates/AGENTS.md). A auditoria só grava quando solicitada e usa a árvore `docs-tlf/interaction-standards/audits/<id>/`. Confira o papel ativo e a regra existente antes de qualquer chamada de gravação. O auxiliar confere caminhos absolutos, segmentos de saída e redirecionamentos antes de gravar. Preserve o conteúdo e a codificação de documentos existentes. Encaminhe um conflito de curadoria ao criador. Quando as instruções aplicáveis do projeto consumidor exigirem versionamento, confira qual repositório contém o projeto e limite a operação aos artefatos curados deste trabalho.

Entregue `foundation_ready` com `foundation_path`, `artifact_paths` e `catalog_version` após a conferência. Informe decisões pendentes e sua importância no resumo. Use `needs_creator` para uma decisão ou autorização que permita retomar, `continue` quando houver avanço possível sem resposta e `failed` para impedimento concreto. Depois de uma falha verifique os artefatos efetivamente gravados antes de repetir.
