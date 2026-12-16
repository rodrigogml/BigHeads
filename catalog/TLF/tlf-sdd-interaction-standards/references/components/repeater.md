# Repetidor

Use para compor campos editáveis em cada item de uma coleção. A proposta pertence ao consumidor, que decide os campos, a validação e o destino das alterações. Use o [editor de coleção](collection-editor.md) quando a edição depender de uma seleção e de um editor separado.

## Dados e interação

- Receba os itens em ordem de apresentação e use uma identidade única e estável por item, inclusive para itens novos. Valide identidades antes de montar a coleção. Use a identidade nos nomes e vínculos de formulário de cada item. Use a posição apenas para a apresentação. Reordenar os dados no consumidor preserva a instância e os erros do campo correspondente à mesma identidade.
- Dê à região um nome acessível localizado. Cada campo mantém seu próprio rótulo, ajuda, erro, estado e teclado conforme o [contrato de formulário](form.md). A coleção admite estados vazios sem linhas artificiais. `Tab` segue a ordem de leitura dos itens e seus comandos. Campos e comandos permanecem alcançáveis conforme a largura disponível, no fluxo da superfície.
- Adicionar solicita ao consumidor um novo item. Somente o consumidor gera identidade, aplica a proposta e decide o foco inicial. Remover usa a confirmação central uma vez e, se aceita, devolve a identidade do item solicitado. Enquanto a decisão está pendente, impeça mutações concorrentes. Mudança na coleção, na disponibilidade ou no ciclo de vida invalida a decisão pendente. Cancelar mantém os itens e seus valores.
- Em `readonly`, preserve itens e valores para consulta, propague esse estado aos campos e retire os comandos de composição. Em `disabled`, mantenha os comandos visíveis e indisponíveis e propague o bloqueio às edições. Quando ambos forem solicitados, aplique o comportamento de `disabled`. Use as regras de [campos](../fundamental-components.md) para cada controle.
- Permita levar o foco ao comando Adicionar quando disponível. Para erros em itens fora da área visível, localize e revele a linha pela identidade e entregue o foco ao campo indicado. Se o item já tiver saído, encerre essa tentativa de foco. Após uma alteração aceita, devolva o foco ao campo, item ou comando apropriado.

## Verificação

- Edite dois itens com os mesmos tipos de campo, troque sua ordem no consumidor e confira rótulos, erros, foco e valores por identidade. Confira também a recuperação do primeiro campo inválido fora da área visível.
- Exercite inclusão em lista vazia, remoção cancelada e confirmada, mudança da coleção ou bloqueio durante confirmação e retorno de foco. Confira `readonly`, `disabled` e a precedência em ambas as condições simultâneas.
- Registre o modelo dos itens, os responsáveis pelas alterações e persistência, a composição adotada e evidências de navegação e validação.
