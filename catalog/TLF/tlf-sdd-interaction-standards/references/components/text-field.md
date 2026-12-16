# Campo de texto

Use o controle compartilhado de entrada de uma ou várias linhas para os tipos de dados suportados. Defina por tipo o rótulo, a configuração de teclado e preenchimento automático, o texto aceito em edição, o formato canônico, a apresentação e a regra de vazio. Aplique os [contratos de campos](../fundamental-components.md) e as [decisões regionais](../fundamentals.md#formatação-e-entrada-de-dados).

## Valores e apresentação

| Família | Requisitos |
| --- | --- |
| Texto curto, texto multilinha e senha | Use o controle nativo apropriado. Declare linhas iniciais quando pertinente, comprimento mínimo e máximo e tratamento dos espaços digitados. Preserve quebras de linha, seleção e edição conforme o tipo. |
| Inteiro, decimal e moeda | Defina separadores, escala, precisão e limites aceitos. Use valores canônicos que preservem a precisão. No padrão de referência, inteiros passam como números inteiros seguros e decimais e valores monetários passam como strings decimais. Para moeda, declare o código ISO 4217 e quando mostrar símbolo ou código. Compare limites e o valor transmitido sem depender da formatação visual. |
| Data, mês, hora e data/hora local | Separe data e hora civil de um instante com fuso. Defina a precisão e o formato transmitido. Preserve o dia e o horário civil ao mudar a apresentação regional. |
| E-mail, URL, telefone, celular, documentos e outros identificadores | Especifique as variantes oferecidas, como CPF, CNPJ, PIS/NIS, chaves Pix e códigos bancários quando o domínio exigir. Defina máscara, sintaxe aceita, validação canônica, direção de escrita e preservação de zeros iniciais. Preserve o texto inválido para revisão. |

- Separe o rascunho em edição do valor canônico publicado e da apresentação fora de edição. Distinga vazio opcional, obrigatório ausente e rascunho inválido, mesmo quando o modelo usa nulo nos três estados. Registre quando a formatação ou normalização é aplicada. Use a localidade efetiva e declare exceções de domínio por instância.
- Valide o formato e os limites do tipo antes dos validadores próprios do domínio. Comprimentos são inteiros não negativos e limites mínimos respeitam os máximos. Para intervalos numéricos, use limites canônicos finitos. Configure escala apenas nas variantes numéricas pertinentes.
- Preserve texto intermediário, cursor e seleção durante composição por método de entrada. Aplique efeitos dependentes do texto após a composição. Mantenha rascunhos incompletos para correção e preserve edição e colagem nativas.

## Estados, validação e foco

- Associe ajuda, erro, obrigatoriedade e estado inválido ao controle. Valide ao sair e ao solicitar validação explícita, conforme a política do [formulário](form.md). Acrescente mensagens externas e de grupo pela identidade do campo. Limpe o estado de validação preservando o valor.
- Em somente leitura, preserve foco, seleção, cópia e participação na validação. Retire o spinner e demais affordances sem função. Identifique a restrição com o estilo adotado, como borda tracejada, e preserve o contraste. Apresente ajuda contextual ou a ajuda padrão. Uma explicação persistente e acessível pode ocupar o lugar da ajuda.
- Estados desabilitado e carregando bloqueiam edição e participação. Use o estado de carregamento para uma operação em curso e mantenha o feedback de validação com significado próprio. Um campo pode permanecer visível e ser explicitamente excluído do envio atual.
- Quando o controle estiver em painel oculto, revele-o e aguarde a atualização antes de mover o foco. Descarte pedidos de foco superados.

## Critérios de aceitação

- Repita digitação, colagem, composição e saída do campo com valor válido, vazio, parcial e inválido. Compare rascunho, valor transmitido, formatação e resultado da validação.
- Em tipos aplicáveis, compare precisão decimal, moeda, código com zero inicial e data civil em perfis regionais distintos.
- Confirme associação acessível de rótulo, ajuda e erros, revelação de campo oculto, limpeza de validação com valor preservado e cópia em somente leitura.
