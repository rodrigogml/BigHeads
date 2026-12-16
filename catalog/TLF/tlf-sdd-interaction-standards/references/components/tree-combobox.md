# ComboBox hierárquico

Use este contrato para `gui.tree-combobox`. Aplique o [ComboBox](combobox.md) para a apresentação compacta e ampliada, os estados do campo e os gestos comuns. Use [Fonte e sessão de hierarquia](hierarchy-session.md) para autorização, busca, paginação e publicação. O [Picker](picker.md) define o contrato da consulta avançada.

## Busca, apresentação e escolha

- Configure fonte, contexto, finalidade e representação canônica do valor. Abra com as raízes, carregue filhas diretas sob demanda e busque em toda a fonte autorizada. Apresente o caminho das correspondências sem percorrer todos os ramos. Preserve a leitura de referências originais quando autorizada, inclusive fora da lista atual.
- Distinga expansão, sugestão ativa e escolha explícita. Um registro com filhas pode ser elegível quando a finalidade permitir. Ancestrais contextuais e registros inelegíveis são navegáveis para explorar o caminho. Expansão e marcação atuam sobre a identidade acionada, com marcação independente de descendentes.
- Na apresentação compacta, uma escolha explícita aplica a alteração na seleção quando a resolução é válida. Na ampliada, comece com a escolha atual, permita revisar a proposta e publique ao confirmar. Cancelar, pressionar `Escape` ou perder o contexto descarta a proposta. Perder o foco do campo, por si só, preserva o valor confirmado.
- O controle publica os IDs e, quando usado pelo domínio, os registros exatos a partir da mesma revisão. Resolva toda a escolha antes de publicar. Limpar envia o valor vazio ou a coleção vazia por solicitação explícita. A troca de contexto, finalidade ou valor invalida confirmações em andamento. Em somente leitura, apresente todos os rótulos autorizados, copiáveis e sem compactação, com a identidade canônica para um rótulo ausente.

## Teclado e foco

- Nomeie o campo como controle de pesquisa com árvore associada. Exponha nível, posição e expansão com a semântica da plataforma. Na web, anuncie tamanho desconhecido conforme o contrato da árvore. A sugestão ativa e a marcação são estados acessíveis independentes.
- No modo de edição, preserve esquerda, direita, início e fim como edição de texto. Seta para baixo inicia a navegação da árvore. Use acima e abaixo na projeção, direita para expandir ou entrar em filhas e esquerda para recolher ou voltar ao pai. Início e fim alcançam extremos da projeção conhecida. Digitar retorna à edição. `Enter` aceita a sugestão elegível, `Shift+Espaço` alterna uma escolha no múltiplo. Enquanto houver composição por método de entrada, preserve a edição e aguarde sua conclusão para pesquisar ou escolher.
- Em modo compacto, permaneça com foco no campo e indique uma sugestão renderizada. Em modo ampliado, transfira foco ao diálogo e retorne ao fechar. A validação pertence ao campo que iniciou a interação, com ajuda, erros e participação conforme o formulário.

## Critérios de aceitação

1. Compare uma finalidade que aceita pais com outra que aceita somente registros finais. Busque homônimos em ramos fechados e confira caminhos e autorização. Navegue até um ancestral contextual e verifique a disponibilidade da expansão e da seleção.
2. Navegue e alterne marcas no compacto por teclado, depois abra o ampliado com uma escolha existente. Teste cancelamento, confirmação, blur, limpar, leitura do valor em `readonly` e retorno do foco.
3. Force conflito de revisão, resposta parcial e troca de contexto durante a escolha. Confira que o modelo anterior é preservado e que somente uma resolução íntegra publica IDs e registros juntos.
