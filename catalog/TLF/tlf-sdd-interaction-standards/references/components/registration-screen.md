# Tela de Cadastro

Adote `gui.registration-screen` por superfície quando operações recorrentes de cadastro precisarem de um padrão comum de modos, rascunhos e saída, como em ERPs e sistemas de gestão. O modelo pode ocupar uma página ou a área útil de uma janela. Em `gui.md`, registre o recorte das superfícies que adotam o modelo ou justifique `n/a` quando nenhuma o adotar. Nas superfícies com formulários simples, use os contratos pertinentes. Use a [ficha de layout](layouts.md#telas-e-janelas) para registrar as regiões e suas variantes.

## Modos e identidade

Dê à operação um título localizado e um nome acessível, como **Alterar endereço**. A página ou janela conserva a identificação da superfície. Vincule cada instância ao modo, à identidade do registro ou do rascunho, ao contexto autorizado e à versão dos dados quando aplicável. Defina na especificação da funcionalidade os modos oferecidos, os dados iniciais, as permissões, os valores que podem ser copiados e o destino após conclusão.

| Modo | Comportamento padrão |
|---|---|
| **Inserir** | Abra um rascunho novo, com **Salvar** e **Cancelar**. |
| **Duplicar** | Abra um rascunho com identidade própria e copie apenas o que o domínio autorizar. **Salvar** cria um novo registro e preserva o original. **Cancelar** segue a política de descarte do rascunho. |
| **Alterar** | Mantenha a identidade do registro e a revisão usada para iniciar a edição. **Salvar** solicita a alteração desse registro. Em conflito, preserve o rascunho autorizado e oriente a resolução. |
| **Consultar** | Mostre os valores em somente leitura, com **Fechar**. Recuse a submissão por gesto, teclado e chamadas programáticas. |

## Formulário, regiões e foco

- Use um único fluxo de [Formulário](form.md) para validar e submeter o cadastro. **Salvar** e o [atalho primário](../buttons.md), quando elegível, passam pela mesma validação e solicitam a mesma operação. A funcionalidade revalida modo, identidade, revisão, contexto e permissões antes de persistir.
- Use seções para leitura ou preenchimento contínuo e [abas](tabs.md) para áreas independentes que mereçam espaço próprio. Preserve valores, validações e rascunhos ao mudar de região. Distinga um campo participante oculto pela apresentação de um campo excluído da operação. Quando um erro apontar para um campo oculto, revele sua região e, quando estiver disponível, mova o foco para o campo. Se o alvo tiver desaparecido, leve o foco ao resumo ou a outro destino útil.
- Declare o foco inicial por modo. Use como ponto de partida o primeiro campo elegível quando a pessoa precisar começar a digitar e o título da operação quando a leitura ou a compreensão do contexto vier primeiro. Mantenha comandos e conteúdo focado alcançáveis com zoom, teclado virtual e altura reduzida. Defina na ficha de layout qual região rola e como alcançar as ações quando couber pouco conteúdo na área visível.

## Coleções relacionadas

- Dê identidade estável aos itens confirmados e em edição. Use identidade temporária para um item ainda sem identificador persistido. Relacione valores, erros e foco à identidade, preservando-os ao mudar a ordem de apresentação. Escolha o [editor de coleção](collection-editor.md), o [repetidor](repeater.md) ou outra composição conforme a tarefa.
- No rascunho conjunto, **Confirmar item** incorpora a proposta ao cadastro e **Cancelar item** descarta apenas a proposta daquele item. **Salvar cadastro** persiste o conjunto. Se uma coleção tiver gravação independente, declare quando a gravação acontece, o que o cancelamento afeta e como comunicar o resultado de cada ação.
- Quando houver uma edição de item pendente, encaminhe a pessoa à proposta para confirmar ou descartar antes de salvar ou sair do cadastro. Preserve as demais alterações do rascunho.

## Gravação, descarte e retorno

- Distinga carregamento, validação, gravação em andamento, falha confirmada, conflito e resultado incerto. Aplique as regras de [carregamento e processamento](../fundamental-components.md#carregamento-e-processamento). Durante a gravação, impeça envios concorrentes. Em falha ou conflito, preserve o rascunho autorizado e indique o próximo passo. Comunique sucesso após confirmação. Se o resultado for incerto, verifique o efeito antes de oferecer nova tentativa.
- Ao sair com alterações por salvar, use o [diálogo de descarte](message-dialogs.md#confirmação-cancelamento-e-processamento). Vincule a confirmação ao contexto e à revisão vigente do rascunho, incluindo as coleções. Se o rascunho mudar durante a confirmação, peça nova decisão. **Continuar editando** preserva os valores e recupera um foco útil. Quando a tela estiver hospedada em uma [Janela Base](base-window.md), siga também a política de fechamento da janela.
- Defina o destino após salvar, cancelar ou fechar. Quando a origem for uma [Tela de listagem](listing-screen.md), aplique seu contrato de retorno e, onde couber, a [regra de entrada por duplo clique](listing-screen.md#duplo-clique-na-linha). Recupere filtro, página, posição e foco conforme a jornada e preveja um destino de foco quando o acionador original já estiver indisponível.

Quando a superfície adotar [Gestão de Cadastros](registration-management.md), vincule as políticas de duplicação e de retorno à lista ao contrato da jornada do projeto.

## Verificação

Registre cada comportamento aplicável em **Capacidades** com cenário, resultado esperado e evidência.

1. Abra os modos adotados e confira título, ações e identidade. Em **Duplicar**, edite e salve a cópia. Verifique a nova identidade e a preservação do original. Em **Consultar**, tente submeter pelos acionadores, pelo teclado e pela via programática disponível. Confirme que os dados persistidos permanecem intactos.
2. Edite valores em regiões diferentes e provoque um erro de validação em aba ou seção oculta. Confira a revelação, o foco e a preservação dos valores. Repita por **Salvar** e pelo atalho elegível. Exercite altura reduzida, zoom e teclado virtual conforme a plataforma para verificar o alcance das ações.
3. Abra a edição de um item de coleção e tente salvar e sair do cadastro. Confira as opções de resolver a proposta, a identidade do item e o efeito de cancelar, confirmar e gravar conforme a política da coleção.
4. Provoque uma edição com versão superada, uma falha e uma gravação de resultado incerto. Confira a recuperação do rascunho, o bloqueio de envios concorrentes e a verificação do efeito antes de repetir. Revogue a autorização durante o fluxo e verifique que as ações respeitam a autorização vigente.
5. Confirme o descarte de um rascunho e repita alterando o rascunho antes de responder ao diálogo. Verifique a revalidação e a opção de continuar editando. Ao retornar à origem, confira a posição, o foco e os critérios recuperados quando aplicáveis. Repita com o acionador original indisponível.
