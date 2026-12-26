# Evolução conjunta dos executores Python e PHP

> [!IMPORTANT]
> As bibliotecas [Python](executor.md) e [PHP](executor-php.md) implementam um único contrato do BigHeads. Devem sempre evoluir juntas. Toda funcionalidade, correção ou mudança de contrato deve estar disponível nas duas linguagens na mesma entrega.

## O que manter equivalente

Para o mesmo pacote, trabalho e opções, os dois executores devem aceitar e rejeitar os mesmos dados, preparar instruções e schemas equivalentes e produzir os mesmos efeitos observáveis. Isso abrange o catálogo, os padrões de configuração, a seleção de blocos, os estados do trabalho, os eventos, as categorias de erro, o cancelamento e a retomada.

Cada linguagem mantém suas convenções de API e dependências próprias. Os formatos compartilhados em JSON preservam os nomes dos campos, os tipos e o significado dos valores. Uma alteração no registro de continuação deve prever como as duas bibliotecas retomarão as pausas das versões anteriores.

## Como verificar uma entrega

1. Avalie o impacto em [Python](../executor/src/bigheads/) e [PHP](../executor-php/src/). Se o defeito ocorrer em apenas uma implementação, corrija essa implementação e comprove que ambas atendem ao mesmo caso.
2. Atualize os testes e os dois guias na mesma entrega. Para regras comuns, mantenha exemplos de aceitação e rejeição em [compatibility-tests](../compatibility-tests/). Por exemplo, um tipo de bloco proibido deve invalidar a resposta inteira nas duas linguagens.
3. Execute as verificações abaixo na raiz do repositório, com as dependências de desenvolvimento das duas bibliotecas instaladas. Registre os resultados e resolva qualquer divergência antes de publicar.

| Verificação | Comando |
| --- | --- |
| Suíte Python | `python -m unittest discover -s executor/tests` |
| Suíte PHP | `composer test` |
| Pausa em Python, resposta em PHP e reconstrução em Python | `python compatibility-tests/check.py` |

As duas suítes leem os [casos compartilhados do Discovery](../compatibility-tests/discovery.json). O [teste de retomada](../compatibility-tests/check.py) usa transportes simulados. A verificação conjunta é responsabilidade de quem mantém o BigHeads. Cada aplicação consumidora continua podendo instalar apenas a biblioteca da linguagem que usa.
