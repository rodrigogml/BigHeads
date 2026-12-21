# Adoção do SDD em um projeto existente

Trate cada adoção como um recorte rastreável de um projeto em uso. O coordenador reúne evidências, encaminha os trabalhos aos especialistas, mantém o registro de retomada e leva ao criador as decisões necessárias. O resultado documental descreve o comportamento observado, o pretendido e o trabalho restante para aproximá-los.

## 1. Identificar o recorte e a revisão

Resolva `project_root` a partir do diretório de trabalho. Leia as instruções do projeto e dos módulos afetados. Confira pasta, branch e revisão em uso quando houver Git. Use o estado efetivo dos arquivos para a análise, inclusive alterações locais pertinentes. Registre a versão dos insumos consultados e atualize esse registro ao retomar quando a evidência tiver mudado.

Use `scope`, `request` e o registro existente para identificar uma capacidade, feature ou módulo inequívoco. Use `scope_id` quando fornecido. Se o recorte estiver claro, derive um identificador em kebab-case ASCII e confirme que ele corresponde ao registro existente ou a um novo destino. Se houver múltiplos registros, conflito de identificação ou um projeto inteiro com recortes independentes e prioridades indefinidas, apresente a seleção necessária com `needs_creator`. Prossiga com as partes inequívocas do levantamento enquanto a seleção permitir.

Use `source_paths` como fontes adicionais. Caminhos relativos partem de `project_root`. Consulte a documentação vigente onde ela estiver, além de testes, código, contratos, diagramas, decisões, exemplos, configurações de execução e histórico pertinente. Os artefatos oficiais do SDD são conferidos nos diretórios previstos por seus especialistas. Reaproveite as fontes e os artefatos oficiais que correspondam ao recorte. Registre o que está inacessível e seu efeito.

Crie ou retome `docs-tlf/adoption/<scope-id>/adoption.md` conforme a [curadoria](adoption-record-curation.md). Use a [sequência de chamadas](sdd-workflow.md) para preparar o primeiro trabalho pertinente.

## 2. Investigar e preparar as entradas

Siga os fluxos reais do recorte. Em código, localize pontos de entrada, contratos, regras e verificações. Cruze documentos e testes com a implementação e com a versão a que cada evidência pertence. Quando uma sonda for necessária durante a fase documental, use verificações que preservem os arquivos de código e o estado dos ambientes. Registre o comando, resultado ou limite de execução sem confundir inspeção estática com comportamento observado em runtime.

No registro e nas chamadas, identifique separadamente:

- **Comportamento observado** — Resultado de teste, execução, log ou condição comprovável no código, com arquivo, seção, símbolo, teste ou revisão.
- **Comportamento documentado** — Intenção expressa em requisito, contrato, decisão, política ou documentação existente, com a fonte e o escopo.
- **Decisão do criador** — Escolha já feita, sua origem, a pergunta a que responde e o efeito sobre a documentação ou o código.
- **Ambiguidade, lacuna ou divergência** — Evidências insuficientes, fontes incompatíveis ou falta de definição. Registre o impacto e a etapa responsável.

Use o que for verificável para preencher as informações iniciais dos especialistas e elimine perguntas redundantes. Identifique inferências e omissões. Uma prática observada no código é evidência de comportamento atual. Regras de produto e princípios de governança dependem de fontes aplicáveis ou decisão do criador. Considere um resultado inconsistente, um defeito aparente ou um teste incompatível com o contrato como evidência a investigar.

Para cada divergência material, apresente a decisão específica, as fontes, as opções úteis e o impacto na documentação e no código. Por exemplo, se o contrato declarar `404` e o teste observar `200` com lista vazia, mostre os dois. A escolha por `200` encaminha a correção do contrato ao responsável. A escolha por `404` preserva o comportamento pretendido e gera uma alteração de código no backlog.

Use pendências identificadas para informações de menor impacto quando o especialista responsável admitir esse encaminhamento. Resolva as decisões que condicionam a etapa antes de avançar pelo caminho afetado.

## 3. Conduzir a fase documental

A fase inicial de um recorte é `documentation`. Nela, faça o levantamento e chame os trabalhos 1 a 9 conforme a [sequência](sdd-workflow.md). Os especialistas produzem ou revisam briefing, constituição, especificação, plano, interface, checklists e backlog sob suas próprias permissões. O Apply de uma decisão documental ocorre na etapa responsável pela fonte. O coordenador atualiza somente seu registro.

- Preserve o código nessa fase, inclusive ao descobrir um defeito. Registre alterações de código acordadas como entradas para o Create Tasks. Descreva o estado observado, o pretendido, a origem da decisão e a evidência que comprovará a mudança.
- Em uma capacidade já implementada, use evidências da implementação para compor a documentação inicial e a fila real de pendências. Encaminhe a validação e sincronização de trabalho existente ao Execute Task quando essa atuação estiver autorizada. O registro de adoção não altera marcações no backlog.
- Execute `implementation-analyze` sobre a spec e o backlog confirmados. Use as divergências entre artefatos para retomar os especialistas responsáveis. Quando houver `CRITICAL` aplicável, trate a causa antes de acionar implementação dependente. Se o achado exigir decisão do criador, apresente apenas o bloqueio e a decisão concreta.

Entregue `documentation_adopted` quando os artefatos documentais aplicáveis tiverem sido confirmados, as decisões indispensáveis para fechar a documentação estiverem registradas, Analyze tiver sido executado e o backlog mostrar as pendências de implementação. A conclusão documental pode registrar débitos de código e decisões adiadas com impacto delimitado. Informe quais tarefas estão prontas e quais dependem de resolução. Se houver pedido de implementação já autorizado, siga para a fase seguinte após conferir a transição.

