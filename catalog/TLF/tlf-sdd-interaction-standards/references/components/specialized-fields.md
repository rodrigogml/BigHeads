# Campos especializados

Registre o tipo de valor, a regra de preenchimento e a fonte do catálogo ou da integração. Use o [contrato comum de campos](../fundamental-components.md) para rótulo, ajuda, erros, foco e estados. Quando houver troca de preferências, vincule preparação, persistência e aplicação à [fundação regional](../fundamentals.md#preferências-regionais).

## CEP

- Use para código postal brasileiro. Receba e publique oito dígitos como texto, incluindo zeros iniciais. Apresente no formato de CEP com hífen fora da edição quando válido. Preserve o rascunho incompleto ou inválido e publique ausência até obter um valor canônico. Valide separadamente a obrigatoriedade. Informe quantos dígitos são necessários e relacione erros ao campo.
- Configure teclado numérico e a pista de preenchimento automático de código postal. Preserve entrada em composição, colagem e rascunho parcial. Valide ao sair e quando o formulário solicitar.
- Exponha a busca de endereço como operação explícita vinculada ao CEP válido quando houver integração. A solicitação entrega o CEP canônico e a identidade do campo. Durante a operação, mostre processamento e bloqueie uma segunda solicitação. Uma falha precisa indicar o que ocorreu e orientar a nova tentativa quando viável.
- A integração decide como oferecer resultados e atualizar o endereço. Registre esse fluxo separadamente, incluindo o tratamento de resultados de uma busca cujo CEP foi alterado durante a espera.
- Em somente leitura, apresente o CEP copiável e retire edição e busca. Desabilitado ou carregando bloqueiam edição, busca e participação.

## Idioma

- Use o catálogo publicado como fonte das alternativas. Cada idioma tem código canônico, nome no próprio idioma, metadados para pronúncia e direção de escrita e disponibilidade. Publique o código selecionado, ou ausência conforme o contrato do formulário. Registre o tratamento de um código salvo que deixe de estar disponível.
- Na variante editável, abra com foco na opção atual habilitada ou na primeira disponível. Setas e Home/End navegam, Enter ou Espaço confirma e Escape fecha e devolve foco ao acionador. Preserve o nome apresentado quando houver bandeira ou outro ícone.
- Em somente leitura, mantenha o nome legível, focável e copiável. Retire menu, acionador e decoração de escolha. Vincule a mudança à preparação dos recursos e ao momento de aplicação efetiva. A seleção no formulário altera a proposta de idioma.

Para um comando que altera o idioma da interface fora do fluxo de formulário, use [Seleção de idioma](language-selection.md).

## Região

- Use o catálogo publicado de perfis regionais para números, moeda e dados temporais. Apresente os nomes reconhecíveis pelo usuário e publique o código canônico da região selecionada. Preserve idioma e fuso como preferências independentes. Declare o comportamento de códigos inválidos, indisponíveis e previamente salvos.
- Reutilize a navegação, os vínculos acessíveis e os estados do seletor de idioma. Em somente leitura, mantenha o nome do perfil copiável e retire os controles de seleção. Valide obrigatoriedade, disponibilidade e regras adicionais sobre o código, conforme o formulário.
- Registre quando a alteração passa de proposta para preferência efetiva e como a interface atualiza a apresentação regional preservando os valores e rascunhos.

## Critérios de aceitação

- Teste CEP com zero inicial, vazio, parcial e inválido. Quando houver busca, verifique ação após entrada válida, processamento, falha e tratamento conforme a política de atualização de endereço.
- Exercite seleção por teclado, restauração de foco, erro acessível e somente leitura. Inclua uma opção anteriormente salva e agora indisponível.
- Altere só a região e confira formatação sem modificar idioma ou fuso. Altere só o idioma e confira nomes, pronúncia, direção e preservação das outras preferências.
