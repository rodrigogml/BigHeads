# Gestão de Cadastros

Adote `gui.registration-management` nas superfícies que compartilham a jornada de localizar, consultar, manter registros e voltar à listagem, como em ERPs e sistemas de gestão. Registre as superfícies e os tipos de registro atendidos. Em `gui.md`, justifique `n/a` quando nenhuma superfície adotar a jornada compartilhada. Uma página ou a área útil de uma janela pode hospedar o fluxo. Vincule a [ficha de layout](layouts.md) para composições visuais compartilhadas e a especificação da interação para composições próprias da funcionalidade.

## Entrada, ações e destinos

| Ação ou entrada | Destino padrão |
|---|---|
| **Entrada habitual** | Abra a [Tela de listagem](listing-screen.md) no contexto autorizado para o tipo de registro. |
| **Consultar** | Abra os detalhes do registro na listagem quando forem suficientes. Documente uma variante de consulta completa em somente leitura quando a tarefa exigir. |
| **Inserir**, **Duplicar** ou **Alterar** | Abra a [Tela de Cadastro](registration-screen.md) no modo correspondente, preferencialmente na mesma área de trabalho. Encaminhe o ID do registro nos modos que partem de um registro existente. |
| **Entrada direta** | Se houver um link direto ou outro ponto de entrada, valide o modo, o registro e o contexto autorizado. Defina um destino de saída útil para quem chegou sem contexto de listagem. |

- Preserve o ID do registro acionado e o contexto de retorno em cada transição. Siga a [prioridade do duplo clique da listagem](listing-screen.md#duplo-clique-na-linha). Com **Alterar** disponível, abra o cadastro para o ID clicado. Com edição indisponível e **Consultar** disponível, abra a consulta desse ID. Preserve as demais marcações.
- Na página ou [Janela Base](base-window.md) adotada, preserve a identificação da área de trabalho. A tela identifica a operação e usa seu próprio contrato de apresentação e validação. A funcionalidade decide dados, permissões e efeitos no domínio, inclusive para entradas diretas e ações iniciadas por teclado.

## Duplicação e vínculos

- Abra **Duplicar** como rascunho independente preenchido com os dados permitidos. Gere novas identidades para o novo registro e para cada item que lhe pertencer após **Salvar**. Reconstrua na cópia os vínculos internos entre os novos itens e o novo registro. Preserve o original e seus vínculos de posse.
- Reaproveite referências a registros externos apenas quando previstas na política de cópia e autorizadas no contexto atual. Preserve vínculos recebidos com seus proprietários. A funcionalidade define quais campos são copiados ou reiniciados, incluindo códigos únicos, estado inicial, anexos e relações. Revalide essas decisões ao gravar a cópia.

## Exclusão, ativação e inativação

- Declare disponibilidade, permissões e efeitos de **Excluir**, **Ativar** e **Inativar** por tipo de registro e estado. Quando houver ação em lote, registre alcance, elegibilidade do conjunto e política para resultados parciais. Use o [contrato de comandos da listagem](listing-screen.md#comandos-confirmação-e-resultado) e o [contrato de diálogos](message-dialogs.md#confirmação-cancelamento-e-processamento) para confirmar a consequência conforme a ação, revalidando IDs, revisões, contexto e autorização antes de executar.
- Se uma regra impedir a exclusão, informe a causa e a próxima ação disponível. Quando a inativação for permitida, ofereça **Inativar** como uma nova ação explícita, com a consequência e a confirmação que lhe correspondem.

## Saída e retorno à listagem

- Após **Salvar** confirmado, **Cancelar** concluído ou **Fechar** na consulta, retorne à origem prevista. Antes de sair do cadastro, resolva itens pendentes e aplique o descarte à revisão vigente do rascunho conforme a Tela de Cadastro. Se a pessoa continuar editando ou a gravação falhar, preserve o trabalho elegível e informe o próximo passo. Quando houver janela, sair da operação e fechar a janela seguem os respectivos contratos.
- Ao retornar à listagem, recupere os filtros, a ordenação, a página, as marcas ainda elegíveis, a posição e o foco conforme a jornada. Reconcilie o resultado com a consulta atual e os efeitos confirmados da ação. Se o registro sair dos resultados ou o acionador ficar indisponível, preserve os critérios e mova o foco para um destino útil, como a linha vizinha ou o título da lista.
- Se a gravação tiver sido confirmada e a atualização da listagem falhar, comunique a gravação concluída e a falha da atualização separadamente. Preserve o contexto recuperado e ofereça nova tentativa apenas para a consulta.

## Verificação

Registre cada comportamento aplicável em **Capacidades** com cenário, resultado esperado e evidência.

1. Abra a jornada pela listagem e, quando houver, por uma entrada direta. Confira os destinos, a autorização e o retorno. Com outra linha marcada, dê duplo clique em um registro disponível para **Alterar** e em outro que aceite apenas **Consultar**. Confira o ID e as marcas preservadas.
2. Duplique um registro com itens próprios, vínculo interno e associação externa autorizada. Confira a nova identidade da raiz e dos itens, o vínculo à cópia, o reaproveitamento permitido e a integridade do original. Exercite também o cancelamento do rascunho e uma associação externa inelegível.
3. Tente excluir um registro cuja regra de negócio impeça a ação. Confira a explicação e, quando disponível, a inativação como ação explícita. Altere a elegibilidade ou a autorização durante a confirmação e verifique a revalidação antes de qualquer efeito.
4. Volte com um item ou rascunho pendente e verifique proteção e descarte pela revisão vigente. Salve uma alteração que tire o registro dos resultados e confira filtros, ordenação, página, marcas, posição e foco ainda aplicáveis.
5. Confirme a gravação e simule falha ao atualizar a listagem. Confira a comunicação dos dois resultados, a preservação do contexto e a nova tentativa restrita à consulta.
