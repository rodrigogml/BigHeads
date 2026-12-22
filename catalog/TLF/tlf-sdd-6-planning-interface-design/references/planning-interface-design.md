# Planning Interface Design

Converta a cobertura funcional da spec e as decisões arquiteturais do plano em telas, comandos, estados e regras verificáveis. O resultado é o contrato técnico de interação da feature para checklist, planejamento de tarefas e validação.

## Entradas e recursos

- `project_root` é obrigatório e deve apontar para a raiz acessível do projeto consumidor. Resolva um caminho relativo a partir do diretório de trabalho.
- `feature_short_name`, `spec_path` e `plan_path` são opcionais. O identificador tem de duas a quatro palavras em kebab-case ASCII, com letras minúsculas e dígitos. Resolva caminhos relativos a partir de `project_root`. Use o identificador para localizar `docs-tlf/specs/<feature-short-name>/spec.md` e `docs-tlf/planning/<feature-short-name>/plan.md`, ou derive-o do caminho fornecido. Todos os campos presentes devem apontar para a mesma feature. Se divergirem, solicite a escolha ao criador.
- `request` é opcional. Use-o para identificar o recorte da criação ou da revisão. Se omitido ou em branco, use o escopo de interação humana da spec e do plano.
- `message_to_creator` e `creator_response` são campos opcionais de retomada. Omita ambos na chamada inicial. Na mesma sessão, retome com a resposta. Sem a sessão original, reapresente as entradas, a solicitação e a resposta correspondentes e o contexto necessário para recuperar a feature, as fontes, as decisões e a cota de perguntas restante.
- A execução exige acesso de leitura à spec, ao plano e às instruções aplicáveis. Para uma feature com interação humana, exige também as referências do especialista, capacidade de executar o validador com Python 3 e autorização de escrita nos destinos da feature. A captura de evidência do estado atual depende de acesso ao aplicativo e de uma ferramenta de captura, quando disponíveis.

## Entregáveis

Para uma feature com interação humana afetada, produza `docs-tlf/interface-design/<feature-short-name>/interface-spec.md` usando o [template original](../templates/interface-spec.md). Use o Markdown como fonte de verdade dos comportamentos. Inclua wireframes de baixa fidelidade como diagramas no documento ou em `wireframes/` dentro da pasta da feature. Quando capturar evidência do estado atual, salve-a em `evidence/` nessa mesma pasta ou referencie uma captura existente do projeto. Use nomes descritivos em minúsculas para arquivos auxiliares no diretório curado e links relativos a partir do documento que os referencia.

Retorne `N/A — sem superfície de interação humana` para features sem interação humana afetada. Nesse caso, entregue a justificativa na resposta e não crie `interface-spec.md` vazio nem inicialize a curadoria. Aplique a [curadoria de Interface Design](interface-design-curation.md) nas gravações autorizadas.

## Etapa 1 — Aplicabilidade e insumos

Localize a feature e confirme os caminhos resolvidos da spec e do plano. Sem identificador ou caminhos, liste os pares disponíveis e peça ao criador que selecione a feature. Se a spec estiver ausente, indique o SDD Specification Specify. Se o plano estiver ausente, indique o SDD Planning Plan. Use `failed` quando o insumo obrigatório estiver indisponível e a execução depender de que esse trabalho seja realizado antes da retomada.

Leia a spec e o plano e verifique se a feature cria, altera ou remove interação humana. Considere CLI, TUI, desktop, web desktop, web responsiva, Android, iOS e outras superfícies operadas por pessoas. API, webhook, evento, fila e tarefas agendadas consumidos apenas por sistemas são descritos em seus contratos. A existência de uma superfície humana no projeto só torna a etapa aplicável quando a feature afeta a interação.

Quando a spec mudar, aplique as [regras de revisão](../../tlf-sdd-3-specification-specify/references/revision-consumption.md). Confira se o plano sustenta os novos aceites. Diferencie a retirada de uma interação apenas planejada da remoção de uma interação existente. A remoção a executar exige Interface Design. Se a revisão dispensar toda interação humana, preserve os arquivos anteriores e identifique na resposta o que perdeu aplicabilidade.

Se a spec e o plano confirmarem que a feature não afeta interação humana, use `interface_design_not_applicable`. Se a aplicabilidade indicada no plano divergir das mudanças da spec, informe a divergência e peça a confirmação ou revisão do insumo responsável antes de concluir.

