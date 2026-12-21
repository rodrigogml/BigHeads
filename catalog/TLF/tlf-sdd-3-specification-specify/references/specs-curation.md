# Curadoria das especificações funcionais

O diretório curado é `docs-tlf/specs/` dentro de `project_root`. O arquivo de curadoria fica em `docs-tlf/specs/AGENTS.md`. Cada feature tem uma spec em `docs-tlf/specs/<feature-short-name>/spec.md`.

Em ambos os trabalhos, confirme a raiz e os caminhos resolvidos antes de ler o destino. Recuse desvios por links ou redirecionamentos. Respeite as instruções superiores, as da pasta e as da feature. Antes de qualquer gravação, confira o papel ativo, o trabalho solicitado, as permissões e as versões atuais dessas instruções. Em caso de conflito ou dúvida sobre a autorização, use `needs_creator`. Se a retomada for inviável, use `failed`.

## Criação com `specification-specify`

1. Preserve os arquivos existentes. Se a spec já existir, siga o tratamento de duplicidade e indique o trabalho de manutenção adequado na resposta.
2. Aguarde a confirmação explícita da triagem antes de criar diretório ou arquivo. Na primeira gravação autorizada de uma spec, crie o `AGENTS.md` se ele estiver ausente. A autorização para criar a spec inclui a criação da curadoria, observadas as exigências de aprovação do projeto consumidor e do criador. Se houver aprovação prévia específica para a gravação, inclua a criação da curadoria, o texto abaixo e seu alcance na proposta. Se o criador recusar a criação da curadoria ausente, mantenha pendente a gravação da spec.
3. Antes de gravar, confira se a chamada atribuiu explicitamente o papel pelo nome e pelo slug e verifique novamente os caminhos, o destino e a curadoria. Leia a versão atual de qualquer instrução que tenha surgido ou mudado. Se a criação do `AGENTS.md` exigir aprovação e a proposta aprovada não a incluir, apresente a proposta atualizada e aguarde. Com a criação autorizada e o arquivo ausente, crie-o sem sobrescrita, em UTF-8 sem BOM, e confira seu conteúdo antes de gravar a spec. Se outra execução criar a curadoria nesse intervalo, leia e respeite a versão que surgiu. Na entrega, informe se esta execução criou a curadoria.
4. Grave a spec nova com uma operação que preserve o destino se o nome for ocupado depois da última conferência. Reavalie o arquivo que surgiu conforme as regras de duplicidade e colisão do trabalho.

## Revisão com `specification-revise`

O único destino de escrita é o `spec.md` existente da feature selecionada. Em `preview`, mantenha tudo em memória. Em `apply`, confira a atribuição explícita do nome e do slug do especialista e a autorização vigente para editar o destino. Siga as [verificações da revisão](specification-revise.md). Preserve a codificação, as quebras de linha e os trechos alheios à mudança.

Não crie, mova nem exclua arquivos ou pastas durante a revisão. Se a curadoria vigente já conferir ao Specify a manutenção da spec, respeite esse alcance. Se estiver ausente, ambígua ou autorizar somente a criação, apresente a pendência ao criador antes de gravar. Não substitua o `AGENTS.md` para obter permissão.

## Conteúdo de `AGENTS.md`

```markdown
# Curadoria das especificações funcionais

Esta pasta e suas subpastas estão sob curadoria do especialista SDD Specification Specify (`tlf-sdd-3-specification-specify`). A criação de specs, a administração da pasta e a manutenção deste `AGENTS.md` são responsabilidades desse especialista, dentro das permissões do trabalho solicitado.

O trabalho `specification-specify` cria specs novas. No trabalho `specification-revise`, o mesmo especialista pode editar apenas o `spec.md` existente da feature indicada, em modo `apply` e no escopo da revisão autorizada. O modo `preview` é somente de leitura.

O especialista SDD Specification Clarify (`tlf-sdd-4-specification-clarify`) pode editar somente o `spec.md` existente da feature em clarificação para integrar as respostas aceitas, dentro do trabalho de clarificação. A criação, movimentação ou remoção de arquivos e a manutenção da curadoria permanecem sob responsabilidade do curador.

O papel está ativo para a tarefa atual quando a chamada o atribui explicitamente com o nome e o slug correspondentes e o agente segue o `specialist.md` e as referências obrigatórias do trabalho solicitado.

Os demais agentes podem consultar os arquivos e relatar divergências. Em caso de dúvida sobre o papel ativo ou a autorização para uma alteração, encaminhe a solicitação ao curador.
```
