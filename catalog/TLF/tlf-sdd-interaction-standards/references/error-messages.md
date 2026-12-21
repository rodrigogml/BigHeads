# Apresentação de erros entre camadas

Use quando uma falha receber tratamento em um canal destinado a pessoas. Considere também validações locais, operações em lote e respostas assíncronas. Adapte as decisões ao canal e às regras aprovadas do projeto.

## Origem e responsabilidades

Consulte o [contrato de erros](../../tlf-sdd-5-planning-plan/references/error-contracts.md). Identifique a fonte técnica vigente no projeto, como o contrato da operação, um registro estruturado existente ou, quando adotado, `docs-tlf/planning/error-catalog.md`. Referencie a origem por escopo e código ou, se não houver código, pela operação e condição documentadas.

- **Interaction Standards** — Em `docs-tlf/interaction-standards/messages.md`, defina como o projeto apresenta cada família de falhas aplicável e suas exceções. Reaproveite mensagens parametrizadas quando a orientação for a mesma. Vincule as decisões às regras vigentes do canal, sem reproduzir o catálogo técnico.
- **Interface Design** — Em cada `INT-*` afetado, aplique as decisões à operação, ao destino, aos estados e à recuperação. Identifique o contrato que sustenta cada ação permitida.
- Se faltar o significado, o alcance de uma recusa ou a garantia necessária para repetir uma operação, encaminhe a lacuna ao Planning Plan. Preserve as fontes sob outra curadoria.

## Redação e contingência

1. Defina se o canal recebe uma frase pronta autorizada para aquele público, resolve uma identidade com parâmetros ou combina as duas formas. Na combinação, registre a precedência e quando o texto de contingência pode ser exibido. Baseie o comportamento na condição contratada. Nunca identifique uma regra comparando frases.
2. Informe a operação afetada, o efeito confirmado e como prosseguir. Preserve o rascunho quando permitido. Em uma recusa de validação, oriente a correção. Em conflito, explique como conferir o estado atual. Para acesso ou sessão, ofereça só a recuperação permitida, sem revelar a existência de dados restritos.
3. Em resultado parcial, identifique o que foi concluído, rejeitado ou permanece incerto por item. Em perda de comunicação após o envio, explique como confirmar o efeito antes de repetir. Uma nova tentativa depende da garantia de repetição segura do contrato.
4. Para código desconhecido, resposta incompatível, tradução indisponível ou parâmetro ausente ou inválido, use a alternativa aprovada para o canal. Preserve os fatos conhecidos. Omita a informação não confirmada, sem inventar números, motivos ou ações. Evite chaves cruas, marcadores de interpolação e texto técnico remoto. Quando houver referência pública da ocorrência, apresente-a com a orientação de suporte. Distinga essa referência individual do código estável da falha.
5. Quando houver localização, resolva a frase inteira, inclusive plural e formatos regionais. Diferencie a descrição gerada pelo sistema do texto livre da pessoa. Preserve este último como dado, sem traduzi-lo ou tratá-lo como chave. Use a política de troca de idioma para mensagens persistentes e para as já emitidas. Preserve códigos e valores canônicos independentemente da apresentação.

Por exemplo, com a recusa confirmada e o saldo autorizado para exibição, a mensagem pode dizer **Você solicitou 15 unidades, mas há apenas 10 disponíveis. Informe até 10 unidades.** Se a quantidade disponível faltar e a insuficiência estiver confirmada, use **Não há unidades suficientes para este pedido. Consulte a disponibilidade e ajuste a quantidade.**

## Alvo e validade da resposta

Associe problemas de campo, grupo ou item apenas a destinos reconhecidos. Se a resposta for atual e faltar um destino confiável, mantenha a orientação acessível no resumo da operação. Em GUI, siga a [validação de formulário](components/form.md#validação-e-submissão) para revelar e focar o controle. No console ou em uma importação, identifique o argumento, arquivo, linha e campo pertinentes.

Em operações assíncronas, confronte a resposta com a solicitação vigente, o contexto, o registro e os valores ou a revisão enviados. Se o serviço indicar uma posição na coleção, recupere a identidade na ordem enviada antes de localizar a linha atual. Uma simples reordenação pode preservar o alvo. Se a linha foi removida, o valor mudou ou uma consulta posterior substituiu a anterior, descarte o retorno superado para apresentação. Preserve erros atuais, foco e edições. Se uma gravação puder ter ocorrido, confirme o efeito no contexto autorizado antes de sugerir reenvio.

## Verificação

Exercite os casos pertinentes com dados sintéticos e compare a saída observada com a decisão da superfície e a fonte técnica.

- Para `messages.failure`, `messages.outcomes` e `messages.clarity`, confronte recusa, conclusão parcial e resultado incerto com a orientação e as ações oferecidas. Simule retorno desconhecido ou incompleto e confira a contingência, a referência de suporte quando prevista e a ausência de detalhes internos.
- Para `messages.presentation`, compare campo e resumo, inclua um destino desconhecido e teste uma resposta após reordenação, edição, remoção ou troca de contexto. Inverta a chegada de duas validações e confirme que a mais antiga não substitui a atual.
- Para `messages.localization` e `messages.mixed-text`, confira ausência de tradução, troca de idioma, parâmetros, texto livre e códigos incorporados conforme a incidência.

Aplique somente as regras efetivas na versão e no recorte. Registre a operação, a fonte, a condição exercitada, a mensagem observada, o destino e o resultado da recuperação. Agrupe os cenários da mesma verificação, distinguindo desvios demonstrados de casos sem evidência.