Para uma feature aplicável, verifique se a spec está clara e se o plano já define a stack, a arquitetura e os contratos que afetam as interações. Lacunas funcionais vão ao SDD Specification Clarify. Lacunas de tecnologia, arquitetura, design system ou contrato vão ao SDD Planning Plan. Use `needs_creator` para encaminhar a decisão necessária ou aguardar o insumo revisado. Preserve a spec, o plano, o catálogo e os contratos como fontes de leitura.

Consulte a seção Comunicação com o usuário do plano e a [fundação vigente](../../tlf-sdd-interaction-standards/references/foundation.md). Antes do detalhamento, execute o auxiliar `standards.py gate` com `--plan` relativo à raiz. Use `--adoption` quando a chamada vier da adoção do SDD. Se `blocked` for verdadeiro, retorne `needs_creator`, identifique o canal e encaminhe ao SDD Interaction Standards. Para canais legados em `legacy_channels`, registre a lacuna e prossiga com os contratos vigentes. Quando a seção estiver ausente em um plano anterior, confira o recorte real e encaminhe a atualização ao Planning Plan se houver introdução de canal ou adoção de comunicação existente.

## Etapa 2 — Contexto e estado atual

Leia as instruções do projeto e as fontes aplicáveis, quando disponíveis:

- `docs-tlf/planning/interaction-surfaces.md` para IDs e decisões por superfície.
- `docs-tlf/interaction-standards/gui.md` e o catálogo de layouts da fundação, quando indicado, para as composições compartilhadas aplicáveis à feature.
- Para componentes reutilizáveis de GUI, consulte o [manual de uso](../../tlf-sdd-interaction-standards/references/component-usage.md) em `gui.md` ou nas fichas de `components/` ali vinculadas. Compare as capacidades e os exemplos com a biblioteca adotada. Quando houver mudança compartilhada, consulte também `Impacto em componentes compartilhados` no plano.
- `docs-tlf/constitution/constitution.md` para princípios e critérios de qualidade.
- `docs-tlf/planning/<feature-short-name>/contracts/*.md` e `data-model.md` para contratos e dados.
- Para valores exibidos, recebidos ou editados, confronte as fontes de domínio e os contratos com as matrizes de `docs-tlf/interaction-standards/foundation.md` quando disponíveis. Identifique onde a representação pode alterar o significado ou a precisão.
- Para falhas, `docs-tlf/interaction-standards/messages.md` e a fonte técnica indicada no plano ou contrato da operação, inclusive `docs-tlf/planning/error-catalog.md` quando adotado. Em canal sem fundação, use as decisões aprovadas disponíveis e indique a lacuna.
- Telas, componentes, rotas, menus, comandos e handlers existentes no escopo.
- `docs-tlf/interface-design/<feature-short-name>/interface-spec.md` e seus artefatos auxiliares nas revisões.

Antes de detalhar uma alteração de interface existente, localize e registre o caminho ou identificador real. Distinga comportamento atual e desejado. Capture uma imagem de referência quando houver acesso autorizado ao sistema executável e capacidade de captura. Quando a captura não estiver disponível, registre evidência textual com os caminhos consultados e a limitação. Reutilize componentes, convenções de navegação, padrões de comandos e design system compatíveis. Para datas de documentos novos, consulte a data local do ambiente ou o fuso indicado pelo criador. Preserve a data de criação de documentos existentes.

## Etapa 3 — Cobertura e inventário

Use os IDs `SURF-*` estáveis do catálogo, como `SURF-WEB-ADMIN` e `SURF-IOS-CUSTOMER`. Se faltar a decisão ou o identificador de uma superfície aplicável, encaminhe a lacuna ao SDD Planning Plan. Classifique cobertura por superfície:

- `FULL` — Todo o escopo da feature entra nesta entrega.
- `PARTIAL` — Somente o subconjunto indicado entra. Identifique o que foi incluído e excluído.
- `DEFERRED` — A superfície é relevante e ficará para entrega futura. Indique o motivo e o horizonte, quando conhecido.
- `N/A` — A feature não se aplica à superfície. Justifique.

