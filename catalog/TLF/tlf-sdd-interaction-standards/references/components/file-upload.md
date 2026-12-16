# Upload de arquivos

Use quando a pessoa precisar acompanhar e operar uma fila de transferência. Reaproveite o contrato de [seleção de arquivos](file-selection.md) para receber referências por seletor nativo ou soltura opcional. Permita compor apenas a fila, com seleção e remoção, ocultando Enviar quando a operação pertencer a outra etapa.

## Fila e limites

- Receba uma fila controlada e ordenada, com identidade local única, referência, estado, capacidades e mensagens por item. Preserve arquivos de mesmo nome e mantenha visíveis os itens que violam uma restrição. O consumidor decide a criação de IDs, a política de duplicidade, a ordem, permissões, transporte e seus resultados.
- Defina limites de tipos, quantidade, bytes por arquivo, bytes totais e simultaneidade quando incidirem. A aceitação por MIME ou extensão avalia metadados. A verificação de conteúdo pertence à operação de destino. Para o limite total, some apenas os itens que atendam às restrições individuais, pela ordem da fila. Valide a configuração de limites, aceitando inteiros seguros e não negativos para valores numéricos. Zero na simultaneidade bloqueia envio e nova tentativa. A guarda de simultaneidade usa a atividade atual para avaliar disponibilidade. O consumidor faz o agendamento efetivo das transferências.
- Use estados explícitos de aguardando, enviando, concluído, falhou e cancelado. Preserve separadamente a restrição que impede envio, a falha de transferência e a informação de resultado confirmada. A seleção cria uma proposta local. Somente o resultado confirmado justifica apresentar a conclusão.

## Comandos e feedback

- Enviar pede somente os IDs elegíveis em espera. Retentar pede um item com falha que aceite nova tentativa e ainda cumpra as restrições atuais. Aguarde o reconhecimento de cada intenção por alteração de estado ou retirada do item antes de repetir. Uma inclusão alheia à solicitação preserva o estado pendente. Quando não houver item apto, explique quais arquivos e limites impedem o envio.
- Remover solicita a retirada da fila de itens aguardando, com falha ou cancelados, por identidade. Em outros estados, preserve o item e explique o impedimento. Cancelar solicita ao consumidor interromper uma transferência ativa quando houver essa capacidade. Exiba o resultado informado pela operação e conserve a distinção entre retirada da fila local, interrupção de transferência e uma eventual operação separada sobre um arquivo remoto.
- Para indisponibilidade geral, preserve os comandos acionáveis e explique o impedimento no serviço de validação compartilhado. A guarda bloqueia as intenções de seleção, soltura, envio, tentativa, remoção e cancelamento quando incidirem. Focar o seletor por teclado mantém o acesso à orientação.
- Mostre progresso por arquivo com nome acessível. Use a quantidade conhecida de bytes inteiros, arredondada para baixo e limitada ao tamanho do arquivo, e formate números segundo o perfil regional. Ausência de medição, valor negativo ou inválido e tamanho total zero usam progresso indeterminado. Exibir o total transferido preserva a distinção entre transferência e conclusão confirmada. Anuncie mudanças relevantes no resumo da fila com moderação. Reserve as atualizações frequentes de bytes à indicação de progresso.

## Verificação

- Exercite arquivos simultaneamente válidos e inválidos, limites individuais e totais, fila cheia, concorrência e nenhum arquivo elegível. Confira mensagens específicas e preservação dos itens rejeitados.
- Teste progressos conhecido e indeterminado, bytes completos com resultado pendente, falha recuperável, tentativa repetida, cancelamento e remoção em cada estado. Teste fila atualizada com um item alheio enquanto uma solicitação aguarda reconhecimento.
- Registre regras e superfícies, destino da transferência, responsabilidade pelo transporte, mensagens e evidência de teclado, anúncios e transições. Indique quando a verificação usa uma simulação e quais operações de destino foram observadas de fato.
