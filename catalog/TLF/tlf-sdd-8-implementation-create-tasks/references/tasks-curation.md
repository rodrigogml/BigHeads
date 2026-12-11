# Curadoria dos backlogs de implementação

O diretório curado é `docs-tlf/tasks/` dentro de `project_root`. O `AGENTS.md` fica na raiz desse diretório. O backlog da feature fica em `<feature-short-name>/tasks.md` e o backlog independente em `tasks-<scope-short-name>.md`, salvo destino alternativo autorizado dentro da mesma curadoria.

1. Confira a raiz resolvida e os caminhos resolvidos do diretório, do `AGENTS.md` e do backlog. O destino deve ser um Markdown de tarefas dentro da pasta curada. Considere a extensão e o nome efetivos no sistema de arquivos e reserve os arquivos de instrução para a curadoria. Se um link ou redirecionamento levar algum destino a outro local, interrompa a ação afetada. Leia as instruções aplicáveis e preserve a curadoria existente. Se a regra vigente reservar a escrita a outro curador, encaminhe a alteração a ele com `needs_creator`. Retome a escrita no papel atual somente após conferir a autorização na curadoria vigente. Se o ambiente impedir a retomada, use `failed`.
2. Antes da primeira gravação autorizada de um backlog, crie `docs-tlf/tasks/AGENTS.md` se estiver ausente. A autorização para gravar o backlog inclui a criação da curadoria, observadas as exigências do projeto e do criador. Quando houver aprovação prévia para a gravação, inclua o caminho, o conteúdo e o alcance da curadoria na proposta. Se sua criação for recusada, mantenha pendente a gravação. Uma conferência sem alteração do backlog não exige criar curadoria.
3. Antes de gravar, confirme que a chamada atribuiu explicitamente o papel pelo nome e slug. Reavalie a versão, o destino e as instruções da curadoria. Se uma aprovação exigida ainda não incluir a criação do `AGENTS.md`, atualize a proposta e aguarde. Crie a curadoria autorizada sem sobrescrever, com o texto abaixo em UTF-8 sem BOM. Se outro agente criar a curadoria nesse intervalo, leia e respeite a versão que surgiu.
4. A escrita deste trabalho limita-se ao backlog e à criação autorizada da curadoria. Preserve as fontes consultadas. Nas atualizações, mantenha IDs, marcações, evidências e alterações existentes fora do escopo. Se o backlog mudar, releia seu conteúdo e confira numeração, dependências e cobertura na versão atual antes de gravar.

## Conteúdo de `AGENTS.md`

```markdown
# Curadoria dos backlogs de implementação

Esta pasta e suas subpastas estão sob curadoria do especialista SDD Implementation Create Tasks (`tlf-sdd-8-implementation-create-tasks`). A criação de backlogs, sua manutenção estrutural e a administração da curadoria cabem a esse especialista, dentro das permissões do trabalho solicitado.

O especialista SDD Implementation Execute Task (`tlf-sdd-10-implementation-execute-task`) pode editar o backlog existente que contém a tarefa em execução, dentro do trabalho de execução, para atualizar marcações com evidência, registrar evidências, acrescentar tarefas ou subtarefas emergentes diretamente ligadas à execução e sincronizar as referências e contagens correspondentes. A criação, movimentação ou remoção de arquivos e a manutenção da curadoria permanecem sob responsabilidade do curador.

O papel está ativo para a tarefa atual quando a chamada o atribui explicitamente com o nome e o slug correspondentes e o agente segue o `specialist.md` e as referências obrigatórias do trabalho solicitado.

Os demais agentes podem consultar os arquivos e relatar divergências. Em caso de dúvida sobre o papel ativo ou a autorização para uma alteração, encaminhe a solicitação ao curador.
```
