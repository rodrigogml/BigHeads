# Critérios de aceite para consumidores da API

Aplique estes critérios em toda criação ou revisão de OpenAPI. Use as convenções e a versão OpenAPI do projeto e respeite o recorte e as permissões do trabalho.

## Primeira integração

Para o projeto inteiro, inclua no OpenAPI uma orientação de primeira integração ou aponte nele para uma orientação existente e acessível ao consumidor. A documentação deve permitir localizar a URL base, identificar o mecanismo de autenticação efetivo, entender como obter e enviar a credencial quando exigida e montar uma primeira requisição útil. Mostre a resposta esperada e como interpretá-la. Quando aplicável, mostre uma falha comum de autenticação, como reconhecê-la e como agir diante dela. Declare explicitamente quando a API dispensar autenticação e indique a condição de acesso da operação usada no exemplo.

Para um recorte, inclua um exemplo de primeira chamada representativo das operações do recorte e aproveite a orientação geral existente. Identifique como montar e interpretar essa chamada, inclusive a autenticação ou sua ausência na operação escolhida. Forneça no recorte as informações indispensáveis que faltarem para seguir o exemplo.

## Exemplos de operações e erros

Cada operação do recorte deve ter um exemplo explícito de requisição e um de resposta de sucesso, localizáveis a partir da operação. Na requisição, mostre o método, o caminho e, quando aplicáveis, os parâmetros, os cabeçalhos e o corpo. Na resposta, mostre o código de sucesso e o corpo representativo, ou indique explicitamente a ausência de corpo quando prevista. Indique tipos de mídia e cabeçalhos de resposta quando necessários para enviar ou interpretar o exemplo.

Para cada erro relevante para a integração, identifique o código, a condição que o provoca, um corpo representativo quando houver e a reação esperada do consumidor. Se a resposta de erro não tiver corpo, indique essa condição. Fundamente a reação no comportamento e nas opções que a API oferece.

Use dados fictícios, inclusive para credenciais, e sustente os exemplos no contrato e nas fontes. Use os campos de exemplo do OpenAPI compatíveis com a versão adotada e complemente a descrição com exemplos de chamadas completas quando necessário. Reaproveite exemplos equivalentes quando puderem ser encontrados a partir de cada operação ou variante e representarem o comportamento específico aplicável.

## Variantes da operação

Quando o mesmo método e caminho tiverem variantes por ação ou filtro, documente como selecionar cada variante, inclusive o comportamento padrão quando houver, os campos obrigatórios em cada caso, as combinações incompatíveis e a resposta esperada. Inclua exemplos próprios para as variantes cujos contratos de entrada ou de saída diferirem. Use tabelas quando facilitarem a comparação das variantes.

## Fluxos por objetivo

Selecione nas fontes do projeto os fluxos relevantes para o recorte. Priorize tarefas frequentes, situações em que o consumidor pode confundir operações e fluxos com efeitos relevantes. Organize a documentação pelo objetivo do consumidor, explique quando usar cada fluxo e ajude a escolher entre operações semelhantes quando houver. Reaproveite as descrições e os exemplos das operações. Quando uma única chamada resolver o objetivo, documente o uso na própria operação.

Indique os pré-requisitos, o acesso necessário e as operações por método e caminho, na ordem de execução. Explique de onde vêm os IDs e os demais valores exigidos nas etapas seguintes e onde usá-los. Em cada passo, indique se a operação apenas consulta ou altera dados, os efeitos relevantes e o que ler na resposta para reconhecer sucesso ou falha. Quando aplicável e sustentado pelas fontes, indique as opções que o consumidor tem diante de uma falha e em que condições pode repetir uma operação ou o fluxo.

Fundamente as regras de negócio nas fontes do projeto. Se um guia funcional existente e acessível ao consumidor já explicar uma decisão, referencie-o no OpenAPI e registre ali somente como a decisão se relaciona com o fluxo. Explicite lacunas que impeçam o consumidor de seguir uma etapa ou tomar uma decisão e indique o que precisa ser confirmado.

## Verificação estática

Antes de finalizar, percorra a primeira integração como consumidor, usando apenas o OpenAPI e a documentação indicada nele. Tente montar a requisição e interpretar o sucesso. Na verificação do projeto inteiro, percorra também o tratamento da falha de autenticação quando aplicável. Com os mesmos documentos, simule um dos fluxos selecionados, dando preferência a um que tenha etapas dependentes ou efeitos relevantes, quando houver. Siga a ordem indicada, confira se consegue obter os valores exigidos e interpretar o resultado de cada passo. Identifique os efeitos e, quando aplicáveis, as opções diante de falhas. Registre como lacuna qualquer passo que dependa de consultar a implementação ou de obter informação que a documentação não fornece.

Depois, compare os exemplos, as variantes, os erros e os fluxos com o esquema OpenAPI e as fontes pertinentes. Confira valores, campos obrigatórios, formatos, códigos de resposta e condições de uso. Nos fluxos, confira também a ordem e as dependências das operações, as regras de negócio, os efeitos e as condições de repetição documentadas. Registre as evidências e os critérios ainda pendentes na entrega do trabalho. As verificações são estáticas e podem ser feitas com os recursos disponíveis, sem chamadas à API ou instalação obrigatória de ferramentas.