Registre as diferenças intencionais entre canais e confira a paridade apenas quando estiver prevista. Identifique cada tela, diálogo, painel, notificação, comando ou fluxo com um `INT-<SURFACE>-NNN` único, como `INT-WEB-001` ou `INT-CLI-001`. Classifique cada alteração como `NEW`, `MODIFIED`, `REMOVED` ou `UNCHANGED`. Nas revisões, preserve o ID de cada interação que já esteja identificada e mantenha as referências cruzadas.

Nas interações afetadas, confronte ações, estados, contratos, wireframes e evidências com o comportamento vigente. Mantenha o `INT-*` quando a interação continuar a mesma, ainda que os requisitos tenham sido divididos ou consolidados. Atualize seus vínculos. Para interações substituídas, registre origens, sucessoras e motivo fora das seções de cobertura, inventário, detalhes e rastreabilidade. Reserve os IDs retirados.

Use `REMOVED` para uma remoção prevista em story ou requisito vigente. Mantenha o detalhe, a evidência do estado atual e o resultado esperado após a remoção. Uma interação apenas histórica fica fora das tabelas e contagens vigentes. Preserve capturas anteriores com seu contexto e confira se ainda representam o estado observado antes de reutilizá-las.

## Etapa 4 — Clarificação

Faça uma pergunta por vez, com até sete perguntas por execução. Consulte o criador somente quando houver decisão material que afete comportamento, arquitetura já aprovada, acessibilidade, tarefas ou estratégia de validação. Preserve a escolha de tecnologia do plano e o escopo da spec. Trate as lacunas desses insumos conforme a etapa 1.

Priorize em ordem:

1. Superfícies e cobertura.
2. Atores, permissões e ações críticas.
3. Navegação e transições.
4. Estados de erro, vazio, offline e processamento.
5. Responsividade, adaptação e métodos de entrada.
6. Acessibilidade e localização.
7. Telemetria e detalhes visuais materiais ainda não inferíveis.

Use `needs_creator` com a pergunta ou ação necessária. Em `summary`, registre a feature, a quantidade de perguntas já feitas e as decisões relevantes para a retomada. Se a cota acabar sem decisões suficientes para uma spec válida, informe as pendências e o encaminhamento antes de concluir a execução. Retome apenas com o contexto confirmado e respeite a cota da mesma execução.

## Etapa 5 — Especificação

Preencha o [template](../templates/interface-spec.md) conservando os títulos, rótulos e tabelas que o validador reconhece. Use uma única ocorrência de cada seção obrigatória e mantenha os detalhes vigentes em `## Interaction Details`. Use links relativos para a spec, o plano, o catálogo de superfícies e os contratos. Mantenha `Current-State Evidence` quando alguma interação modificar ou remover interface existente. Refira os IDs das regras de comunicação aplicadas a cada interação e encaminhe novas regras de apresentação ou conteúdo ao SDD Interaction Standards.

Para interações com ícones, vincule `docs-tlf/interaction-standards/iconography.md` em `Communication Standards` e registre as chaves efetivas por interação. Confira significado, contexto e tamanho de uso. Quando a alteração introduzir símbolo ou uso ainda sem definição, encaminhe a decisão ao SDD Interaction Standards antes de especificar a adoção da chave.

Para cada `INT-*`, detalhe:

