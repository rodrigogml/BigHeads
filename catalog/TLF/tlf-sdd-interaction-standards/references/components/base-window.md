# Janela Base

Use `gui.base-window` quando o projeto adotar superfícies de trabalho com identidade e estado próprios. Registre em `gui.md` quais superfícies usam janelas e vincule o contrato adotado. Descreva a moldura, as regiões, a aparência e a adaptação no [layout do projeto](layouts.md). O contrato da Janela Base define identificação, abertura, ativação e fechamento.

## Identificação, área útil e responsabilidades

- Dê à instância identidade estável e título localizado com nome acessível. Atualize a identificação ao trocar de idioma, preservando a instância e o trabalho. O projeto decide quando usar ícone ou subtítulo e como distinguir janelas de registros ou contextos diferentes. Use início e fim lógicos conforme a direção de escrita. Em largura reduzida, preserve o título completo para tecnologia assistiva e mantenha o comando **Fechar** alcançável.
- A janela identifica e delimita a superfície. A tela usa o corpo disponível e controla seus recuos, conteúdo e rolagem sem encobrir o cabeçalho. A moldura solicita ações. O conteúdo informa o estado do trabalho. A coordenação da aplicação decide abertura, ativação e fechamento. Cabeçalho, lista de janelas e atalhos autorizados encaminham a mesma solicitação de fechamento.

## Abertura, alternância e foco

- Declare se reabrir um destino ativa uma instância existente ou cria outra e como destino, registro e contexto determinam essa escolha. Associe cada pedido de abertura ou atualização à instância e ao contexto corretos. Aplique respostas somente enquanto o pedido e o contexto estiverem vigentes. Se a abertura falhar, preserve a área de trabalho em uso e informe o próximo passo.
- O sistema pode preparar recursos antes de abrir ou abrir com uma área de conteúdo em espera. Durante a espera, aplique o [contrato de carregamento](../fundamental-components.md#carregamento-e-processamento) à região ou ação pertinente.
- Ao alternar entre janelas abertas, preserve rascunho, seleção e posição de leitura conforme a tarefa. O foco e os [atalhos](../visual-guidelines.md#atalhos-de-teclado) seguem o contexto ativo. Retire janelas ocultas da navegação por teclado. Declare o foco inicial e de retorno. Ao fechar, devolva o foco ao acionador ainda válido ou a outro destino útil do contexto atual.
- Para [diálogos de mensagem](message-dialogs.md), declare se o bloqueio abrange a janela ou a aplicação. Aplique o contrato de retorno do foco ao concluir. `Escape` segue o contexto ativo. Fechar a janela por atalho é uma decisão do sistema.

## Fechamento e proteção do trabalho

| Situação | Comportamento esperado |
|---|---|
| Sem alterações por salvar e sem operação pendente | Permita o fechamento direto quando disponível. Encaminhe o foco ao destino definido para a superfície. |
| Alterações por salvar | Peça confirmação explícita de descarte, com **Continuar editando** como saída segura. Cancelar preserva o rascunho. A confirmação vale para a instância, o contexto e a revisão informados. Se houver edição após a abertura da confirmação, reavalie o descarte antes de fechar. |
| Operação em andamento ou com resultado incerto | Quando fechar comprometer o acompanhamento, mantenha a janela aberta e explique como prosseguir. Permita continuidade em segundo plano apenas se o sistema puder acompanhar e comunicar o resultado depois do fechamento. Para gravação incerta, verifique o resultado antes de oferecer nova tentativa. |
| Saída solicitada ou troca de contexto | Considere as janelas afetadas. Preserve o trabalho até a confirmação da transição. Se a transição falhar, mantenha o trabalho disponível. |
| Expiração de sessão ou perda de acesso | Aplique a política de segurança e recuperação do sistema ao contexto afetado. Enquanto a autorização estiver indisponível, mantenha o conteúdo protegido fora da visualização e do foco. Comunique o resultado de operações já enviadas apenas quando houver evidência do estado efetivo. |
| Recarga ou fechamento da aba em aplicações web | Defina quando aplicar a proteção nativa disponível. Considere também formas de encerramento em que ela possa ficar indisponível na política de recuperação de rascunhos. |

## Decisões do sistema

Declare onde há janelas de trabalho, quantas instâncias cada destino admite e como elas se distinguem, aparecem e alternam. Defina a moldura e seus controles, as opções de mover, redimensionar ou maximizar quando aplicáveis, a preparação de recursos, os atalhos e os destinos de foco. Registre os limites de recuperação de rascunho e de acompanhamento de operações em segundo plano. Encaminhe as decisões visuais ao catálogo de layouts e aplique-as no desenho de interface de cada feature.

## Verificação

1. Abra o mesmo destino e confirme o comportamento de instâncias escolhido. Simule falha e resposta tardia após fechamento ou troca de contexto. Confira se a janela ativa e o trabalho em uso são preservados.
2. Alterne entre janelas com rascunho e seleção. Confira a posição de leitura, o destino do foco e a ausência de acionamento em uma janela oculta. Teste título, área útil e **Fechar** na menor largura e no zoom previstos. Se houver troca de idioma, confirme atualização do título preservando a instância.
3. Feche uma janela limpa. Em outra, altere dados e cancele o descarte. Depois, mude o rascunho durante a confirmação e verifique a reavaliação pela revisão atual. Teste os caminhos de fechamento aplicáveis e o foco após a saída.
4. Exercite operação pendente e gravação de resultado incerto. Conforme a política do projeto, confira o motivo do bloqueio ou o acompanhamento após o fechamento. Verifique a reconciliação antes de retentar e o retorno do foco após um diálogo.
5. Quando aplicável, simule falha de troca de contexto, perda de acesso e recarga sem proteção nativa. Confira quais janelas são afetadas e o comportamento de segurança e recuperação declarado.
