# Picker

Use este contrato para `gui.picker` quando a associação de registros exige busca rápida e seleção avançada. A busca rápida usa [ComboBox](combobox.md) ou [ComboBox hierárquico](tree-combobox.md). A seleção avançada usa [Tabela de dados](data-table.md) ou [Tabela hierárquica](tree-table.md). O campo representa uma única participação no formulário onde a pessoa inicia a associação.

## Definição da escolha no domínio

- Publique uma definição reutilizável por tipo ou finalidade de escolha. Registre identidade estável, rótulo localizado, título e instrução curta do diálogo, filtros fixos e editáveis, colunas, apresentação de células, nomes acessíveis e tratamento de falhas. Os filtros fixos integram o escopo da busca rápida e da avançada e permanecem protegidos contra edição.
- Se o diálogo avançado oferecer filtros editáveis, aplique o [contrato de busca e filtros](filter.md). Registre a pesquisa por sugestões como uma via do Picker e as modalidades de filtro oferecidas na listagem como decisões próprias daquela superfície.
- Use o mesmo ID canônico na opção da busca rápida e no registro da consulta avançada. As duas vias respeitam a mesma autorização, finalidade e elegibilidade. Registre cardinalidade, limite de escolhas, preferência regional e tamanho de página. Na variante hierárquica, declare fonte, contexto, finalidade e representação do ID conforme [Fonte e sessão de hierarquia](hierarchy-session.md). Mantenha a definição de consulta plana nos usos sem hierarquia.
- O modelo recebe um ID ou a coleção completa de IDs confirmados. A notificação de escolha inclui os registros correspondentes. Pesquisar, mover o cursor ou marcar provisoriamente preserva o valor publicado. Mantenha os rótulos conhecidos das escolhas, inclusive quando fora dos resultados, e use o ID canônico se o rótulo faltar. A apresentação em somente leitura preserva o valor e retira os controles de edição.

## Busca rápida e lista avançada

- Na busca rápida, uma escolha explícita e válida publica a associação. A apresentação ampliada da própria busca rápida começa com o valor atual e segue o contrato de confirmação do ComboBox. Digitar, pressionar `Escape` ou cancelar a proposta preserva a escolha anterior.
- Cada abertura da **consulta avançada** começa com uma proposta vazia, mesmo que o campo tenha valor. Feche o popup rápido ao abrir o diálogo e leve o foco à superfície de seleção. Mostre filtros, ordenação, carregamento, status e contagem de seleção no contexto da listagem. Preserve os últimos resultados e a proposta válida quando uma consulta substituta falhar e o escopo continuar válido. Mantenha `Cancelar` disponível durante a consulta.
- Escolha simples usa rádio por linha e substitui a marca provisória anterior. No múltiplo, as marcas são provisórias até confirmar. Uma configuração de máximo deve ser inteira positiva. Se a proposta superar o máximo, mantenha as marcas para revisão, explique o limite ao confirmar e preserve o valor anterior. Uma proposta vazia exige escolha para confirmar. O duplo clique no conteúdo de uma linha válida confirma somente aquele registro, inclusive em modo múltiplo. A ativação de um controle de expansão permanece restrita ao ramo.
- Na seleção hierárquica avançada, mantenha expansão, foco e marcação independentes. A seleção geral cobre toda a consulta elegível e paginada, sem incluir ancestrais meramente contextuais. As ferramentas de manter, exibir ou incluir escolhas ocultas preservam somente os IDs explícitos e autorizados.

## Confirmação, cancelamento e retorno

- Valide cardinalidade, limite, existência, identidade e elegibilidade de todos os registros antes da publicação. Para a lista plana, o registro da sessão e a opção derivada devem ter o mesmo ID e um rótulo válido. Para a lista hierárquica, resolva os IDs exatos na mesma revisão. Publique modelo e registros do mesmo conjunto uma única vez. Uma falha preserva a associação anterior e indica a correção ou nova tentativa possível.
- `Cancelar`, `Escape` e fechamento descartam a proposta. Alteração externa de valor, troca de contexto, finalidade ou permissão invalida a proposta e os resultados superados. Restaure o foco ao campo de origem ao fechar. Dê foco ao campo inválido depois de revelá-lo, se estiver em painel oculto. A tecla de escolha pertence ao seletor e preserva o fluxo de submissão próprio do formulário.
- O consumidor decide quando persistir a associação no fluxo de negócio. Apresente a confirmação de gravação quando houver retorno da operação de negócio, mantendo a confirmação de escolha restrita ao campo.

## Critérios de aceitação

1. Use um campo com escolha salva. Compare valor inicial no painel ampliado da busca rápida com proposta vazia na abertura da consulta avançada. Cancele, reabra, confirme e confira o foco e a publicação única do conjunto.
2. Exercite filtros fixos e editáveis, atraso da fonte, ordenação, falha e mudança de consulta. Compare a elegibilidade dos mesmos registros nas duas vias. Faça uma resposta antiga chegar quando o diálogo já estiver fechado.
3. Na lista avançada, confirme uma escolha simples, um conjunto múltiplo e um duplo clique com outras marcas na proposta. Teste proposta vazia e acima do limite, verificando que fica aberta para correção.
4. Na variante hierárquica, selecione todos com resultado fora da página carregada, altere a revisão e revogue acesso durante a confirmação. Teste ID inesperado, registro ausente e rótulo inválido. Confira que o consumidor só recebe um conjunto completo e válido sem disparar a submissão do formulário.