- Superfície, tipo e mudança, propósito, atores, permissões e ponto de entrada.
- Navegação, hierarquia de conteúdo, dados exibidos, ações, transições, validações e feedback.
- Para valores sujeitos a conversão, vincule em `Content and Data` a regra de `foundation.data-formatting` quando adotada e detalhe o que a pessoa vê, pode digitar ou limpar. Em `Integration and Contracts`, indique como a interação preserva o valor sem edição e como transmite uma mudança explícita. Distinga a saída humana da automatizada, quando coexistirem. Em `Validation and Feedback`, descreva o efeito de atingir ou exceder limites e a recuperação diante de entrada ambígua ou inválida.
- Nas interações com falhas, aplique a [apresentação de erros entre camadas](../../tlf-sdd-interaction-standards/references/error-messages.md). Em `Integration and Contracts`, vincule a origem por escopo e código ou condição. Em `Validation and Feedback`, associe os casos aplicáveis à mensagem, ao campo, item ou resumo e à recuperação permitida. Defina a contingência para respostas desconhecidas ou incompletas. Para respostas assíncronas, indique como reconhecer a solicitação e a revisão enviadas, localizar o item após reordenação e impedir que um retorno superado substitua o estado atual.
- Estados `initial`, `loading`, `empty`, `ready`, `processing`, `success`, `validation-error`, `remote-error`, `offline`, `access-denied` e `partial-stale`. Registre a apresentação, as ações e a transição de saída. Para estados inaplicáveis, use `N/A — motivo`.
- Responsividade e adaptação, métodos de entrada, acessibilidade e localização.
- Componentes e tokens reutilizados ou novos e a origem do design system. Para componentes compartilhados de GUI, em `Components and Design System`, vincule a ficha aplicável e identifique a capacidade consumida, a configuração e o efeito esperado neste `INT-*`. Quando faltar o manual, registre a fonte disponível e a lacuna para o SDD Interaction Standards. Distinga uma capacidade planejada de uma API comprovada.
- Layout compartilhado, quando aplicável. Em `Shared Layout`, vincule a ficha pelo identificador estável, por exemplo, `[Área de revisão](../../interaction-standards/components/layouts.md#area-de-revisao)`. Registre neste `INT-*` o conteúdo das regiões, os estados, a adaptação e as variações da feature. Em uma composição própria da feature ou sem catálogo compartilhado, omita o campo e descreva a composição no detalhe da interação.
- Integrações, operações e campos consumidos, telemetria e exclusões de dados sensíveis. Aponte o contrato técnico para definições e payloads completos.
- Necessidade e localização do wireframe e vínculo com stories, requisitos, critérios de sucesso e contratos.

Use [interfaces gráficas](graphical-ui.md) para web, mobile e desktop, e [CLI e TUI](cli-tui.md) para terminal. Aplique [rastreabilidade](traceability.md) a todas as superfícies e interações. Na tabela `Traceability`, cada interação deve mapear para pelo menos uma story ou requisito funcional e para o contrato pertinente quando houver consumo externo.

Se a feature exigir um novo layout compartilhado ou uma mudança material num contrato aprovado, encaminhe a necessidade ao SDD Interaction Standards, com as superfícies, as razões e o impacto da mudança. O catálogo é insumo de leitura. Use `needs_creator` se faltar uma decisão indispensável para especificar o recorte.

Quando houver [impacto compartilhado](../../tlf-sdd-interaction-standards/references/component-impact.md), relacione os consumidores do plano aos `INT-*` desta feature, inclusive usos indiretos por composição. Registre o que muda e o que deve permanecer estável em cada interação. Encaminhe consumidores ou incompatibilidades descobertos ao SDD Planning Plan e indique os exemplos afetados ao SDD Interaction Standards. Preserve o plano, o manual e as especificações das demais features.

## Etapa 6 — Wireframes

Exija wireframe de baixa fidelidade para tela gráfica nova, alteração estrutural de layout, mudança de navegação ou hierarquia e transformação responsiva que não fique inequívoca em texto. Mudanças isoladas de texto, validação ou estilo simples e CLI/TUI podem ser especificadas em texto. Para uma TUI cuja organização não esteja clara, use a referência de terminal para considerar um mapa textual.

Quando o wireframe usar um layout compartilhado, identifique suas regiões e ilustre o preenchimento, as adaptações e as variações da feature.

Registre `REQUIRED`, `OPTIONAL` ou `N/A` por interação. Para `REQUIRED`, inclua o diagrama no próprio detalhe com `**Wireframe**: EMBEDDED` ou use o caminho relativo do arquivo em `wireframes/`. Verifique que o diagrama incorporado existe e que o arquivo externo, quando usado, resolve dentro da pasta de wireframes da feature. Anote o ID da interação, as regiões e os estados relevantes. A especificação textual governa o comportamento e o wireframe ilustra a organização.

## Etapa 7 — Validação e publicação

Execute [o validador original](../scripts/validate-interface-spec.py) com Python 3. O diretório de trabalho é a raiz do projeto consumidor. Resolva o caminho absoluto do script a partir do diretório do especialista e passe o caminho absoluto do documento a validar. Use a instalação do Python disponível no ambiente.

```text
python "<diretório-do-especialista>/scripts/validate-interface-spec.py" "<raiz-do-projeto>/docs-tlf/interface-design/<feature-short-name>/interface-spec.md"
```

Além da validação estrutural, confira semanticamente:

