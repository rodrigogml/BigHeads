# Contratos de erros entre camadas

O Planning Plan define como reconhecer uma falha, quais dados podem atravessar cada fronteira e o que o consumidor pode fazer. O Interaction Standards define a comunicação com a pessoa em `docs-tlf/interaction-standards/messages.md`. O Interface Design especifica a reação de cada interação. Vincule essas decisões pela operação e pela identidade do erro no escopo correto. Use a forma de identificação do projeto, inclusive quando a mensagem já chegar resolvida.

## Decidir onde manter a definição

Em cada planejamento, identifique as falhas observáveis, quem as produz e quem precisa distingui-las. Consulte as regras adotadas, o catálogo de erros quando existente, os contratos, os registros no código e os consumidores pertinentes. Procure definições equivalentes antes de criar qualquer identificação.

Registre em `plan.md` a decisão sobre o catálogo, a justificativa e a fonte oficial. Se não houver erro relevante para o recorte, justifique a inaplicabilidade. Considere as alternativas abaixo conforme o projeto.

| Situação | Opção a avaliar |
|---|---|
| Um fluxo local ou poucos consumidores com decisões independentes | Manter a definição no contrato da operação ou no plano quando não houver contrato externo. |
| Erros compartilhados por módulos, canais, aplicações ou bibliotecas | Centralizar as definições reutilizadas em `docs-tlf/planning/error-catalog.md`. Se houver domínios ou serviços independentes, agrupar as entradas por responsável no mesmo documento. |
| Fonte estruturada já mantida em código, esquema ou documentação oficial | Referenciar a fonte diretamente. Quando a descoberta entre módulos justificar um catálogo, usá-lo como índice com links para as definições oficiais e apenas os complementos necessários. |

Escolha por escopo a fonte que governa cada definição. Respeite decisões já tomadas. Ao propor uma decisão compartilhada nova, exponha a recomendação, as alternativas aplicáveis e o efeito para os consumidores. Use `needs_creator` se faltar escolha material, houver conflito de autoridade ou o alcance ultrapassar o pedido. Preserve escolhas e aprovações válidas. Dispense um arquivo vazio ou uma cópia de um registro já mantido.

## Identificar os erros

Inclua erros publicados, falhas que exijam tratamento específico e resultados que alterem a recuperação. Exceções estritamente internas sem efeito próprio no contrato podem continuar no diagnóstico técnico.

Se uma classificação ajudar os consumidores, avalie categorias como validação, regra de negócio, conflito, permissão, sessão, comunicação e falha interna. Adote as distinções úteis ao projeto. Registre separadamente o efeito da operação. Uma falha de comunicação pode ocorrer antes do envio ou depois de uma gravação. Uma resposta de lote pode trazer sucessos, recusas e itens de resultado desconhecido.

- Respeite o esquema de identificação existente. Na ausência de convenção, proponha códigos semânticos por domínio, como `INVENTORY.INSUFFICIENT_STOCK`. Avalie também códigos numéricos, alfanuméricos, nomes locais, tipos de exceção ou resultados explícitos. Uma operação simples pode entregar apenas texto quando o consumidor não precisa distinguir motivos.
- Defina onde o identificador é único e como o consumidor reconhece o domínio. Não use a redação traduzida como chave de decisão. Em um contrato exclusivamente textual, limite o tratamento aos efeitos que ele realmente permite distinguir.
- Reaproveite erros parametrizados para o mesmo significado e tratamento, como `VALIDATION.REQUIRED` por campo ou `VALIDATION.MAX_LENGTH` por campo e limite. Diferencie identidades quando mudarem o significado funcional, o efeito da operação ou a recuperação permitida. Uma variação apenas de idioma ou canal pode usar a mesma identidade.
- Distinga o código do tipo de erro da referência de uma ocorrência concreta. Quando o suporte precisar localizar uma falha, defina como gerar e correlacionar uma referência apropriada para divulgação, em quais casos apresentá-la e onde o suporte autorizado poderá consultá-la. Preserve os detalhes internos fora da resposta pública. Uma validação corrente pode dispensar esse recurso.

