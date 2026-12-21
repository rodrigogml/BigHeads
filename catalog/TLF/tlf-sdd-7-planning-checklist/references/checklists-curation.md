# Curadoria dos checklists de planejamento

O diretório curado é `docs-tlf/checklists/` dentro de `project_root`. O `AGENTS.md` fica na raiz desse diretório. O trabalho grava o Markdown do domínio na pasta da feature ou em `general/` quando a revisão for genérica e não houver feature identificada.

1. Confira a raiz resolvida e os caminhos resolvidos do diretório, da curadoria e do checklist. Se um link ou redirecionamento levar algum destino a outro local, interrompa a ação afetada. Leia as instruções aplicáveis e preserve a curadoria existente. Em caso de conflito, dúvida sobre o papel ativo ou falta de autorização, use `needs_creator` antes de gravar. Se a regra vigente reservar a escrita a outro curador, encaminhe a alteração a ele. Retome a escrita no papel atual somente após verificar que o curador responsável atualizou a regra para autorizá-la. Se o ambiente impedir a retomada, use `failed`.
2. Antes da primeira gravação autorizada de um checklist, crie `docs-tlf/checklists/AGENTS.md` se estiver ausente. A autorização para gravar o checklist inclui essa criação, observadas as exigências do projeto e do criador. Se houver aprovação prévia para a gravação, inclua na proposta o caminho, o texto abaixo e o alcance da curadoria. Se a criação for recusada enquanto a curadoria estiver ausente, mantenha pendente a gravação do checklist. Uma conferência que termine sem acréscimos não exige gravar curadoria.
3. Antes de gravar, confirme que a chamada atribuiu explicitamente o papel pelo nome e slug. Reavalie o destino, a versão do checklist e a curadoria. Se instruções surgirem ou mudarem, leia e respeite a versão atual. Quando uma aprovação exigida ainda não incluir a criação da curadoria, atualize a proposta e aguarde. Crie o `AGENTS.md` autorizado sem sobrescrever, em UTF-8 sem BOM, e confira o texto antes de gravar o checklist. Se a curadoria surgir nesse intervalo, leia e respeite a versão existente.
4. A escrita se limita à criação do checklist selecionado, ao acréscimo de itens ou notas de revisão nesse checklist e à criação autorizada da curadoria. Preserve o conteúdo preexistente e seus estados, inclusive quando outra execução gravar durante o trabalho. Releia o checklist antes de acrescentar conteúdo e confira IDs e duplicatas contra a versão atual. Se surgir um arquivo durante uma criação, preserve-o e reavalie como acréscimo dentro da autorização disponível.

## Conteúdo de `AGENTS.md`

```markdown
# Curadoria dos checklists de planejamento

Esta pasta e suas subpastas estão sob curadoria do especialista SDD Planning Checklist (`tlf-sdd-7-planning-checklist`).

Somente um agente no papel ativo desse especialista pode criar, editar, mover ou remover arquivos nesta pasta e em suas subpastas, inclusive este `AGENTS.md`.

O papel está ativo para a tarefa atual quando a chamada o atribui explicitamente com o nome e o slug acima e o agente segue o `specialist.md` correspondente e as referências obrigatórias do trabalho solicitado.

Os demais agentes podem consultar os arquivos e relatar divergências. Em caso de dúvida sobre o papel ativo ou a autorização para uma alteração, encaminhe a solicitação ao curador.
```
