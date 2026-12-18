# Validadores e formatadores

Aplique `foundation.data-formatting` aos dados estruturados usados nos canais do projeto, como identificadores, códigos, endereços eletrônicos e outros valores com sintaxe definida. Na matriz de `foundation.md`, registre por tipo, variante e canal a fonte do contrato, entradas aceitas, normalizações permitidas, valor canônico, validação estrutural, apresentação, saída transmitida e casos de verificação.

O projeto escolhe quais tipos e variantes precisa suportar, o que cada entrada aceita e quais transformações preservam o significado. Mantenha as regras de precisão, escala, unidades e apresentação de números, moedas, medidas e valores temporais nos [fundamentos de formatação regional](fundamentals.md#formatação-e-entrada-de-dados).

## Normalização, interpretação, validação e formatação

| Etapa | Comportamento esperado |
|---|---|
| Normalizar | Aplique somente as transformações declaradas para o tipo, como retirar um separador aceito ou uniformizar letras quando a caixa for irrelevante. Preserve zeros iniciais e caracteres significativos. Trate caracteres a mais como entrada inválida e preserve o rascunho para correção. |
| Interpretar | Converta uma entrada com sintaxe aceita em valor canônico. Distinga ausência, rascunho incompleto e entrada inválida. Preserve o texto em edição. Enquanto a entrada de um campo participante estiver incompleta ou inválida, bloqueie a submissão e preserve o dado confirmado. |
| Validar | Confira a estrutura do valor canônico, como comprimento, caracteres permitidos e dígito verificador conforme o tipo. A validação estrutural tem resultado verificável a partir do valor e das regras do tipo, sem efeitos colaterais. |
| Formatar | Apresente o valor canônico preservando sua identidade. Quando a apresentação for declarada reversível, interpretá-la deve recuperar o mesmo canônico. Trate a versão mascarada para privacidade como saída de leitura. O valor completo segue a política de acesso do canal. |

Por exemplo, se um código aceitar `0012-AB` e `0012AB`, os dois representam o canônico `0012AB`. Com o limite de seis posições canônicas, a entrada `0012-ABZ` deve permanecer disponível para correção. Explique o formato aceito em vez de encurtar o código.

## Contrato entre canais e serviço

- Declare a gramática de cada entrada. Um campo pode aceitar o código com separador e a API exigir apenas a forma canônica. Para as representações equivalentes aceitas, compare valor canônico e resultado estrutural entre as camadas. Mantenha estável o formato transmitido pelos canais de integração e saídas automatizadas conforme seus contratos.
- O serviço que recebe a entrada aplica a validação estrutural no seu próprio ponto de aceitação, independentemente das verificações de interface. O domínio define as regras de existência, unicidade, titularidade, permissões e fluxo. A garantia de unicidade na gravação segue o modelo de dados. Uma entrada com formato válido ainda pode provocar um [conflito de integridade](fundamental-components.md#conflitos-de-integridade).
- Mantenha um contrato por tipo e casos equivalentes nos ambientes que o implementam. O projeto escolhe bibliotecas, nomes e organização dos validadores e formatadores.
- O [Campo de texto](components/text-field.md) e o [Formulário](components/form.md#validação-e-submissão) coordenam o momento de validar, a participação na submissão e a ligação do erro ao campo. Use mensagens que expliquem como corrigir a entrada e vincule os problemas do serviço a um campo conhecido ou ao resumo do formulário. Use exemplos e evidências sintéticos e evite ecoar valores sensíveis em erros, relatórios e registros de auditoria. [Apresentação de mensagens](fundamental-components.md#apresentação-de-mensagens)

## Verificação

1. Monte casos sintéticos representativos para cada tipo e variante relevante. Quando aplicável, cubra zero inicial, entrada com e sem máscara, separador ou caractere indevido, excesso de caracteres, dígito verificador inválido e ausência. Exercite também digitação incompleta e colagem na interface.
2. Compare a entrada aceita, o valor canônico, a classificação de validade e a saída transmitida entre os canais e o serviço. Respeite a sintaxe declarada de cada fronteira. Exercite a rejeição pelo serviço de um valor estruturalmente inválido e diferencie uma recusa do domínio de um erro de formato.
3. Confira que o erro indica a correção possível, preserva o texto em edição e impede que um valor inválido seja substituído por um canônico diferente, por ausência ou pelo valor anterior em uma submissão. Verifique separadamente o tratamento de um campo opcional vazio e de um obrigatório ausente.
4. Compare a apresentação em campos, tabelas, relatórios e saídas aplicáveis. Para uma apresentação reversível, interprete o resultado e confira a identidade. Quando houver mascaramento de privacidade, verifique a exibição autorizada e o formato realmente entregue em cada saída. Registre as evidências por tipo e canal na matriz.