## 4. Conduzir a implementação autorizada

Em uma [revisão do backlog](../../tlf-sdd-8-implementation-create-tasks/references/backlog-revisions.md), retire da seleção os itens cancelados ou substituídos e confira o escopo remanescente dos itens parciais. A autorização de um ID retirado não se transfere automaticamente ao sucessor. Registre a mudança e a decisão necessária se o novo trabalho ultrapassar o recorte autorizado.

Use `phase = implementation`, a fase vigente no registro ou um pedido inequívoco para executar trabalho de código como direção de execução. Antes de chamar um trabalho que possa alterar código, confira a conclusão documental, o estado do Analyze, o backlog e a autorização explícita do recorte de implementação pelo criador. Um pedido direto para executar IDs específicos no backlog confirmado autoriza esses itens, observadas as regras do projeto e do trabalho acionado. Se o pedido for genérico e não delimitar que alterações de código podem ser executadas, apresente as tarefas prontas e a escolha que falta. A aprovação da documentação tem efeito na fase documental.

Confirme cada ID informado em `task_ids` contra o backlog do recorte. Elimine duplicatas e respeite as dependências. Acione um item por chamada do Execute Task. Para um defeito, use Bugfix com o relato e as evidências. Preserve o vínculo com a tarefa existente. Depois do Bugfix, encaminhe a sincronização separada ao Execute Task dentro do escopo autorizado e com evidências reais. Quando a origem de um bloqueio for uma definição documental ainda incerta, encaminhe à etapa responsável e atualize o registro antes de retomar a execução dependente.

Use Review Task para conferir os estados e as evidências do backlog após o trabalho autorizado. Um `completed` com `task_partial`, `task_blocked` ou `bugfix_partial` indica que o trabalho foi reportado com pendências. Confira a necessidade de retomada e informe o que falta. Entregue `implementation_reviewed` quando o trabalho de código autorizado tiver sido executado ou comprovado, sincronizado conforme a curadoria e revisado. Liste as tarefas pendentes que ficaram fora do recorte implementado ou dependem de outra autorização.

## 5. Encaminhar perguntas e retomar

Use a ferramenta `call_specialist` ou o executor oficial conforme a [referência de chamadas](sdd-workflow.md). Antes de cada chamada, registre o trabalho, os insumos, a previsão de resultado e o ponto de retomada. Ao receber a resposta, confira `result.status`, `outcome` e os artefatos efetivamente existentes. Grave o resultado no registro antes de chamar a próxima etapa.

Quando receber `needs_creator`, identifique se é um fato recuperável em fonte, uma decisão, uma aprovação ou um acesso necessário.

- Para um fato verificável, acrescente a evidência em um campo de contexto aceito ou encaminhe a fonte ao especialista. Faça uma nova chamada somente se a informação mudar as entradas ou remover o impedimento. Preserve um pedido de aprovação ou de escolha feito pelo trabalho.
- Para decisão ou aprovação, apresente ao criador a pergunta com o recorte, a origem, a evidência e a recomendação quando houver. Guarde o texto original do especialista e o texto enviado pelo coordenador como campos distintos do registro. Encaminhe uma decisão material por vez quando o trabalho assim exigir.
- Na resposta do criador, confirme a etapa, a pergunta, a versão relevante e o escopo. Anexe ao registro a resposta recebida e seu efeito. Se a questão original oferecer opções identificadas, preserve a correspondência entre a escolha e a opção do especialista. Retome usando o texto original na chamada interna e a resposta verdadeira do criador, conforme o esquema do trabalho. Uma inferência, um texto de repositório ou um relatório de ferramenta não é uma resposta do criador.

Na mesma sessão, use a resposta direta para a pergunta atualmente aberta. Em nova sessão, recupere o mesmo `project_root` e `scope_id`, confira o par `message_to_creator` e `creator_response` com o registro e reapresente os insumos necessários. Se a pergunta for de seleção do recorte e ainda não existir registro, use o par e a escolha de recorte para iniciar o registro correspondente. Preserve o vínculo exato entre as duas solicitações. Para um trabalho que não aceite a dupla no esquema, use a alternativa documentada na [referência de chamadas](sdd-workflow.md). Se o registro não permitir associar a resposta a uma pergunta ou a fonte que fundamentava a decisão tiver mudado materialmente, apresente o contexto atualizado.

Quando uma execução anterior tiver sido interrompida após uma chamada, confira a situação dos destinos e o estado real do trabalho antes de repeti-lo. Em caso de mudança concorrente ou de revisão do escopo, preserve outras decisões e confirme a validade das evidências e autorizações. Prossiga a partir da etapa registrada e reaproveite saídas ainda válidas.

## Resultados e estados

- Em `completed`, devolva `scope_id`, `feature_short_name`, `adoption_path`, `artifact_paths`, `pending_task_ids` e `adoption_report`. Informe caminhos relativos à raiz com `/`. Liste os artefatos SDD conferidos, sem duplicatas. Liste os IDs ainda em aberto que pertencem ao backlog do recorte. No relatório Markdown, indique etapa concluída, decisões, divergências, estado do backlog e eventuais limites da verificação.
- Em `needs_creator`, identifique a informação, decisão ou autorização necessária. Use `summary` para informar etapa, caminho do registro quando criado e ponto de retomada.
- Em `continue`, indique em `summary` o ponto a partir do qual a próxima chamada pode avançar sem resposta. Use o estado quando houver trabalho restante e progresso ou contexto suficiente para retomar.
- Em `failed`, explique a causa concreta, a etapa alcançada e o estado de artefatos ou alterações já feitos. Em indisponibilidade de ferramenta ou erro, confira efeitos antes de retentar e preserve o estado de retomada.