## Definir a passagem da falha

Escolha como cada consumidor obtém a mensagem. Em operações locais, a origem pode resolver o texto. Em consumidores que controlam idioma e apresentação, considere código e parâmetros. Para consumidores independentes, avalie primeiro o modelo híbrido, com identidade, parâmetros e texto de contingência autorizado para o público e o canal. Defina quem resolve o idioma e o que fazer se o texto estiver indisponível ou vier em outro idioma.

Para cada operação pertinente, vincule a definição comum e registre no contrato apenas o que varia naquela fronteira. Adapte o formato à API, comando, evento ou biblioteca. Considere os seguintes pontos.

1. **Origem e efeito.** Registre o produtor, a condição, a categoria adotada, o sinal de transporte e o efeito confirmado. Diferencie recusa sem alteração, sucesso parcial e resultado ainda desconhecido. Em lotes, indique a relação entre resultado geral e ocorrências por item.
2. **Dados.** Declare nomes, tipos, unidades e obrigatoriedade dos parâmetros. Delimite a exposição por ator, destino e contexto. Aplique a mesma restrição aos parâmetros, textos de contingência e referências de suporte. Exclua da resposta pública rastros de execução, dados internos e detalhes de registros restritos.
3. **Alvo.** Defina quando o erro se refere à operação, a um campo, grupo ou item. Quando houver várias falhas, descreva como representá-las. Em coleções e respostas assíncronas, vincule a resposta ao envio, contexto e identidade afetada. Um índice pode ser resolvido pela correspondência guardada no envio. A associação precisa continuar válida depois de reordenar, remover ou editar itens.
4. **Recuperação.** Determine como reconhecer os efeitos que ocorreram, quando é seguro corrigir, retomar ou repetir e como consultar o resultado se houver incerteza. Um retorno superado para a interface ainda pode indicar uma gravação efetiva. Separe o descarte da mensagem antiga da reconciliação da operação.
5. **Contingência.** Preveja código desconhecido, parâmetro ausente, alvo inválido, resposta incompleta e incompatibilidade entre versões. Preserve os efeitos confirmados e limite ações às garantias conhecidas. O consumidor não deve inferir campos, sucesso ou permissão de repetir pela frase recebida. Encaminhe a redação e o destino da orientação aos responsáveis pela apresentação.

Por exemplo, uma recusa por quantidade indisponível pode autorizar a correção do campo e novo envio. A quantidade disponível só deve atravessar a fronteira se o público puder conhecê-la. Caso a solicitação tenha perdido a resposta após o envio, confirme o resultado antes de oferecer outra execução que possa duplicar efeitos.

## Atualizar e conferir

- Ao adotar o catálogo, use o [template do catálogo de erros](../templates/error-catalog.md) sob a [curadoria do planejamento](planning-curation.md). Identifique o alcance efetivamente levantado. Vincule as entradas por domínio e código aos contratos pertinentes. Use links relativos entre artefatos existentes no projeto consumidor. Não copie referências internas do especialista para a documentação produzida.
- Preserve identidades publicadas e reserve as descontinuadas. Antes de mudar significado, parâmetros, alvo, exposição ou recuperação, confira produtores e consumidores nas versões afetadas. Documente compatibilidade, transição e sucessor quando necessário. Registre a origem da decisão. Não recicle um código para outra finalidade.
- Em revisão, releia a fonte oficial e o catálogo antes da gravação. Preserve decisões de outros módulos. Se outro produtor já tiver registrado o mesmo identificador com sentido incompatível, resolva a divergência antes de gravar. Evite duplicar entradas ou histórico na repetição do pedido.
- Confira a correspondência entre a definição, o sinal emitido e a reação esperada. Para os cenários críticos de `quickstart.md`, escolha testes de fronteira pertinentes, incluindo resposta conhecida, falha de interpretação, alvo que mudou e repetição após efeito incerto. Indique o estado final esperado e o que permanece permitido. Quando o planejamento exigir mudanças em outros artefatos ou em código, indique o trabalho responsável.
