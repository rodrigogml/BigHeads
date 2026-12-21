# Curadoria do planejamento técnico

O diretório curado é `docs-tlf/planning/` dentro de `project_root`. O `AGENTS.md` fica na raiz desse diretório. Os artefatos da feature ficam em `docs-tlf/planning/<feature-short-name>/`. Os catálogos compartilhados de superfícies e de erros, quando adotados, ficam em `docs-tlf/planning/interaction-surfaces.md` e `docs-tlf/planning/error-catalog.md`, respectivamente.

1. Confira a raiz resolvida do projeto e os caminhos resolvidos dos diretórios e arquivos a ler ou gravar nesse diretório. Os destinos devem corresponder aos caminhos esperados a partir da raiz resolvida do projeto. Se um link ou redirecionamento levar algum destino a outro local, interrompa a ação afetada. Leia as instruções aplicáveis e preserve a curadoria existente. Se houver conflito de curadoria, dúvida sobre o papel ativo ou dúvida sobre a autorização, use `needs_creator` antes de gravar. Se o ambiente impedir a retomada, use `failed`.
2. Antes da primeira gravação autorizada de um artefato de planejamento, crie `docs-tlf/planning/AGENTS.md` se estiver ausente. A autorização para gravar o artefato inclui a criação da curadoria, observadas as exigências do projeto e do criador. Quando houver aprovação prévia para a gravação, inclua a criação da curadoria, o conteúdo abaixo e seu alcance na proposta. Se o criador recusar a criação enquanto a curadoria estiver ausente, mantenha pendente a gravação dos artefatos.
3. Antes de gravar, confira se a chamada atribuiu explicitamente o papel pelo nome e pelo slug. Confira novamente a curadoria, os destinos e as versões consultadas dos arquivos. Se instruções surgirem ou mudarem, leia e respeite a versão atual. Se uma aprovação exigida não incluir a criação da curadoria, atualize a proposta e aguarde autorização. Com a criação autorizada e o arquivo ausente, crie-o sem sobrescrita, em UTF-8 sem BOM, e confira seu conteúdo antes de gravar os artefatos. Se outra execução criar o arquivo de curadoria nesse intervalo, leia e confira a versão que surgiu.
4. Limite as gravações a `plan.md`, `research.md`, `data-model.md`, `quickstart.md` e `contracts/*.md` da feature, aos dois destinos compartilhados acima quando aplicáveis e à criação autorizada do `AGENTS.md`. Nos catálogos, preserve IDs, decisões e histórico fora do escopo. Se o conteúdo mudar após a leitura, reavalie os trechos afetados sobre a versão atual antes de efetivar a alteração. O diretório curado de specs, os registros de erros mantidos em código e as demais fontes são insumos de leitura.

## Conteúdo de `AGENTS.md`

```markdown
# Curadoria do planejamento técnico

Esta pasta e suas subpastas estão sob curadoria do especialista SDD Planning Plan (`tlf-sdd-5-planning-plan`).

Somente um agente no papel ativo desse especialista pode criar, editar, mover ou remover arquivos nesta pasta e em suas subpastas, inclusive este `AGENTS.md`.

O papel está ativo para a tarefa atual quando a chamada o atribui explicitamente com o nome e o slug acima e o agente segue o `specialist.md` correspondente e as referências obrigatórias do trabalho solicitado.

Os demais agentes podem consultar os arquivos e relatar divergências. Se houver dúvida sobre o papel ativo ou a autorização para uma alteração, encaminhe a solicitação ao curador.
```
