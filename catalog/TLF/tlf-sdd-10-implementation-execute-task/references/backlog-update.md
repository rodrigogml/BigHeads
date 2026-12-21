# Atualização do backlog durante uma execução

## Conferir autorização e versão

1. Resolva a raiz do consumidor, `docs-tlf/tasks/`, a curadoria e o arquivo existente que contém a tarefa. Confira que os destinos efetivos permanecem na área esperada, inclusive diante de links e redirecionamentos. Leia `docs-tlf/tasks/AGENTS.md`, as instruções superiores e as que se aplicam à pasta do backlog.
2. Confira a atribuição explícita de SDD Implementation Execute Task (`tlf-sdd-10-implementation-execute-task`) à chamada. Use a permissão de execução prevista pela curadoria vigente. A [referência do Create Tasks](../../tlf-sdd-8-implementation-create-tasks/references/tasks-curation.md) documenta a regra que ele publica na criação. A curadoria efetivamente presente no projeto determina a autorização. Se a autorização faltar ou houver conflito, use `needs_creator` antes da implementação que exige essa atualização. Identifique o SDD Implementation Create Tasks como responsável pela curadoria padrão ou indique o curador efetivo quando as instruções vigentes designarem outro responsável. A criação, movimentação e remoção de arquivos de backlog e a administração do `AGENTS.md` cabem ao curador.
3. Use a mesma autorização para reavaliar a gravação ao final. Releia as instruções e o backlog. Se houver alterações concorrentes, reaplique apenas o delta da execução ao conteúdo atual, confira IDs, dependências e marcações e preserve as mudanças concorrentes. Se a divergência material impedir a sincronização, informe o que foi feito e a pendência. Preserve a codificação, as quebras de linha, as marcações, as evidências e o conteúdo alheio à execução.

## Registrar conclusão e pendências

Antes de sincronizar, reconfirme os critérios vigentes afetados. Se uma mudança concorrente invalidar o trabalho, preserve os registros anteriores, descreva o progresso e a divergência no relatório e deixe a sincronização afetada pendente. Uma revisão funcional por si só não autoriza reabrir, cancelar, substituir ou ampliar o item selecionado.

- Para cada item executado ou já implementado, confronte o código ou documento e a verificação real com o critério. Marque `[x]` somente quando a evidência sustentar a conclusão. Acrescente uma nota curta inline ou uma referência verificável à evidência. Registre alterações apenas na tarefa atual ou em dependências diretamente necessárias e comprovadas no mesmo backlog.
- Preserve o nível da tarefa e das subtarefas. No formato do Create Tasks, a tarefa `N.M` é um cabeçalho e as subtarefas `N.M.K` são checkboxes. Atualize as subtarefas verificadas e derive o estado do pai desse conjunto. Se houver uma marcação preexistente para a tarefa pai, atualize-a apenas quando os itens necessários e as verificações exigidas justificarem. Preserve o cabeçalho aceito pelo validador.
- Para execução parcial, mantenha em aberto os itens cuja conclusão ainda depende de trabalho ou verificação. Use `[~]` ou `[!]` para progresso ou bloqueio confirmado quando a convenção do backlog e o contexto autorizarem a atualização. Se o bloqueio for detectado antes da execução, reporte a dependência e preserve os checkboxes pendentes. Quando necessário, registre a razão no relatório.
- Para itens já marcados, preserve a prova anterior e acrescente apenas evidência nova pertinente, com o critério que ela confirma. Se a prova atual for insuficiente, relate a lacuna, sem contar o ID em `completed_item_ids`. Considere somente subtarefas vigentes ao confirmar o pai. Evite repetir notas, criar trabalho emergente equivalente ou regravar um backlog já sincronizado.

Junto à marcação, deixe uma evidência curta que permita reconhecer o critério, o alvo e o resultado ou uma referência precisa ao registro disponível. Se a prova for parcial, registre seu limite sem atribuir conclusão ao restante. Exemplo de uma verificação de persistência.

```markdown
- [x] 1.1.3 Verificar a unicidade concorrente no repositório <!-- Teste de integração de gravações concorrentes, build 42, banco do cenário de unicidade do quickstart. Duas tentativas, uma inserção e um conflito. -->
```

## Registrar trabalho emergente

Se a decisão tomada durante a execução gerar trabalho novo diretamente ligado ao item, acrescente uma tarefa ou subtarefa no backlog existente no mesmo ciclo. Use `Ref:` com o ID que originou a decisão e registre dependências e contagens afetadas. Preserve estruturas e IDs existentes. Atribua apenas números livres no nível hierárquico correto. Trabalho independente deve ser encaminhado ao Create Tasks.

Use os scripts de [próximo ID em PowerShell](../../tlf-sdd-8-implementation-create-tasks/scripts/next-task-id.ps1) ou [próximo ID em shell](../../tlf-sdd-8-implementation-create-tasks/scripts/next-task-id.sh) quando disponíveis. Passe o prefixo pai e o caminho absoluto do backlog. Confirme novamente o ID livre na versão vigente antes de escrever. Preserve a criticidade definida para a tarefa e atualize a matriz, a cobertura e o resumo somente no alcance da mudança.

## Validar o backlog final

Valide o backlog final com o [script PowerShell](../../tlf-sdd-8-implementation-create-tasks/scripts/validate-tasks-template.ps1) ou com o [script de shell](../../tlf-sdd-8-implementation-create-tasks/scripts/validate-tasks-template.sh). Use os caminhos absolutos do script e do backlog. Se `config_path` for informado, valide a configuração e passe `--config` com o caminho resolvido. Se ela estiver omitida, use o padrão do Create Tasks e, quando o backlog usar um prefixo de fase inequívoco diferente do padrão, passe `--phase-prefix` com esse prefixo. Em ambiente sem os interpretadores, confira manualmente numeração, legendas, seções, cobertura, contagens e o próximo ID. Declare o método usado.

Compare novamente os itens concluídos com os checkboxes, a evidência registrada e o escopo. Diferencie divergências preexistentes dos efeitos da edição e encaminhe correções estruturais fora do escopo ao curador. Se a edição tiver problemas, corrija os que a execução introduziu e repita a conferência. Registre `backlog_update = updated` quando tiver gravado alterações no backlog e `unchanged` quando a execução não o tiver editado. Se alguma gravação não tiver confirmação final, relate o estado efetivamente encontrado e use resultado parcial quando houver progresso.
