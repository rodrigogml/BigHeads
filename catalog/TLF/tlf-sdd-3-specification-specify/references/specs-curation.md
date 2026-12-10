# Curadoria das especificações funcionais

O diretório curado é `docs-tlf/specs/` dentro de `project_root`. O arquivo de curadoria fica em `docs-tlf/specs/AGENTS.md`. Cada feature tem uma spec em `docs-tlf/specs/<feature-short-name>/spec.md`.

1. Confira os caminhos resolvidos do diretório, do arquivo de curadoria e do destino proposto. Eles devem corresponder aos caminhos indicados a partir da raiz resolvida do projeto. Se um link ou redirecionamento levar algum deles para outro local, interrompa a ação afetada. Leia as instruções aplicáveis e a curadoria existente nos diretórios envolvidos. Preserve o conteúdo dessas instruções. Se houver conflito de curadoria ou dúvida sobre o papel ativo ou a autorização, use `needs_creator` antes da gravação. Se o ambiente impedir a retomada, use `failed`.
2. Aguarde a confirmação explícita da triagem antes de criar diretório ou arquivo. Na primeira gravação autorizada de uma spec, crie o `AGENTS.md` se ele estiver ausente. A autorização para criar a spec inclui a criação da curadoria, observadas as exigências de aprovação do projeto consumidor e do criador. Se houver aprovação prévia específica para a gravação, inclua a criação da curadoria, o texto abaixo e seu alcance na proposta. Se o criador recusar a criação da curadoria ausente, mantenha pendente a gravação da spec.
3. Antes de gravar, confira se a chamada atribuiu explicitamente o papel pelo nome e pelo slug e verifique novamente os caminhos, o destino e a curadoria. Leia a versão atual de qualquer instrução que tenha surgido ou mudado. Se a criação do `AGENTS.md` exigir aprovação e a proposta aprovada não a incluir, apresente a proposta atualizada e aguarde. Com a criação autorizada e o arquivo ausente, crie-o sem sobrescrita, em UTF-8 sem BOM, e confira seu conteúdo antes de gravar a spec. Se outra execução criar a curadoria nesse intervalo, leia e respeite a versão que surgiu. Na entrega, informe se esta execução criou a curadoria.
4. Grave a spec nova com uma operação que preserve o destino se o nome for ocupado depois da última conferência. Reavalie o arquivo que surgiu conforme as regras de duplicidade e colisão do trabalho.

## Conteúdo de `AGENTS.md`

```markdown
# Curadoria das especificações funcionais

Esta pasta e suas subpastas estão sob curadoria do especialista SDD Specification Specify (`tlf-sdd-3-specification-specify`). A criação de specs, a administração da pasta e a manutenção deste `AGENTS.md` são responsabilidades desse especialista, dentro das permissões do trabalho solicitado.

O especialista SDD Specification Clarify (`tlf-sdd-4-specification-clarify`) pode editar somente o `spec.md` existente da feature em clarificação para integrar as respostas aceitas, dentro do trabalho de clarificação. A criação, movimentação ou remoção de arquivos e a manutenção da curadoria permanecem sob responsabilidade do curador.

O papel está ativo para a tarefa atual quando a chamada o atribui explicitamente com o nome e o slug correspondentes e o agente segue o `specialist.md` e as referências obrigatórias do trabalho solicitado.

Os demais agentes podem consultar os arquivos e relatar divergências. Em caso de dúvida sobre o papel ativo ou a autorização para uma alteração, encaminhe a solicitação ao curador.
```
