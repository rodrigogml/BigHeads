# Auditar interações

Identifique canais, superfícies, requisitos, IDs `INT-*` e tarefa do recorte. Leia a fundação vigente e as escolhas aprovadas para a plataforma. Em canal legado sem fundação, use o contrato de interação, a constituição e os critérios aprovados disponíveis. Registre a ausência da fundação como lacuna. Deixe a regra e a origem reconhecíveis para que a conclusão possa ser verificada.

Para uma mudança que afete comunicação, avalie as regras aplicáveis ao comportamento alterado e reúna evidência reproduzível.

- GUI — Observe os estados habilitado, desabilitado e somente leitura, as affordances de edição, o resultado da ativação de botões e as variações nos tamanhos ou métodos de entrada relevantes.
- Botões — Para `gui.button-types`, use os [cenários de classificação e ativação](buttons.md). Confira o limite de primários, o atalho no contexto ativo e a comunicação das ações de risco.
- Componentes básicos — Use os [cenários dos controles](basic-components.md) para verificar dicas, tags, escolhas, marcação em tabelas, foco e preservação de estado em abas, além de edição e erros externos em campos de texto.
- Tipografia e atalhos — Use os [cenários das diretrizes de GUI](visual-guidelines.md) quando o recorte alterar texto, fontes, escalas, ações ou comportamento de teclado. Confira legibilidade e foco na escala e escrita pertinentes. Reproduza a resolução do atalho no contexto ativo e compare com o comando visível quando houver atalhos próprios.
- Console — Execute cenários controlados com comandos, argumentos válidos e inválidos e, quando aplicável, modo sem interação. Registre saída e código efetivamente observados.
- Relatórios, e-mails e notificações — Renderize ou consulte uma prévia local com entradas controladas. Verifique cabeçalhos, períodos, totais, vazio, motivo do envio e ação esperada conforme o artefato.
- Mensagens — Em uma falha, confirme se a mensagem identifica o que aconteceu, onde isso afeta a pessoa e a correção ou o próximo passo disponível. Cite a saída observada.
- Campos e mensagens — Use os [cenários dos componentes fundamentais](fundamental-components.md) para conferir isolamento de valores, contexto da mensagem, rótulo e erro vinculados, transições de estado, seleção regional e edição com composição quando incidirem.
- Fundamentos — Aplique os cenários de auditoria da [referência de fundamentos](fundamentals.md) às regras efetivas do recorte. Confira tema e escalas na GUI, cobertura e recuperação de traduções, contexto regional, valores em edição e saída, direção e integridade de textos mistos conforme a incidência.
- Iconografia — Confira a [política de iconografia](iconography.md) na fundação vigente. Verifique a aplicabilidade em cada canal do recorte e, quando incidir, confira chave, ativo efetivo, sentido, variante carregada e identificação acessível. Uma chave em contexto incorreto, um ativo quebrado ou uma violação da política de tamanho gera achado obrigatório.

Use alterações reais e informações de fluxo para delimitar a incidência. Uma regra fora do recorte recebe `n/a` com a justificativa concreta. Ausência de ambiente ou de prova para regra incidente é `unverified`. Um texto planejado ou código presente pode comprovar o que o contrato ou template contém. A comprovação de comportamento em runtime depende de evidência desse comportamento. Use prévias e fixtures locais para verificação de e-mails e notificações.

## Apurar e entregar

Execute `python -B <script> audit <raiz>` com JSON UTF-8 pela entrada padrão. Envie `scope`, `channels` e `checks`. Inclua `task_id` quando informado. Quando o recorte abranger superfícies identificadas, envie `surfaces` com o mapa do canal para a lista de IDs `SURF-*`. Para cada verificação use `rule_id`, `channel`, `location`, `state` e `evidence`. Inclua `surface` quando corresponder a um ID no mapa e `recommendation` quando houver orientação específica. Inclua as superfícies afetadas quando houver variações aprovadas. Os estados são `conforming`, `nonconforming`, `unverified` e `n/a`. A ausência de uma verificação efetiva aparece como `unverified`. Forneça `legacy_rules` para contratos vigentes aplicáveis em canais ainda sem fundação, com `rule_id`, `channel`, `location` e `required`. Cite a referência exata do contrato.

Use diretamente os valores de `audit_report`, `findings`, `blocking_count` e `report_path` da execução do auxiliar nas saídas de `audit_completed`. Uma regra obrigatória aplicável com resultado `nonconforming` ou `unverified` é bloqueadora. Os achados de recomendações formam pendências. Cada achado preserva regra, cenário, localização, evidência e encaminhamento.

Quando o chamador solicitar `save_report: true` ou pedir expressamente a gravação, use `--save`. O destino é sempre `docs-tlf/interaction-standards/audits/<id>/report.md`. Quando também solicitar `save_evidence: true` e houver arquivos autorizados, envie `attachments` com seus caminhos relativos à raiz. O auxiliar salva as cópias na pasta `evidence/` dessa auditoria. Uma solicitação conflitante de cópia sem relatório salvo requer esclarecimento. Referencie as evidências existentes quando entregando em leitura. Confira a autorização da curadoria antes de salvar e mantenha a fundação e o backlog como insumos.

Use `needs_creator` para uma escolha ou autorização que impeça identificar o recorte, `continue` para retomada possível sem resposta e `failed` para impedimento do trabalho. Registre a etapa alcançada e os arquivos efetivamente gravados.
