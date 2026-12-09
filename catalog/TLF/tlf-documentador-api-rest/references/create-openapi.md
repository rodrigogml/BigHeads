# Criar documentação OpenAPI

## Entradas e recursos

- `project_root` é obrigatório. Deve apontar para a raiz acessível do repositório consumidor. Resolva um caminho relativo a partir do diretório de trabalho.
- `api_docs_directory` é opcional e tem padrão `docs-tlf/api`. Deve resolver para um subdiretório dentro de `project_root`, inclusive após resolver links. O arquivo principal é `openapi.yaml`.
- `scope` é opcional. Aceite um recorte por método e caminho, grupo de rotas ou funcionalidade. Sem recorte, cubra todos os endpoints implementados.
- A execução exige leitura das fontes pertinentes e capacidade de analisar YAML. Quando houver alteração, exige gravação no diretório selecionado. Uma ferramenta de validação estática compatível com a versão do OpenAPI é opcional.
- `message_to_creator` e `creator_response` são campos de retomada. Omita-os na chamada inicial. Na mesma sessão, retome com a resposta do criador. Sem a sessão original, reapresente as entradas da execução e preencha os dois campos com a solicitação e a resposta correspondentes.

## Procedimento

Limite as gravações à descrição OpenAPI no diretório selecionado e à criação do `AGENTS.md` nas condições da curadoria. Faça a verificação estática.

1. Confira a raiz, o recorte e o destino. Leia as instruções aplicáveis do projeto e das subpastas relevantes. Confira a curadoria conforme `references/api-docs-curation.md` e leia o YAML existente, quando houver. A solicitação de criação autoriza a gravação no diretório escolhido. Confirme que os arquivos OpenAPI a alterar ficam no diretório selecionado e que o destino permanece dentro da raiz.
2. Faça o inventário das operações do recorte por método HTTP e caminho público. Rastreie cada operação da rota ao código que trata a requisição, incluindo a configuração de roteamento, a autenticação e os componentes compartilhados quando relevantes. No Vintém, comece pelos scripts PHP em `public/api` e confira como a configuração os expõe. Em outros projetos, localize os pontos de entrada adotados pelo projeto. Verifique nas fontes os parâmetros, corpos, tipos de mídia, validações, autenticação e respostas documentáveis. Vincule cada operação às fontes consultadas.
3. Crie ou complemente as operações do recorte. Preserve a versão OpenAPI já adotada pelo projeto. Para um arquivo novo sem convenção aplicável, use OpenAPI 3.1.2 e `info.version` inicial `0.1.0` como versão do documento. Use o nome conhecido da API ou, na falta dele, o nome do repositório como título. Documente a primeira integração, os exemplos, os erros e as variantes de acordo com `references/openapi-usability.md`. Inclua comportamentos sustentados pelas fontes e explicite na entrega as lacunas relevantes. Ao tocar em componentes compartilhados, preserve o contrato das operações fora do recorte.
4. Antes de gravar, analise o YAML, confira a estrutura OpenAPI, os campos obrigatórios, os parâmetros de caminho, as respostas e as referências afetadas. Use o validador estático do projeto quando compatível. Faça a verificação de `references/openapi-usability.md`, inclusive se o YAML existente parecer suficiente. Se encontrar lacunas, consulte as fontes pertinentes, corrija o que tiver evidência dentro do recorte e repita as verificações afetadas. Se ainda faltar evidência ou decisão indispensável, informe a lacuna e solicite ao criador o que for necessário conforme as regras de estado abaixo. Confira se os arquivos editados continuam correspondendo às versões lidas. Quando houver mudança no OpenAPI a gravar, aplique as regras de curadoria antes da primeira gravação.
5. Confira o conteúdo efetivamente gravado e revise as diferenças. Entregue o caminho relativo do `openapi.yaml`, as operações cobertas, as fontes consultadas e os limites da verificação. Na saída estruturada, registre a síntese em `summary` e o caminho com separadores `/` em `outputs.openapi_path`.

## Critérios de aceite e estados

Cada operação implementada no recorte está representada por método e caminho, com os elementos verificáveis de seu contrato. O YAML é legível, atende à versão OpenAPI adotada e preserva o conteúdo fora do recorte. A entrega identifica as evidências e qualquer ponto auxiliar sem confirmação. Use **Documentação pronta** (`documentation_ready`) com `completed` somente após conferir o arquivo no destino e satisfazer estes critérios e todos os critérios aplicáveis de `references/openapi-usability.md`.

Use `needs_creator` quando faltar um insumo que o criador possa fornecer ou quando houver uma ambiguidade que impeça determinar o recorte, o destino ou um elemento indispensável do contrato. Indique a lacuna e solicite a decisão ou fonte necessária. Use `failed` quando um impedimento inviabilizar a conclusão ou a execução depender de resposta do criador em um ambiente sem retomada. Use `continue` quando a mesma execução puder prosseguir em outra chamada sem intervenção do criador e indique de onde retomar.
