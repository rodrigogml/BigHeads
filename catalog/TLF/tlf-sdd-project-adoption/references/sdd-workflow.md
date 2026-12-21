# Chamadas aos especialistas SDD

## Usar o executor

Na sessão iniciada pelo BigHeads, use a ferramenta MCP `call_specialist` do servidor `bigheads_specialists`. Passe `request` contendo `specialist_id`, `work_id` e `inputs`. Use os IDs exatos do manifesto e a raiz consumidora resolvida. Se a ferramenta estiver indisponível, use o [executor local](../../../../scripts/call-specialist.py) com o Python da instalação do BigHeads e o Codex autenticado conforme a [documentação](../../../../docs/specialist-structure.md#chamar-um-especialista-pelo-executor). Prefira o ambiente local em `scripts/.venv` quando estiver configurado. Envie o mesmo JSON pela entrada padrão com `scripts/call-specialist.py -`, resolvendo o caminho do script a partir da raiz do BigHeads. Siga as regras de pasta, branch e ambiente do projeto.

Exemplo de chamada após a escolha do recorte.

```json
{
  "specialist_id": "tlf-sdd-1-discovery-briefing",
  "work_id": "discovery-briefing",
  "inputs": {
    "project_root": "C:/projetos/exemplo-consumidor",
    "source_document": "docs-tlf/adoption/consultar-pedidos/adoption.md",
    "request": "Prepare o briefing de adoção da consulta de pedidos. Consulte as fontes do registro e diferencie os comportamentos comprovados das decisões em aberto."
  }
}
```

Consulte o esquema do trabalho antes de montar cada chamada. Envie somente campos aceitos. Use `request` quando existir para indicar recorte, evidências e decisões aplicáveis. Quando houver um campo especializado, use-o para a referência correspondente. Cite fontes existentes e o resultado observado. Trate caminhos devolvidos como relativos a `project_root` quando o esquema assim definir e confira se identificam o artefato e o recorte esperados.

O executor valida a entrada e a saída. Leia `result.status` e `result.outcome` para decidir o próximo trabalho. Antes de avançar, confira os arquivos e precondições da etapa seguinte. Se a chamada falhar ou a resposta estiver ausente, verifique os efeitos no projeto antes de repeti-la. Confirme um novo trabalho delegado somente após receber a resposta real do executor. Se o MCP e o CLI permanecerem indisponíveis, retorne `failed` para a etapa e mantenha o registro apto à retomada. Durante a falha, a escrita direta continua limitada ao registro e à sua curadoria.

## Fase documental

Sempre inclua `project_root`. Os campos abaixo complementam a chamada conforme o recorte e os artefatos disponíveis.

| Etapa e especialista | Trabalho | Entrada e condição de avanço |
|----------------------|----------|------------------------------|
| [1 · Discovery Briefing](../../tlf-sdd-1-discovery-briefing/specialist.md) | `discovery-briefing` | Use o registro ou uma fonte pertinente em `source_document` e sintetize o contexto em `request`. Encaminhe a entrevista e a confirmação de gravação quando solicitadas. De `briefing_saved`, use `briefing_path` confirmado. |
| [2 · Discovery Constitution](../../tlf-sdd-2-discovery-constitution/specialist.md) | `discovery-constitution` | Use `briefing_path` e `request` para contexto e princípios comprovados ou acordados. Quando houver constituição oficial aplicável que já atenda ao recorte, reutilize-a e registre a conferência. Para criação ou emenda, use `constitution_path` e a versão confirmados pelo trabalho. |
| [3 · Specification Specify](../../tlf-sdd-3-specification-specify/specialist.md) | `specification-specify` | Forneça `feature_description` com comportamento observado, decisões e lacunas explícitas. Informe `feature_short_name`, `briefing_path` e `constitution_path` quando disponíveis. Registre a confirmação exigida na triagem. `spec_created` e `spec_already_exists` fornecem `spec_path` e `feature_short_name`. Para `request_routed`, registre a rota indicada e resolva a aplicabilidade com o criador antes de seguir pelo fluxo que depende da spec. |
| [4 · Specification Clarify](../../tlf-sdd-4-specification-clarify/specialist.md) | `specification-clarify` | Use `spec_path`, `feature_short_name`, `briefing_path` e `constitution_path`. Preserve a semântica das perguntas, opções e respostas. Confira a spec após a clarificação. Para `clarification_stopped`, avalie o impacto das questões adiadas e retome somente o caminho sustentado. |
| [5 · Planning Plan](../../tlf-sdd-5-planning-plan/specialist.md) | `planning-plan` | Use `spec_path`, `feature_short_name`, os insumos de Discovery e `request` com a arquitetura observada e as decisões. De `plan_ready`, use `plan_path`, a lista `artifacts[].path` e `interface_design_applicability`. |
| [SDD Interaction Standards](../../tlf-sdd-interaction-standards/specialist.md) | `define-interaction-standards` | Depois de Plan, confira a tabela de comunicação e execute o [gate de adoção](../../tlf-sdd-interaction-standards/references/foundation.md) com `--adoption` antes do detalhamento. Se a fundação precisar ser criada ou completada, informe `project_root`, `channels`, `scope` e as fontes verificadas, incluindo o inventário de ícones quando houver. Uma adoção sem comunicação deve ter `N/A` no plano. Use `channels: []` se o projeto inteiro estiver fora da comunicação com usuários. Confirme `foundation_ready`, registre `foundation_path` e `artifact_paths`, confira `iconography.md` e repita o gate. A etapa também se aplica quando Interface Design estiver fora do escopo. Para planos anteriores sem a tabela, encaminhe a atualização ao Planning Plan. |
| [6 · Planning Interface Design](../../tlf-sdd-6-planning-interface-design/specialist.md) | `planning-interface-design` | Quando o plano marcar `REQUIRED`, use `feature_short_name`, `spec_path`, `plan_path` e `request` com o estado atual e as decisões de interação. Avance com `interface_spec_ready`, `validation_status = PASS` e arquivo conferido. Quando a interface estiver fundamentadamente fora do recorte, registre `N/A` e a justificativa do plano ou `interface_design_not_applicable`. Se essas indicações divergirem, retome o responsável pela decisão. |
| [7 · Planning Checklist](../../tlf-sdd-7-planning-checklist/specialist.md) | `planning-checklist` | Use `feature_short_name`, `spec_path`, `domain` e `request` para o domínio pertinente. Registre `checklist_path` e achados que impliquem decisão ou tarefa. Avalie domínios adicionais conforme o recorte e as evidências. |
| [8 · Implementation Create Tasks](../../tlf-sdd-8-implementation-create-tasks/specialist.md) | `implementation-create-tasks` | Use `feature_short_name`, `spec_path` e `request` com os trabalhos acordados, as divergências, suas fontes e as verificações esperadas. O registro pode complementar a spec em `source_document`. Use `backlog_path` de `backlog_ready` e confira os IDs e as dependências. |
| [9 · Implementation Analyze](../../tlf-sdd-9-implementation-analyze/specialist.md) | `implementation-analyze` | Use `feature_short_name`, `spec_path`, o `backlog_path` como `tasks_path` e `technical_analysis` quando o recorte incluir análise técnica. Use `request` para indicar o foco. De `analysis_completed`, registre achados, cobertura e efeitos sobre a prontidão do backlog. |

Reaproveite os artefatos oficiais existentes quando os caminhos e o conteúdo aplicável estiverem confirmados. Registre os passos reaproveitados e os que ficaram fora do recorte com justificativa. Encaminhe ao especialista responsável a revisão que os contratos permitirem. A criação de uma versão, a edição de uma existente e a avaliação em leitura seguem o trabalho e a autorização correspondentes. Preserve as confirmações e aprovações que o trabalho exigir.

### Quando a spec existente precisar mudar

`spec_already_exists` identifica a spec. Confira se o comportamento decidido já está representado. Para uma ambiguidade vigente, use Clarify. Para uma alteração funcional solicitada dentro da adoção, siga o recorte abaixo, inclusive em retomadas.

1. Use `specification-revise` de Specify em `preview` com `change_request` e a identificação da spec. Para aplicar `revision_proposed`, confira a autorização da proposta e envie `mode: apply` com os `result.outputs` como `proposal`. Preserve o escopo das decisões. Em `request_routed`, confira a orientação antes de seguir.
2. Se precisar dimensionar as consequências, use `change-impact` de Analyze com a mesma proposta ou com `change_request` e a identificação da spec. O trabalho admite consulta antes da aplicação e sem backlog. Use `impact_analyzed` como diagnóstico. A auditoria de consistência da etapa 9 continua a cargo de `implementation-analyze`.
3. Após `spec_revised` ou `spec_unchanged`, confira a [spec vigente](../../tlf-sdd-3-specification-specify/references/revision-consumption.md) e reavalie os vínculos afetados no registro. Reaproveite decisões e evidências válidas. Encaminhe apenas as adequações necessárias ao responsável, indicando em `request`, quando aceito, o trecho vigente, a origem da mudança e o que falta. Confira de novo a auditoria da etapa 9 se os insumos analisados mudarem.

## Fase de implementação

Confira o recorte autorizado antes de executar cada tarefa. Use o `backlog_path` confirmado como `tasks_path`. Para mudanças de comunicação, confirme que Execute Task obteve a auditoria de Interaction Standards e registrou as evidências e os bloqueios antes de concluir a tarefa.

| Especialista | Trabalho | Entrada e verificação |
|--------------|----------|-----------------------|
| [10 · Implementation Execute Task](../../tlf-sdd-10-implementation-execute-task/specialist.md) | `implementation-execute-task` | Use `task_id`, `feature_short_name`, `tasks_path` e `request` com as decisões e evidências relevantes. Em `task_completed`, confira as marcações no backlog e o relatório. Em `task_partial` ou `task_blocked`, registre os efeitos e as pendências. |
| [12 · Implementation Bugfix](../../tlf-sdd-12-implementation-bugfix/specialist.md) | `implementation-bugfix` | Use `mode = fix` apenas para a correção autorizada, com `bug_report` ou as demais evidências aceitas, `expected_behavior` quando conhecido e `task_id` e `tasks_path` quando vinculados. Registre o resultado e passe ao Execute Task as evidências de trabalho comprovado para sincronização. Preserve autorizações específicas do Bugfix. |
| [11 · Implementation Review Task](../../tlf-sdd-11-implementation-review-task/specialist.md) | `implementation-review-task` | Use `feature_short_name`, `tasks_path` e `request` com o recorte de revisão. A entrega padrão é na resposta. Use `save_report` ou `report_path` quando houver solicitação de gravação da revisão. Confira as evidências em `review_completed`. |

## Retomar uma etapa

Use a sessão original quando o executor permitir. Para uma nova chamada com campos de retomada suportados, reapresente as entradas da chamada e as referências atualizadas. Passe em `message_to_creator` a solicitação original do especialista acionado e em `creator_response` a resposta correspondente recebida do criador. Se houver conversa em várias rodadas, preserve no contexto os fatos e decisões aceitos anteriormente, pelas referências e pelos campos que o trabalho admitir. Atualize o registro a cada rodada. O [contrato de retomada](../../../../docs/specialist-structure.md#10-interação-com-o-criador-e-retomada) define a associação entre pergunta e resposta.

`implementation-analyze`, `implementation-execute-task` e `implementation-review-task` aceitam `request` como contexto e seus esquemas atuais não declaram o par. Depois de resolver a pendência declarada, faça uma chamada nova com os campos aceitos e a decisão aplicável em `request`. Para `specification-revise` e `change-impact`, use o par de retomada com as entradas da modalidade original. Se a autorização ou o material depender de uma condição que continua em aberto, preserve a etapa pendente. Trate respostas insuficientes e confirmações fora do recorte como questões abertas.
