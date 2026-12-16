# Mensagens toast

Use este contrato para `gui.toast-messages`. Um toast é uma mensagem breve da interface em que a pessoa pode continuar o que está fazendo. Registre em `gui.md` os tipos e as superfícies aplicáveis. Mantenha os textos localizados em `messages.md` e registre no contrato do componente a posição, a duração, a fila e a dispensa.

## Tipos e uso

| Tipo | Quando usar | Exemplo |
|---|---|---|
| Sucesso (`success`) | Uma ação direta da pessoa foi concluída e seu resultado está confirmado. | **Cadastro salvo.** |
| Informação (`info`) | Um acontecimento geral ou de segundo plano merece ser comunicado e permite que a pessoa continue. | **O relatório agendado está pronto.** |

Enquanto uma ação estiver em execução, aplique o [padrão de carregamento](../fundamental-components.md#carregamento-e-processamento) do acionador ou da região. Trate erros, alertas e pedidos de correção no contexto afetado. Use um [diálogo de mensagem](message-dialogs.md) quando uma decisão precisar interromper o fluxo.

## Posição e responsividade

- Posicione sucesso no topo central e informação no canto superior do fim da linha, à direita em uma interface da esquerda para a direita e à esquerda na direção inversa. Quando houver barra superior, ancore a informação abaixo dela e acompanhe sua altura real, inclusive após redimensionamento ou quebra de linha.
- Sobreponha o toast ao conteúdo sem deslocar o layout. Respeite as bordas úteis da tela e preserve o alcance dos comandos da interface. Permita a quebra do texto dentro da faixa disponível.
- Quando as áreas dos dois tipos puderem se sobrepor, use uma faixa única. Preserve a mensagem em exibição. Se uma mudança de tamanho produzir sobreposição com as duas já visíveis, mantenha a que estiver em foco ou, na ausência de foco nelas, a que entrou primeiro. Suspenda a outra e preserve seu lugar na fila. Ao liberar a faixa, escolha a próxima mensagem pela ordem de chegada entre as filas.

## Duração e fechamento

- Para a saída automática, use pelo menos **3 segundos** de permanência a partir do fim da entrada. Conte apenas o tempo em que a mensagem ativa puder ser lida. Exclua o tempo em fila ou encoberto. Com movimento reduzido, apresente a mensagem sem animação e conserve a permanência mínima.
- Autorize a saída automática depois de uma interação com a interface enquanto o toast estiver visível. Se a interação ocorrer antes dos 3 segundos, aguarde o mínimo. Sem interação, mantenha a mensagem visível. Suspenda a saída automática enquanto a pessoa mantiver o foco ou o ponteiro sobre o toast.
- Ofereça um único controle de dispensa com nome acessível e foco visível. Permita chegar a ele com `Tab` e dispensar por clique, toque, `Enter` ou `Espaço`. A dispensa explícita é imediata, inclusive durante o tempo mínimo. Se o toast for dispensado com foco e o contexto ativo permanecer, devolva o foco a um destino válido naquele contexto. Se uma modal tiver assumido o contexto, preserve o destino de foco da modal.

## Fila, anúncios e modais

- Mantenha uma fila por tipo, na ordem de emissão, com um toast ativo de cada tipo quando houver espaço. Ao iniciar a saída, retire a mensagem anterior da interação e dos anúncios. A próxima pode começar a entrar nessa transição. Cada toast inicia com sua própria contagem e seu próprio estado de interação. Uma interação com o toast anterior fica restrita àquela mensagem.
- Anuncie cada mensagem uma vez, de forma não interruptiva para tecnologia assistiva. Ao apresentar uma mensagem da fila, preserve o foco no controle em uso. Ao trocar o idioma da interface, mantenha o texto já emitido no idioma em que foi apresentado e atualize os rótulos do controle de dispensa.
- Preserve a prioridade de uma modal ativa sobre o foco e os atalhos. Adie a apresentação e o anúncio de novos toasts enquanto eles ficarem encobertos. Se uma mensagem já estiver visível quando for encoberta pela modal, suspenda a contagem e retome-a quando voltar a ficar disponível, preservando o anúncio já realizado.

## Critérios de aceitação

1. Confirme uma ação direta, mantenha outra em processamento e provoque uma falha corrigível. Confira o toast de sucesso somente após a confirmação, o indicador no acionador durante a espera e a orientação no contexto da falha. Gere um evento de segundo plano e confira o tipo informação.
2. Emita duas mensagens do mesmo tipo e uma do outro. Verifique a ordem por tipo, uma mensagem ativa em cada área quando houver espaço e a sequência por ordem de chegada na faixa única. Reduza a largura e altere a altura da barra superior. Confira o alinhamento nas duas direções da interface e o acesso aos comandos.
3. Interaja antes do fim dos 3 segundos e confirme a permanência mínima contada do fim da entrada. Em outra mensagem, aguarde sem interagir e confirme que permanece. Teste a pausa com foco e ponteiro, o encerramento automático e a ausência de saída herdada pela mensagem seguinte. Repita com movimento reduzido.
4. Dispense uma mensagem antes do mínimo por ponteiro e pelo teclado, em aberturas independentes. Confira o foco inicial da interface, o alcance do controle por `Tab`, a dispensa por `Enter` e `Espaço`, o retorno a um destino válido quando pertinente e um único anúncio por mensagem. Troque o idioma com um toast visível e verifique o texto emitido e os rótulos do controle.
5. Abra uma modal durante a espera, emita outra mensagem enquanto a modal estiver ativa e feche a modal. Confira a prioridade do foco e dos atalhos, a suspensão e a retomada do tempo da mensagem encoberta e a apresentação e o anúncio da mensagem pendente apenas quando houver área disponível.
