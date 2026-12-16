# ComboBox

Use este contrato para `gui.combobox` quando a pessoa pesquisa e escolhe opções. Para hierarquia, aplique a extensão [ComboBox hierárquico](tree-combobox.md). Quando o fluxo oferece uma consulta avançada com filtros e tabela, aplique [Picker](picker.md).

## Entradas, saídas e pesquisa

- Defina o valor canônico único, o rótulo localizado e, quando úteis, texto alternativo de pesquisa, descrição, imagem, ícone e disponibilidade da opção. Mantenha a identidade e o rótulo separados. Preserve o rótulo já conhecido de um valor escolhido mesmo quando a opção estiver fora da página carregada. A apresentação de um valor sem rótulo resolvido usa sua identidade canônica.
- Mantenha separados texto digitado, sugestão ativa, seleção provisória e valor confirmado. Publique ID único ou coleção completa de IDs conforme a cardinalidade. Uma alteração de texto, navegação ou saída de foco preserva a escolha anterior. A limpeza explícita publica valor vazio. Se obrigatório, avalie esse vazio no fluxo de validação do campo.
- Em opções locais, busque no texto de pesquisa fornecido ou no rótulo, com equivalência de caixa e acentos. A busca por ID só se aplica se for explicitamente um texto de pesquisa do domínio. Nas opções remotas, declare consulta, tamanho de página, atraso de busca e localidade efetiva. A fonte aceita posições de página, mantém ordem estável e informa o total filtrado. A referência inicial usa espera de 250 ms e solicita páginas de 50. Aguarde o fim de composição por método de entrada e aplique somente respostas da consulta vigente. Informe carregamento, nenhum resultado, falha e como recuperar.
- Quando virtualizar, use altura consistente para todas as opções da mesma lista, com espaço para rótulo, descrição, estado e mídia. Preserve os indicadores de escolha. Em escolha única, a mídia da opção fechada é configurável. O resumo de múltiplas escolhas pode compactar no campo editável, preservando acesso aos valores.

## Escolha, foco e estados

- Ofereça escolha única ou múltipla. Defina o limite de múltiplas escolhas e como explicar que uma nova marca excede o máximo. O padrão do ComboBox aceita zero para impedir novas marcas, preservando a possibilidade de remover as existentes. O limite no componente e o limite de domínio seguem a mesma decisão registrada. O indicador é parte da escolha múltipla e opcional na escolha única.
- No popup compacto, navegue pelas opções com setas e por tela com `Page Up` e `Page Down`. Preserve `Home` e `End` da edição quando a pesquisa tem foco. `Enter` escolhe a opção ativa elegível. No múltiplo, `Shift+Espaço` alterna a opção mantendo a lista aberta. Respeite a composição de texto. Anuncie sugestão ativa, quantidade de resultados, carregamento, falhas e mudanças na seleção.
- Quando faltar largura ou altura útil, use painel ampliado com foco contido. Inicialize a proposta com os valores atuais, mantenha o rascunho de múltipla seleção separado e publique ao confirmar. `Cancelar` ou `Escape` descarta a proposta e devolve o foco ao campo.
- Aplique o [contrato comum de campos](../fundamental-components.md). Vincule nome, ajuda, erro, lista e opções a uma instância. Em somente leitura, mostre todos os rótulos para leitura e cópia e retire mídia selecionada, comandos de limpar ou ampliar, busca e consultas. Desabilitado e carregamento externo bloqueiam edição e participação na validação conforme a política do formulário. O carregamento interno da busca tem indicação própria. Ao focar por validação, revele o campo e ignore pedidos superados. Limpar erros preserva a escolha.

## Critérios de aceitação

1. Pesquise uma opção por rótulo com caixa e acentuação diferentes. Na fonte remota, faça a primeira resposta chegar por último, consulte uma página distante e preserve a apresentação de um valor salvo fora da página. Teste ausência de resultados e falha recuperável.
2. Faça escolha simples e múltipla por teclado e ponteiro, mude o texto sem alterar a escolha e limpe explicitamente. Exercite opção indisponível, campo obrigatório vazio, limite e composição por método de entrada.
3. Abra a apresentação ampliada em área estreita ou baixa. Mude várias marcas e cancele, depois repita confirmando. Confira publicação, retorno do foco e estado do campo em somente leitura, carregamento e desabilitado.
