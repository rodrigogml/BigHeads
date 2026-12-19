# {{title}}

[Interface gráfica](../gui.md) · [Fundação de interação](../foundation.md)

Regras relacionadas no catálogo. {{rule_ids}}.

## Índice de layouts

| Layout | Finalidade | Superfícies e features | Estado observado | Fonte ou evidência |
|---|---|---|---|---|

<!-- Registre os layouts do projeto. Para cada ficha, use um link local no formato [Nome do layout](#identificador-do-layout). Exponha o uso observado ou previsto e sua evidência. -->

## Fichas de layout

<!-- Repita a ficha para cada composição registrada no índice. Use um identificador único e estável no título de nível três. Separe os termos por hífen e use letras minúsculas ASCII e dígitos em cada termo. Preserve o identificador quando o nome de apresentação mudar. -->

### identificador-do-layout

**Nome de apresentação** — [Nome do layout]

#### Finalidade e adoção

<!-- Identifique as tarefas recorrentes, as superfícies, o motivo de reúso e suas evidências. Registre as situações que o layout cobre e use as variantes para mudanças previstas que mantenham a finalidade. -->

#### Encaixe da tela e responsabilidades

<!-- Preencha esta seção quando a composição adotar Telas e janelas. Nos demais casos, retire a seção da ficha. Indique se a área útil é de uma página ou de uma janela e, quando aplicável, vincule a Janela Base e a ficha da moldura. Registre as telas usadas no fluxo e a divisão de responsabilidades pela área útil e pelo fechamento, pelas regiões, ações e rolagem da tela e pelos dados, permissões, validações e operações da feature. Distinga os títulos e comandos da moldura dos da tarefa. -->

#### Regiões e montagem

| Região | Responsabilidade e conteúdo aceito | Condição de presença | Comportamento na ausência |
|---|---|---|---|

<!-- Inclua um esquema quando útil. Identifique quem monta o layout, quem fornece conteúdo e comandos e quem controla rolagem, foco, navegação e fechamento quando aplicável. Referencie os padrões visuais próprios do projeto. -->

#### Adaptação e estados

<!-- Registre disposição, ordem de leitura, responsável pela rolagem, foco e acesso às ações por condição de uso. Defina onde aparecem carregamento, vazio, erro e mensagens, preservando a composição das demais regiões. Em transições entre telas, indique como recuperar filtro, seleção, posição, foco e rascunho quando pertinentes. -->

<!-- Vincule as condições da matriz de responsividade em gui.md. Em formulários, diálogos e prompts com entrada de texto em celulares e tablets, indique qual região rola na área restante com o teclado virtual aberto e como alcançar campos e comandos. -->

#### Integração e exemplos

<!-- Esta seção serve como manual de uso da composição reutilizável. Vincule a origem, versão, dependências e API pública reais. Indique padrões, práticas de adoção, acessibilidade e, quando disponível, a demonstração interativa. Use as demais seções da ficha para os detalhes já cobertos. -->

<!-- Registre pontos de extensão, configurações e eventos quando houver contrato público. Em modelos de tela, indique como as ações encaminham intenções à feature e como a tela recebe os resultados. Distinga implementado, planejado e sem evidência. Inclua um exemplo mínimo e seu resultado esperado. Acrescente uma variante quando esclarecer outro comportamento. -->

#### Cenários de verificação

<!-- Descreva as condições e o resultado esperado em um fluxo representativo. Inclua, conforme a ficha, uma região opcional ausente, estados normal, carregando, vazio e erro, largura reduzida e retorno com foco e rolagem. Para Telas e janelas, confira a separação dos controles da moldura e da tarefa. Compare usos do modelo quando houver reúso. Vincule as evidências e registre os resultados em Capacidades. -->

## Capacidades

| Regra | ID da capacidade | Estado observado | Decisão efetiva | Verificação | Evidência ou justificativa |
|---|---|---|---|---|---|

<!-- Use gui.layout-composition. Dê uma identidade estável a cada comportamento verificável e associe-o à ficha pertinente, como identificador-do-layout-rolagem. Use confirmed, planned, unverified ou n/a com a evidência ou justificativa. -->
