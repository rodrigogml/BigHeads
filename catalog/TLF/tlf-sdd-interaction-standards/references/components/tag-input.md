# Entrada de tags

Use quando a pessoa puder montar, revisar ou copiar uma sequência de valores curtos em um campo. A entrada recebe uma coleção ordenada de itens com identificadores estáveis, um rascunho de texto e uma regra de reconhecimento. A saída distingue a coleção atualizada do trecho que permanece em edição.

## Reconhecimento e identidade

- Declare como se completa cada valor, incluindo separadores ou confirmação explícita, e quais valores e duplicatas a regra de domínio admite. Reconheça os itens completos consecutivos desde o início do rascunho. Preserve o sufixo incompleto ou recusado para correção. A mesma regra interpreta texto digitado e colado.
- Atribua identidade nova a cada item criado ou copiado. A identidade acompanha o item ao reordenar. O rótulo pode depender da posição ou dos vizinhos. Para cópia e transferência, use o valor canônico, preservando a separação entre ele e a apresentação.
- Associe rótulo, ajuda e erro ao campo. Na variante incorporada, referencie o rótulo externo. Cada comando de remoção tem nome acessível que identifica o item. Validações do domínio seguem o contrato de [formulário](form.md).

## Seleção, edição e transferência

- Clique seleciona um item. Ctrl ou Cmd com clique alterna itens sem perder a seleção de texto. Shift com clique seleciona o intervalo inclusivo a partir da âncora.
- No início do trecho editável, a seta em direção às tags alcança a coleção. Setas e Home/End percorrem as tags, Shift amplia o intervalo, a digitação retorna à edição e Escape cancela a seleção de tags. Delete remove as tags selecionadas e mantém o foco lógico na próxima ou anterior disponível. Backspace remove a tag imediatamente anterior ao cursor.
- Preserve a cópia nativa quando só houver texto selecionado. Quando texto e tags estiverem selecionados, Ctrl ou Cmd+C copia os valores canônicos das tags junto com o texto marcado na ordem visual.
- Arraste no mesmo campo reordena por identidade. Arraste entre campos copia para a posição de destino e preserva a origem. O destino interpreta o valor com sua própria regra. Quando a cópia não for inteiramente reconhecida, preserve o conteúdo como texto no destino. Texto comum entra no ponto do cursor da área de edição.
- Com largura reduzida, mantenha tags e texto na mesma faixa e revele a seleção e o cursor. Os controles laterais de revelação ocupam a face interna do campo e só aparecem enquanto houver conteúdo naquela direção. Preserve acesso por teclado e toque.
- Em somente leitura, exponha todas as tags como texto selecionável e copiável e retire edição, remoção e arraste. Em indisponibilidade, bloqueie a interação do campo. Aplique a [política comum de estados](../fundamental-components.md).

## Critérios de aceitação

- Digite ou cole vários valores completos seguidos de um trecho parcial. Confira coleção, rascunho e a política aprovada de duplicatas.
- Selecione tags e texto e compare a cópia com os valores canônicos. Use teclado para percorrer, cancelar e remover mantendo uma posição útil.
- Reordene em um campo e copie para outro com uma regra diferente. Confira origem, destino, identidade e o texto preservado quando o reconhecimento falhar.
- Em largura reduzida e somente leitura, verifique acesso a todos os valores, nomes acessíveis e disponibilidade dos comandos.
