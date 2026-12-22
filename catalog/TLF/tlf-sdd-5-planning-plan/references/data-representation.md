# Precisão e representação de dados

Avalie em cada recorte se uma transformação pode alterar o valor, a identidade, a ordem, o período ou a decisão observável. Considere também operações internas, importações, relatórios e integrações sem interface humana. Se não houver regra ou risco pertinente, dispense o detalhamento. Aplique apenas os itens relevantes a cada valor.

## Decisão funcional

Parta do significado e do resultado exigido pela spec. Consulte as regras vigentes e procure exemplos no projeto. Diferencie decisões aprovadas de comportamentos apenas observados. Quando duas interpretações plausíveis mudarem o resultado, apresente ao criador o mesmo caso sob ambas e encaminhe a decisão funcional ao Specify ou Clarify. Escolhas técnicas que preservam o resultado cabem ao Plan.

Identifique o requisito, a operação, a unidade, a origem do valor e o que deve permanecer igual. Uma conversão pode preservar a quantidade e mudar sua grafia. Em um identificador, a própria grafia pode fazer parte da identidade. Só admita perda de informação nos casos, limites e etapas autorizados pela regra de domínio.

| Quando o recorte envolver | Questões a resolver |
|---|---|
| Quantidades, preços, taxas ou medições | Quais sinais, limites e incrementos são válidos? Quantos algarismos significativos ou casas são necessários? A comparação exige igualdade exata ou tolerância definida, absoluta ou relativa, inclusive perto de zero? |
| Unidades, moedas ou percentuais | Em que unidade o valor é informado, calculado, guardado e exibido? Quais conversões são válidas? Para `15%`, o consumidor espera `15` ou `0,15`? Defina origem, sentido, vigência e precisão do fator ou taxa e quando preservar o original. |
| Datas e horários | Trata-se de data ou hora civil, instante, agendamento com fuso, duração ou intervalo? Defina calendário, resolução, fuso de referência, limites inclusivos ou exclusivos e tratamento de horários locais inexistentes ou ambíguos quando aplicável. Uma data civil conserva o dia ao mudar o fuso de exibição. |
| Códigos e identificadores | Quais caracteres, zeros iniciais, comprimentos e distinções precisam sobreviver à leitura, comparação e exportação? Confira se `000123` e `123` designam o mesmo item antes de normalizar. |
| Entrada opcional ou atualização parcial | Por operação, distinga campo omitido, `null`, texto vazio, zero, `false`, valor inválido e informação inaplicável. Indique quando conservar, limpar, rejeitar ou usar um padrão e quais estados são equivalentes. |

## Cálculos e arredondamento

Separe precisão total, escala admitida na entrada, precisão intermediária, escala do resultado e casas exibidas. Declare a ordem das operações, quando arredondar, como resolver empates inclusive negativos e como tratar valores fora da faixa ou da escala. Verifique se uma etapa intermediária pode perder dígitos ou exceder a capacidade mesmo com um resultado final válido.

Por exemplo, para três itens de `0,335` com duas casas no resultado e empate afastando de zero, arredondar cada item dá `3 × 0,34 = 1,02`. Arredondar a soma dá `1,005 → 1,01`. Confirme qual resultado governa o total e como conciliá-lo com os itens exibidos. O exemplo serve para revelar a decisão pendente.

Em rateios ou parcelamentos, defina como distribuir resíduos e desempatar, confira a soma e examine estornos, operações sucessivas e reprocessamento. Quando o resultado depender da regra vigente na origem, indique como recuperar a versão, taxa e valores usados.

## Representação e conversões

Siga o valor da entrada até o último consumidor. Para cada transformação relevante, identifique as representações de origem e destino, o responsável, a conversão admitida, sua reversibilidade e a reação a dados incompatíveis. Reuse os contratos aprovados e confira a capacidade de cada ponta, inclusive de bibliotecas, serializadores, drivers e formatos de exportação.

- Para contagens, avalie inteiros com faixa suficiente. Para exatidão decimal, considere decimal com precisão adequada ou inteiros em unidades mínimas quando a escala permitir. Confira a capacidade dos cálculos e a representação de valores fracionários nas divisões.
- Para medições aproximadas, avalie ponto flutuante quando o erro acumulado for compatível com a tolerância aprovada. Especifique como comparar resultados e tratar valores não finitos se puderem ocorrer.
- Para preservar identificadores ou transportar valores além da precisão do destinatário, considere texto com sintaxe definida. Estabeleça como ler e validar o valor nas duas pontas. Tipos de domínio podem associar magnitude e unidade. Justifique a escolha pelas necessidades do projeto.
- Separe o valor usado na operação da apresentação regional. Se `12,345678` aparece como `12,35`, editar outro campo deve conservar o primeiro valor, salvo conversão aprovada. Defina o que constitui edição explícita e como tratar excesso de casas. Para recusas, aplique os [contratos de erros](error-contracts.md).

Ao mudar uma regra, compare as representações antiga e nova com dados existentes e consumidores em uso. Identifique colisões, valores irrepresentáveis, mudança de escala ou unidade e leituras incompatíveis mesmo com tipo idêntico. Planeje transição, preservação ou migração autorizada e verificação dos registros anteriores. Encaminhe decisões sobre recálculo histórico ou perda irreversível ao responsável.

## Verificação

Use os [artefatos do planejamento](planning-plan.md#precisão-e-representação-de-dados) e vincule os exemplos ao requisito. Compartilhe os casos entre os caminhos que aplicam a mesma regra. Não copie links internos do especialista para a documentação gerada.

1. Escolha valores que distingam as estratégias. Considere limites e seus vizinhos, empates positivos e negativos, excesso de casas, ausência e zero, mudança de unidade ou fuso e identificadores que um consumidor possa truncar.
2. Fixe os resultados esperados pela regra aprovada, independentemente da rotina que será testada. Declare onde comparar o valor exato, a identidade, a tolerância ou a transformação autorizada. Para recusa, indique o erro e o estado final esperado.
3. Planeje a ida e volta pelos caminhos reais aplicáveis. Compare o valor interpretado, calculado, transmitido, persistido e recuperado. Confira edição de outro campo, reabertura, relatórios e exportação conforme o risco. Para uma saída intencionalmente irreversível, verifique o resultado publicado e a preservação da origem.
