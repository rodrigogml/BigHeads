# Seleção de idioma

Use este contrato para `gui.language-selection` quando uma pessoa puder alterar o idioma da interface por um seletor global. Registre as superfícies e o escopo de aplicação, como uma área pública, a sessão atual ou a conta. A edição de uma preferência dentro de formulário segue o [campo de idioma](specialized-fields.md#idioma). Use a [política de internacionalização](../fundamentals.md#internacionalização) e as [preferências regionais](../fundamentals.md#preferências-regionais) para definir catálogo, traduções, idioma inicial e precedência.

## Opções e apresentação

- Use o catálogo de idiomas publicados com um código canônico, nome no próprio idioma, escrita, direção e disponibilidade por opção. Vincule o nome à semântica de idioma e direção da plataforma. Uma opção pode ter nome localizado secundário. Trate o ícone como complemento ao nome acessível. Declare o comportamento para valores ausentes, desconhecidos ou despublicados. Abrir o seletor preserva o idioma efetivo e uma opção indisponível exige uma nova escolha válida para mudar de idioma.
- O acionador mostra o idioma efetivo e fornece um nome acessível para a ação de alterá-lo. Recomende nome nativo visível quando houver espaço. Em modo compacto, preserve o nome acessível do idioma e mantenha a lista de opções legível e alcançável. Use identidades próprias para cada instância. Instâncias que atuam no mesmo escopo mostram o mesmo idioma efetivo.
- Em somente leitura, apresente o nome como texto legível e copiável. Quando a seleção estiver indisponível, identifique o idioma efetivo e a condição que impede a troca. Desabilitação ou processamento bloqueiam novas ativações enquanto aplicáveis.

## Abertura, escolha e foco

- Anuncie o estado aberto ou fechado e vincule o acionador à lista. Ao abrir, leve o foco à opção efetiva, se disponível, ou à primeira opção habilitada. Setas, `Home` e `End` navegam entre opções habilitadas. `Enter` e `Espaço` confirmam uma escolha. A navegação mantém o idioma efetivo até a ativação. A escolha também deve funcionar por ponteiro e toque onde suportados.
- Feche com `Escape` e devolva o foco ao acionador. Ao sair com `Tab` ou clicar fora, preserve o destino da navegação. Ao confirmar, preserve um foco útil enquanto a interface é atualizada. Em uma lista longa, revele a opção focada pela rolagem da lista. Adapte o painel à largura e à altura disponíveis, com alinhamento conforme a direção de escrita.
- Distinga o código efetivo da intenção de escolher. O seletor comunica o código confirmado ao responsável pela aplicação da preferência. Se for possível acionar a opção atual para recuperar uma aplicação anterior, declare essa intenção e seu efeito separadamente da mudança de código.

## Aplicação e persistência

- Registre a hierarquia entre escolha de sessão, preferência da conta e padrão do contexto quando houver mais de uma fonte. Durante a troca, distinga a opção solicitada, a preferência confirmada no armazenamento e o idioma efetivamente usado. Indique processamento no controle que iniciou a troca e preserve o foco e a interface utilizável no idioma efetivo durante a preparação. Siga o [contrato de carregamento](../fundamental-components.md#carregamento-e-processamento) e use bloqueio da janela apenas quando a operação exigir exclusividade.
- Prepare as traduções e os recursos necessários antes de publicá-los. Se a preferência for apenas local, recomende aplicação após a preparação e persistência no escopo acordado. Se o idioma for uma preferência da conta, recomende preparar os recursos, confirmar a gravação e aplicar a preferência confirmada. Declare barreiras adicionais, como recarga confirmada, conforme o projeto.
- Ao aplicar, atualize as superfícies que compartilham a preferência, inclusive rótulos, nomes acessíveis e direção de escrita. Preserve valores, rascunhos, identidades e foco pertinente. Mantenha localidade de formatação, moeda e fuso como decisões independentes. Para mensagens que já estiverem visíveis, siga a política registrada em `messages.md`.

## Falhas e mudanças de contexto

- Se a preparação falhar, preserve o idioma efetivo e indique como tentar novamente. Se a gravação for recusada, informe a causa aplicável e proteja o estado já confirmado. Quando a preferência for salva e a aplicação falhar, informe os dois estados e permita tentar a aplicação da preferência já salva.
- Se o resultado da gravação for incerto, consulte a preferência confirmada antes de oferecer nova gravação. Em caso de divergência, mostre o valor confirmado e o próximo passo ou peça uma nova escolha explícita. Quando o armazenamento local estiver indisponível, informe o alcance da escolha que continuar valendo durante a sessão.
- Associe respostas ao contexto da sessão e à intenção vigente. Descarte respostas superadas para atualização da interface. Se uma gravação anterior puder ter sido concluída, reconcilie o estado persistido sem aplicar o idioma de uma intenção superada. A troca de conta ou contexto invalida operações da sessão anterior.

## Critérios de aceitação

1. Abra o seletor nos tamanhos aplicáveis e com as direções de escrita suportadas. Verifique nome do acionador, nomes nativos, opção efetiva, navegação, escolha por teclado e toque, opção indisponível e retorno de foco. Abra duas instâncias e confirme a atualização consistente.
2. Troque o idioma com um formulário em edição e uma preferência regional distinta. Verifique textos, nomes acessíveis, direção, dados e rascunho preservados e a independência da localidade e do fuso.
3. Exercite falha de preparação, armazenamento indisponível, gravação recusada, preferência salva com aplicação falha e resultado incerto conforme o escopo adotado. Confira a diferença entre o valor salvo e o efetivo e a ação de recuperação oferecida.
4. Atrase uma resposta, troque a opção solicitada ou encerre o contexto antes de recebê-la. Confira o descarte para a interface, a reconciliação quando necessária e a ausência de reenvio automático da gravação.
