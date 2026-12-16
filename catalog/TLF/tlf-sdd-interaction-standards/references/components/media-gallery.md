# Galeria de mídia

Use para apresentar imagens, vídeos, áudios e álbuns em cartões adaptáveis. A galeria mostra a coleção e recebe capacidades, estado, paginação, prévias autorizadas e rótulos do consumidor. Reaproveite comandos e tokens da GUI. Use o [visualizador](media-viewer.md) quando abrir um item levar à consulta da mídia.

## Cartões e ações

- Identifique cada cartão por ID estável, título, tipo localizado e, quando pertinente, subtítulo e estado da prévia. Uma prévia pronta exige fonte autorizada e descrição acessível. Reserve proporção 4:3 para imagem ou pôster, preservando a proporção da mídia dentro da área. Estados de carregamento, indisponibilidade e falha usam uma representação neutra e rótulo localizado. Se a fonte falhar, mantenha o cartão e substitua apenas a prévia. Uma fonte nova pode restabelecê-la.
- Permita agrupamento opcional por identidade estável, com cabeçalho localizado de largura integral. Preserve a ordem da fonte e a identidade dos cartões ao ordenar ou anexar páginas. Use o formato regional para agrupamentos como datas civis, preservando o significado do dado.
- Separe abertura, seleção e comandos. A prévia e os metadados são conteúdo do cartão. Os controles têm alvos independentes e nomes que identificam a ação e o item por teclado e toque. Seleção opcional usa estado pressionado e uma coleção de IDs controlada, preservando marcas de outras páginas. Abrir mantém a seleção. Comandos como baixar, restaurar e excluir são intenções por identidade, conforme as capacidades do item. O consumidor confirma o resultado e define ações em lote.

## Estados e recuperação

- Diferencie carregamento inicial, disponível, vazio, sem correspondências e falha global com mensagens localizadas. Durante carregamento ou falha global, reserve a região para o estado atual e retire ações de cartões de uma consulta superada.
- Trate paginação em andamento ou com erro separadamente. Em falha de página, preserve itens já apresentados e seleção e ofereça nova tentativa quando liberada. Identifique dados desatualizados conforme informação do consumidor. Mantenha o erro visível durante eventual espera obrigatória informada pelo servidor. Enquanto houver solicitação pendente, preserve uma única tentativa por página.
- Adapte a grade à largura útil, à escala e ao zoom. Preserve título legível, ordem de leitura, foco visível e ações alcançáveis sem depender do ponteiro sobre o cartão.

## Verificação

- Exercite seleção e abertura independentes, comandos por capacidade, seleção preservada entre páginas, carregamento e erro globais, falha de prévia isolada, falha de página com espera e recuperação. Confirme que agrupar e carregar mais preservam identidades.
- Verifique reflow, zoom, navegação por teclado e toque, nomes por item, anúncios de estado e disponibilidade dos comandos. Registre superfícies, tipos de mídia, evidências da implementação e limites da homologação realizada.
- No Rinos One, o Manual `/dev` demonstra o componente compartilhado com dados sintéticos. A homologação visual e de acessibilidade dessa referência segue pendente no item 4.2.4. Registre demonstração, teste de integração e homologação de produção como evidências distintas.
