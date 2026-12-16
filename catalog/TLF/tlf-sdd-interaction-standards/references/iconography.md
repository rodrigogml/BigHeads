# Definição e verificação da iconografia

Registre `docs-tlf/interaction-standards/iconography.md` para todo projeto que adotar a fundação vigente. Use o [template](../templates/iconography.md). Aplique a mesma semântica em GUI, relatórios, e-mails e notificações que exibam ícones. Em um canal puramente textual, justifique `n/a` com o recorte e a fonte. Se o projeto inteiro estiver fora da comunicação com usuários, use a linha `N/A` do template e mantenha vazias as tabelas de famílias e inventário.

## Levantamento e decisões

1. Consulte o guia aprovado, o catálogo de ativos, o resolvedor e as superfícies que realmente usam ícones. Em adoção, confronte essas fontes e apresente divergências ao criador. Registre a documentação primeiro e encaminhe correções em ativos ou código ao responsável pela implementação.
2. Preencha `Aplicabilidade` com uma linha por canal da fundação. Use `applies` quando o canal usar ou tiver previsão aprovada de usar ícones, `n/a` com justificativa quando não houver ícones, ou `pending` para uma escolha pendente. Para projetos novos, cubra as primeiras superfícies planejadas. Preserve o inventário aprovado quando ampliar o recorte.
3. Em `Inventário`, use uma chave estável por símbolo e a categoria `system`, `service`, `module`, `module-function` ou `state`. Registre o sentido, os canais aplicáveis separados por vírgulas, onde usar, o que pode causar confusão, a referência do arquivo ou registro e a origem. A referência pode ser um caminho de arquivo, um ponto no código como `arquivo#chave` ou um identificador em biblioteca aprovada. Para terceiros, registre a licença. Mantenha a identidade de módulo nos seus pontos de entrada e defina chaves próprias para ações e funções internas.
4. Reutilize a chave vigente quando o sentido e o contexto coincidirem. Distinga Fechar, Cancelar, Salvar, Confirmar, Retentar, Refazer e Atualizar pelas consequências reais. Se faltar uma representação, registre `pending` e indique a decisão necessária. Use `text-only` com `-` em família e ativo para escolhas que usam só texto em canal iconográfico. Use `approved` quando a decisão for confirmada e a referência estiver definida. Para uma implementação planejada, identifique os caminhos previstos e trate a prova de sua resolução como verificação de entrega.

## Política técnica por família

- Escolha `svg`, `png` ou `mixed`. Como ponto de partida, use SVG nos comandos vetoriais e PNG nos símbolos ilustrados quando o projeto precisar dos dois. Indique as famílias e as superfícies em que cada formato será consumido. Quando a mesma chave tiver duas representações, registre ambas na entrada e mantenha a mesma semântica e silhueta.
- Escolha **matriz de desenho `24` ou `36`**. Use a mesma grade nos exemplos, alinhamentos e margens da família. Em SVG, ela define o `viewBox`. A dimensão de exibição e a área interativa são definidas pelo componente e registradas por contexto. Quando o legado usar outra grade, registre a divergência e encaminhe a decisão ao criador antes da adoção da família.
- Se a família usa PNG, liste as variantes de uso como uma lista de inteiros separados por vírgulas. Relacione cada tamanho e densidade aos contextos reais. Reserve **512 × 512 px** para a guarda e derive as variantes da fonte preservada quando houver recortes, tamanhos ou formatos novos. Para SVG puro use `-` nas duas colunas de PNG. Preserve o original editável ou de resolução maior quando disponível.
- Adote fundo transparente por padrão. Para raster, recorte a área útil pelo alfa, preserve proporções, centralize o desenho e aplique a margem da família. Confira bordas e legibilidade no menor tamanho e nos temas relevantes. Registre fundos que façam parte intencional do símbolo. Defina se a cor vem do componente, dos tokens ou de variantes aprovadas. Para SVG monocromático, prefira `currentColor` quando o resolvedor suportar cor contextual.
- Registre a grade, o peso de traço, os cantos, os preenchimentos, a perspectiva, as margens e a paleta junto da referência aprovada. Informe caminhos de originais, guarda e variantes de uso, bem como a chave no resolvedor. O catálogo de interação referencia esses ativos. A implementação os produz e instala conforme a autorização e as convenções do projeto.

## Prompt de estilo

Quando houver geração de símbolos, mantenha um bloco de estilo versionado por família e vincule as referências aprovadas. Preencha os dados de cada símbolo em um bloco separado. Use o modelo como ponto de partida.

```text
Crie um ícone da família [nome e versão do estilo].
Siga [referências aprovadas], a matriz [24 ou 36], o traço,
o acabamento, as margens e a paleta definidos para essa família.
Use fundo transparente e mantenha a leitura no menor tamanho de uso.

Chave [chave]
Significado [ação, estado, serviço, módulo ou função]
Contexto [superfície e uso]
Distinções [símbolos com os quais pode ser confundido]

Apresente o resultado junto dos ícones vizinhos no tamanho real escolhido.
Se houver PNG, entregue separadamente a exportação de guarda de 512 × 512 px.
```

## Auditoria no recorte

Use `iconography.scope` para confirmar a aplicabilidade observada. Se um canal declarado `n/a` passou a usar ícones, registre a nova incidência e encaminhe a atualização. Quando a política estiver em avaliação, registre a pendência e a evidência disponível.

Em canal aplicável, use `iconography.inventory` para verificar chave, significado, contexto, origem do ativo e rótulo acessível. Use `iconography.technical` para conferir formato, resolução do ativo, tamanho carregado, transparência, tema e legibilidade quando pertinentes. Confira o resultado no componente ou na prévia local. Verifique que a interface carrega a variante de uso aprovada. Ícones decorativos usam o tratamento acessível da plataforma. Ações críticas exigem identificação compreensível por texto e nome acessível.

Na web, confira também as referências candidatas em `srcset` e `<picture>` quando existirem. Oferecer a guarda de 512 px como candidata já contraria a política de distribuição. Para provar qual recurso foi carregado, capture `currentSrc` ou a requisição correspondente nas densidades e condições pertinentes. Identifique separadamente a evidência do candidato declarado e a evidência da variante carregada.
