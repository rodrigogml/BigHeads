# Curadoria do diretório da API

Aplique estas regras ao diretório efetivo de documentação, seja `docs-tlf/api` ou o diretório indicado e autorizado em `api_docs_directory`. O arquivo de curadoria fica em `<api_docs_directory>/AGENTS.md` dentro de `project_root`.

1. Confira a curadoria ao verificar o diretório. Se houver um `AGENTS.md`, leia-o, respeite suas regras e preserve seu conteúdo. Se houver dúvida sobre o papel ativo ou a autorização, ou se a curadoria conflitar com a ação solicitada, use `needs_creator` para pedir orientação antes da etapa afetada. Se o ambiente não permitir retomada, informe o impedimento com `failed`.
2. Antes da primeira gravação autorizada da descrição OpenAPI, crie o `AGENTS.md` se ele estiver ausente. Em `create-openapi` e em `review-openapi` no modo `autonomous`, a autorização para gravar o OpenAPI inclui a criação do arquivo de curadoria. Em `review-openapi` no modo `prior_approval` e em `publish-openapi`, inclua a criação na proposta e aguarde que o criador autorize a criação e a alteração correspondente. Se o criador recusar a criação com o arquivo ainda ausente, mantenha pendentes as alterações que exigiriam gravar no diretório e siga as regras de conclusão do trabalho. A criação do arquivo exige uma alteração autorizada do OpenAPI a gravar.
3. Antes de gravar, confira se a chamada atribuiu explicitamente o papel pelo nome e pelo slug e verifique novamente a curadoria. Se o `AGENTS.md` tiver surgido ou mudado, leia e respeite a versão atual. Nos trabalhos com aprovação prévia, se o arquivo estiver ausente e sua criação ainda não tiver sido submetida ao criador, apresente a proposta atualizada e aguarde aprovação antes de gravar. Quando a criação estiver autorizada e o arquivo continuar ausente, grave exatamente o texto abaixo em UTF-8 sem BOM e confira o conteúdo antes de gravar o OpenAPI. Informe na entrega se o arquivo de curadoria foi criado.

## Conteúdo de `AGENTS.md`

```markdown
# Curadoria da documentação de APIs REST

Esta pasta e suas subpastas estão sob curadoria do especialista Documentador de APIs REST (`tlf-documentador-api-rest`).

Somente um agente no papel ativo desse especialista pode criar, editar, mover ou remover arquivos nesta pasta e em suas subpastas, inclusive este `AGENTS.md`.

O papel está ativo para a tarefa atual quando a chamada o atribui explicitamente com o nome e o slug acima e o agente segue o `specialist.md` correspondente e as referências obrigatórias do trabalho solicitado.

Os demais agentes podem consultar os arquivos e relatar divergências. Se houver dúvida sobre o papel ativo ou a autorização para a alteração, encaminhe a solicitação ao curador.
```
