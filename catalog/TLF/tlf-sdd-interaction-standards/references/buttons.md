# Tipos de botão

Registre a política de botões gerais em `gui.md` a partir do catálogo v6. Mapeie os tipos para os componentes e tokens do projeto.

| Tipo | Finalidade | Padrão |
|---|---|---|
| `primary` | Ação principal da tela | Até um por tela. `Ctrl+Enter` aciona o primário elegível por padrão. |
| `danger` | Ação de risco, como excluir dados | Use o token semântico de perigo, geralmente vermelho. O rótulo explicita a consequência. |
| `default` | Ações gerais do sistema | Use a aparência padrão dos comandos comuns. |

A tela pode ter somente ações gerais ou de risco quando o fluxo dispensar uma ação principal. Uma modal define sua ação principal no próprio contexto e protege a tela de fundo conforme a política de [atalhos](visual-guidelines.md). `Ctrl+Enter` usa o mesmo fluxo de validação e execução do botão visível e respeita permissões, disponibilidade, processamento e composição de texto. Registre as variações aprovadas por plataforma. Para validação corrigível, preserve o padrão de orientar a pessoa ao acionar o botão.

Quando a ação estiver em execução, aplique o [contrato de processamento no acionador](fundamental-components.md#processamento-em-botão-ou-link). Bloqueie a repetição, mantenha o indicador dentro do botão com as mesmas dimensões e ofereça o tooltip de processamento mesmo com a ação desabilitada.

Nos [diálogos de mensagem](components/message-dialogs.md), reserve a confirmação destrutiva à ativação deliberada do botão de perigo e mantenha o atalho de primário restrito ao controle elegível do diálogo.

Toggle buttons, controles de barras de ferramentas e botões sem borda, com ícone, texto ou ambos, seguem contratos próprios de estilo e interação. Registre suas variantes conforme o design system. Preserve a semântica e a identificação acessível da ação.

## Auditoria

Para `gui.button-types`, confira a hierarquia e conte os primários exibidos na mesma tela. Teste `Ctrl+Enter` e compare o destino, a validação e o efeito com o acionamento visível. Quando houver modal, verifique que o atalho permanece no contexto ativo. Confira as ações de risco nos temas aplicáveis e a indicação de consequência no rótulo. Avalie os controles especializados segundo o contrato adotado para cada família.