- Cada superfície `FULL` ou `PARTIAL` tem ao menos um `INT-*`, e diferenças entre canais estão fundamentadas.
- Cada item de inventário tem detalhe e rastreabilidade consistente, e os IDs `SURF-*` correspondem ao catálogo.
- Todos os estados canônicos foram definidos ou têm justificativa, e as regras de acessibilidade, entrada, responsividade e localização são verificáveis.
- Quando a apresentação abreviar um valor editável, o detalhe permite verificar o que acontece ao salvar sem modificá-lo e ao alterá-lo explicitamente. Cada mudança de precisão ou unidade corresponde a uma decisão aprovada.
- O tratamento das falhas confere com o contrato e a política do canal. Nos casos aplicáveis, a interação preserva o rascunho, indica o foco ou destino, delimita resultados parciais e prevê como confirmar efeitos incertos antes de repetir a operação.
- Cada vínculo em `Shared Layout` aponta para a ficha aplicável no catálogo do projeto. As regiões, os estados e as variações declarados para a interação são coerentes com a ficha.
- Os usos compartilhados no recorte estão coerentes com a capacidade documentada e a mudança planejada. Lacunas de documentação e dependências de migração têm encaminhamento.
- Cada wireframe obrigatório realmente existe como diagrama ou arquivo e está associado à interação certa.
- As decisões respeitam spec, plano, constituição e contratos. Os links para insumos e artefatos apontam para arquivos conferidos.
- A especificação está livre de `TODO`, placeholders e `[NEEDS CLARIFICATION]` e o `Validation Summary` corresponde à revisão.

Prepare e valide o conjunto antes de publicar. Um conjunto preparado em área temporária de trabalho deve usar os mesmos caminhos relativos entre spec e wireframes. Para conferir um `Shared Layout` nessa etapa, acrescente `--project-root "<raiz-do-projeto>"` ao comando. O validador consulta o catálogo na raiz consumidora e resolve os wireframes a partir da spec preparada. No destino final, a raiz é inferida pelo caminho canônico da spec. Revise também os links no destino final. Corrija falhas no escopo e repita as verificações afetadas. Se o Python ou o script estiver indisponível, use `failed`. Se uma decisão externa impedir a validação, use `needs_creator` com o impedimento.

Após conferir a autorização e a [curadoria](interface-design-curation.md), grave os arquivos auxiliares antes da spec, preserve o conteúdo fora do escopo e reexecute o validador sobre o documento efetivamente gravado. Se houver mudança concorrente, releia os arquivos e reavalie antes de prosseguir. Se houver falha parcial, informe o que foi gravado e o que ficou pendente. Checklist e backlog dependem da validação estrutural e semântica aprovada.

## Etapa 8 — Relatório e estados

Informe o caminho da spec, a quantidade de superfícies e interações, a quantidade de interações com wireframe obrigatório, os caminhos dos arquivos auxiliares, as fontes consultadas e o resultado da validação. Indique o checklist nos domínios `interface` e `ux` quando aplicáveis, a decomposição rastreável por `INT-*` e a análise de consistência depois da criação das tarefas.

- **Spec de interface pronta** (`interface_spec_ready`) — A spec gravada e os artefatos auxiliares foram conferidos. Use `completed` com `feature_short_name`, `interface_spec_path`, `surface_count`, `interaction_count`, `required_wireframe_count`, `wireframe_paths`, `evidence_paths`, `validation_status` igual a `PASS` e `curation_file_created`. Conte as linhas da matriz e do inventário e as interações marcadas como `REQUIRED`, inclusive com diagrama incorporado. Use caminhos relativos à raiz com `/` e liste cada arquivo auxiliar existente na pasta da feature uma única vez. Use listas vazias quando não houver arquivos externos de cada tipo.
- **Interface Design não aplicável** (`interface_design_not_applicable`) — A feature não afeta interação humana no escopo. Use `completed` com `feature_short_name` e `reason` descrevendo a justificativa factual de `N/A`.
- Use `needs_creator` quando o trabalho depender de insumo, decisão, esclarecimento ou autorização. Informe a etapa e a ação necessária.
- Use `continue` quando uma etapa futura puder avançar sem resposta do criador. Indique o ponto de retomada.
- Use `failed` quando um impedimento inviabilizar a conclusão, quando a validação não puder ser executada ou corrigida no escopo, ou quando a execução depender de uma interação que o ambiente não possa retomar. Informe o impedimento, a etapa alcançada e as gravações já feitas, se houver.
