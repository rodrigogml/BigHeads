# Specification Clarify

Identifique e resolva ambiguidades de uma spec existente com perguntas estruturadas. Aplique cada decisão aceita no próprio documento. Use este trabalho para lacunas de escopo, requisitos pouco testáveis, marcadores `[NEEDS CLARIFICATION]` ou decisões em aberto que afetem comportamento, dados, interfaces, qualidade, operação ou planejamento.

## Entradas e recursos

- `project_root` é obrigatório e deve apontar para a raiz acessível do projeto consumidor. Resolva um caminho relativo a partir do diretório de trabalho.
- `spec_path` e `feature_short_name` são opcionais. O caminho pode ser absoluto ou relativo a `project_root`. O identificador tem duas a quatro palavras em kebab-case ASCII com letras minúsculas e dígitos. Se ambos forem fornecidos, devem identificar a mesma spec. Se houver divergência, solicite a escolha ao criador.
- `briefing_path` e `constitution_path` são opcionais. Resolva caminhos relativos a partir de `project_root`. Use os arquivos fornecidos como contexto. Se um caminho explícito estiver indisponível e a fonte necessária, peça ao criador o documento ou a confirmação de que pode prosseguir sem ele.
- `message_to_creator` e `creator_response` são campos opcionais de retomada. Omita ambos na chamada inicial. Na mesma sessão, retome com a resposta. Sem a sessão original, o chamador deve fornecer as entradas, a solicitação e a resposta correspondentes, além do histórico indispensável para recuperar a spec escolhida, a data da sessão, as perguntas feitas, as decisões já aplicadas e eventuais autorizações pendentes.
- A execução exige acesso às instruções do projeto e leitura de um `spec.md` existente. A integração exige autorização da [curadoria de specs](specs-curation.md) e capacidade de escrever na spec selecionada. Confira cada recurso antes da etapa que depende dele.

## Etapa 1 — Localizar a spec

1. Localize o caminho direto em `docs-tlf/specs/<feature-short-name>/spec.md` ou forme esse caminho a partir do identificador da feature. Na ausência de ambos, liste as specs existentes nesse diretório e peça ao criador para escolher uma usando `needs_creator`.
2. Se a spec solicitada estiver ausente ou a busca não encontrar nenhuma, retorne `failed` e oriente o criador a usar o SDD Specification Specify para criar a spec. Confira os caminhos resolvidos e a curadoria antes de ler ou gravar.
3. Leia o `spec.md` selecionado e as instruções aplicáveis. Se não houver constituição indicada, consulte `docs-tlf/constitution/constitution.md` quando existir. Quando precisar de contexto de produto e não houver briefing indicado, use o briefing pertinente em `docs-tlf/discovery/`. Se houver candidatos plausíveis e a escolha afetar a decisão, consulte o criador.

Na abertura da sessão, consulte uma fonte de tempo do ambiente para obter a data no fuso informado pelo criador ou, na ausência dele, no fuso local do ambiente. Registre a data da sessão no formato `YYYY-MM-DD` e mantenha-a nas retomadas, inclusive se o dia mudar. Recupere do histórico a quantidade de perguntas novas já feitas, a última pergunta e a situação das respostas. A spec persistida confirma quais respostas já foram integradas. Em nova sessão no mesmo dia, reutilize o cabeçalho da data e conte apenas as perguntas da sessão atual. Se faltar contexto que impeça identificar a spec, a data da sessão, a pergunta, a resposta ou a cota restante, solicite o necessário antes de aplicar uma resposta ou avançar na fila.

## Etapa 2 — Escanear ambiguidades

Marque cada categoria como `Clear`, `Partial` ou `Missing`. Avalie os itens que se aplicam à feature.

| Categoria | Pontos a verificar |
|-----------|------------------|
| Escopo funcional e comportamento | Objetivos, critérios de sucesso, exclusões explícitas e diferenças entre papéis. |
| Domínio e modelo de dados | Entidades, atributos, relacionamentos, identidade, unicidade, estados, premissas de escala, precisão e representação dos valores. |
| Interação e fluxo UX | Interfaces, cobertura `FULL`/`PARTIAL`/`DEFERRED`/`N/A`, diferenças de capacidade, telas ou comandos, jornadas, estados de interação, permissões, ações destrutivas, responsividade, acessibilidade e localização. |
| Qualidade não funcional | Desempenho, escalabilidade, disponibilidade, recuperação, observabilidade, segurança, privacidade e compliance. |
| Integrações e dependências externas | Serviços e seus modos de falha, formatos de importação e exportação, protocolos e premissas de versionamento. |
| Casos extremos e tratamento de falhas | Cenários negativos, limites de frequência e conflitos como edições concorrentes. |
| Restrições e trade-offs | Restrições de tecnologia e hospedagem, escolhas explícitas e alternativas rejeitadas. |
| Políticas operacionais auditáveis | Agendamento e modos suportados, versionamento e rotação de chaves, renovação de tokens externos e tolerância a indisponibilidade, exclusão mútua entre réplicas, idempotência e backup/restauração com intervalos, retenção e teste de recuperação. |
| Terminologia e consistência | Glossário, termos canônicos, sinônimos e termos descontinuados. |
| Completude | Testabilidade dos cenários de aceite e indicadores mensuráveis de conclusão. |
| Placeholders e pendências | Marcadores `[NEEDS CLARIFICATION]`, TODO, `???`, placeholders e adjetivos vagos sem medida. |

Nas categorias `Partial` e `Missing`, separe as questões cuja resposta pode mudar materialmente a implementação ou a estratégia de validação. Classifique como `Deferred` o que pertence ao planejamento. Desconsidere dúvidas já respondidas, preferências estilísticas e escolhas técnicas que não bloqueiem a correção ou a clareza funcional.

Em uma [spec revisada](../../tlf-sdd-3-specification-specify/references/revision-consumption.md), considere respondida uma questão somente se a decisão ainda valer para o requisito e seus aceites. Uma resposta explicitamente superada não gera ambiguidade. Se a intenção for mudar uma regra já definida, preserve a regra e indique `specification-revise` do SDD Specification Specify. Reserve as perguntas para dúvidas sobre o comportamento vigente.

Quando a repetição de nomes afetar a feature, confronte a spec com a política aprovada do projeto. Use a [referência de unicidade de nomes](../../tlf-sdd-5-planning-plan/references/name-uniqueness.md) para formular opções funcionais, sem presumir que o nome deva ser único. Verifique se o escopo, a grafia exibida, as equivalências e a reutilização após inativação ou exclusão estão claros. Considere as consequências de uma reativação, transferência ou mudança de regra sobre nomes já cadastrados.

Para uma lacuna relevante, escolha uma pergunta concreta por decisão, dentro da fila e da cota da sessão. Por exemplo, “O mesmo nome pode ser usado em dois catálogos da mesma empresa?”, “No mesmo catálogo, `Café` e `Cafe` podem coexistir?” ou “Um nome continua reservado enquanto o registro estiver inativo?”. Mantenha os detalhes da chave de comparação e da persistência no planejamento.

Verifique se a interpretação de um dado pode mudar o aceite. Nesse caso, recupere as decisões aprovadas do projeto e use as [orientações de precisão e representação](../../tlf-sdd-5-planning-plan/references/data-representation.md) para identificar lacunas. Considere, conforme a jornada, o que se preserva ao converter uma medida, editar um valor exibido com menos casas ou receber um campo vazio. Reserve para o planejamento as escolhas técnicas que preservam o mesmo comportamento.

Pergunte apenas sobre a decisão funcional que continuar indefinida ou contraditória. Use a mesma entrada para demonstrar o efeito de cada opção. Por exemplo, ao dividir `10,00` em três parcelas tão iguais quanto possível, a primeira ou a última pode receber o centavo restante. Se o destino do resíduo estiver em aberto, pergunte qual parcela ficará com `3,34` enquanto as demais ficam com `3,33`. Respeite a fila e a cota da sessão.

## Etapa 3 — Priorizar perguntas

Monte uma fila com no máximo cinco perguntas novas na sessão, incluindo as já feitas. Se houver mais candidatas, compare impacto e incerteza e balanceie a cobertura. Priorize nesta ordem:

1. Políticas operacionais auditáveis relevantes e ainda indefinidas.
2. Escopo funcional e cobertura de interfaces.
3. Domínio e modelo de dados.
4. Qualidade não funcional.
5. UX, interação e casos extremos.
6. Restrições técnicas que afetem a correção.

Associe dúvidas de outras categorias à decisão que será afetada. Cada pergunta deve admitir entre duas e cinco opções mutuamente exclusivas ou uma resposta de até cinco palavras. Se a análise inicial não encontrar ambiguidade significativa, conclua com `no_significant_ambiguities`.

## Etapa 4 — Perguntar e aceitar respostas

Faça uma pergunta de clarificação por vez em `message_to_creator` com `needs_creator`. Contextualize a pergunta na seção relevante e indique o número da pergunta dentro da sessão. Para múltipla escolha, avalie as opções segundo as práticas do projeto, os efeitos da decisão, os riscos e a constituição. Faça uma recomendação com justificativa breve.

```markdown
## Pergunta [N]: [Tópico]

**Contexto**: [Citar seção relevante da spec]

**O que precisamos saber**: [Pergunta específica]

**Recomendado:** Opção [X] - [raciocínio em 1-2 frases]

| Opção | Descrição |
|-------|-----------|
| A     | [Descrição opção A] |
| B     | [Descrição opção B] |
| C     | [Descrição opção C] |

Responda com a letra da opção (ex: "A"), aceite a recomendação com "sim", ou forneça sua própria resposta curta.
```

Para uma resposta curta, use:

```markdown
## Pergunta [N]: [Tópico]

**Contexto**: [Citar seção relevante da spec]

**O que precisamos saber**: [Pergunta específica]

**Sugestão:** [resposta sugerida] - [raciocínio breve]

Formato: resposta curta (máx. 5 palavras). Aceite a sugestão com "sim" ou forneça a sua própria resposta.
```

Interprete `sim`, `recomendado` ou `sugestão` como aceite da recomendação ou sugestão da pergunta em aberto. Valide que a resposta identifica uma opção ou corresponde a uma decisão clara em até cinco palavras. Se a resposta for longa, proponha uma síntese curta e peça confirmação. Se for ambígua, peça desambiguação da mesma pergunta. Essa confirmação ou desambiguação não conta como pergunta nova. Aplique a resposta somente após o aceite. Pedidos para selecionar a spec, recuperar contexto ou resolver uma autorização ficam fora da cota de clarificação.

Pare quando as ambiguidades críticas tiverem sido resolvidas, o criador sinalizar encerramento ou as cinco perguntas tiverem sido feitas e a última resposta tiver sido tratada. Preserve as integrações verificadas e marque as questões de alto impacto que restaram por limite da sessão como `Deferred`, com justificativa. Registre as demais questões pendentes na cobertura conforme o impacto.

## Etapa 5 — Integrar cada resposta aceita

Antes de integrar, inclusive na retomada, confira se a pergunta ainda se aplica aos trechos atuais. Se uma revisão a tiver resolvido, preserve a decisão vigente. Se tiver mudado as alternativas, esclareça a decisão ainda necessária antes de gravar. Preserve o histórico e as perguntas e respostas anteriores também ao normalizar a terminologia.

1. Confira a [curadoria da spec](specs-curation.md), o conteúdo atual e a correspondência entre a resposta e a pergunta. Uma resposta aceita no escopo da chamada autoriza sua integração, observadas as aprovações previstas pelo criador e pelas instruções aplicáveis. Se for exigida aprovação adicional para a gravação, apresente a alteração proposta e aguarde pelo estado `needs_creator`.
2. Garanta que exista `## Clarifications` logo após a seção de contexto ou visão geral. Se ela não existir e a spec não tiver essa seção de contexto, insira `## Clarifications` após os metadados iniciais. Preserve a posição de `## Clarifications` quando já existir. Sob `### Session YYYY-MM-DD`, acrescente uma linha `- Q: [pergunta] -> A: [resposta final]` para a resposta aceita. Use o cabeçalho da data que já existir, se houver.
3. Aplique o conteúdo da decisão na seção pertinente. Substitua afirmações invalidadas pela resposta, retire os marcadores resolvidos e normalize o termo canônico quando a decisão for terminológica. Preserve a ordem e a hierarquia das seções existentes.

| Tipo de clarificação | Onde integrar |
|----------------------|---------------|
| Comportamento ou regra funcional | Functional Requirements. |
| Ator ou interação | User Stories ou Actors. |
| Cobertura de interface | Interface Coverage. |
| Dados e entidades | Key Entities, quando existente, ou nos requisitos pertinentes. |
| Precisão e representação | Integre a regra ao requisito e confira o resultado do exemplo aceito nos cenários ou casos extremos afetados. Preserve as unidades e os valores significativos, sem incluir o link interno na spec. |
| Unicidade de nomes | Aplique a decisão aceita ao requisito e alinhe os cenários de aceite ou casos extremos afetados. Preserve a grafia de cada exemplo ao registrar quais nomes são equivalentes. Mantenha o link interno fora da spec. |
| Qualidade não funcional | Success Criteria ou uma seção NFR existente, conforme o tipo de decisão. |
| Caso extremo ou falha | Edge Cases ou o cenário de aceite pertinente. |
| Terminologia | Trechos afetados em toda a spec. |

As adições de cabeçalho permitidas são `## Clarifications`, `### Session YYYY-MM-DD` e `## Interface Coverage` quando a spec ainda não tiver a seção e a resposta exigir cobertura de superfícies. Integre as demais decisões dentro das seções existentes.

4. Grave o registro e a integração como uma alteração do `spec.md` existente. Preserve encoding, quebras de linha e alterações fora do escopo. Se a mesma pergunta e resposta já estiverem registradas para a sessão e integradas corretamente, trate como retomada e preserve o único registro. Se somente parte da integração estiver presente, confira os trechos afetados e complete o que estiver autorizado, sem duplicar o registro existente.
5. Releia o arquivo gravado e confira que existe exatamente um registro para a resposta, que os trechos afetados não têm placeholders resolvidos ou afirmações contraditórias, que a terminologia e o Markdown são consistentes e que a cota de perguntas foi respeitada. Corrija eventuais problemas dentro do escopo da decisão e repita as verificações afetadas. Só depois reavalie as questões restantes e faça a próxima pergunta ou conclua.

## Etapa 6 — Relatar o resultado

Entregue o relatório de cobertura na resposta final. Indique os títulos atualizados sem duplicatas. Use `Clear` para o que já era suficiente, `Resolved` para o que foi resolvido, `Deferred` para questões adiadas pelo limite ou pela etapa apropriada e `Outstanding` para questões remanescentes. Registre os motivos das pendências e identifique as fontes relevantes consultadas. Inclua o próximo passo indicado pela cobertura, também quando o criador optar por encerrar a sessão.

```markdown
## Clarificação Concluída

**Spec**: [caminho]
**Perguntas feitas**: [N]
**Seções atualizadas**: [lista]

### Cobertura

| Categoria | Status | Decisão ou pendência |
|-----------|--------|----------------------|
| [Categoria analisada] | [Clear / Resolved / Deferred / Outstanding] | [Resultado ou justificativa] |

### Próximo Passo

[Planejar a implementação, detalhar interfaces e validar requisitos no momento apropriado, ou retomar a clarificação se persistir uma questão de alto impacto.]
```

## Resultados e estados

- **Spec clarificada** (`spec_clarified`) — Uma ou mais respostas foram aplicadas e conferidas. Use também quando o criador encerrar a sessão depois de integrações verificadas, informando o que restou em aberto.
- **Sem ambiguidades significativas** (`no_significant_ambiguities`) — A análise inicial encontrou cobertura suficiente e nenhuma pergunta de clarificação foi feita. Use `questions_asked` igual a zero e `updated_sections` vazio.
- **Sessão encerrada sem alterações** (`clarification_stopped`) — O criador encerrou após a seleção da spec e antes de qualquer integração, ou uma revisão resolveu as perguntas já feitas sem restar questão relevante nem resposta a integrar. Informe o motivo, preserve a contagem das perguntas feitas e use `updated_sections` vazio.

Para os três resultados, use `completed` com `spec_path` relativo à raiz e separadores `/`, `questions_asked`, `updated_sections` e `coverage_report` com o relatório em Markdown. Em `summary`, informe a síntese do resultado.

Use `needs_creator` quando houver pergunta, escolha, contexto ou autorização a obter. Informe o que está pendente e, no resumo, registre o caminho selecionado, a data da sessão, a contagem de perguntas novas e as decisões já persistidas, quando disponíveis. Use `continue` para etapas que possam avançar em outra chamada sem resposta do criador. Use `failed` quando um impedimento inviabilizar o trabalho ou ele depender de uma interação que o ambiente não possa retomar. Informe a etapa alcançada e as alterações já verificadas, quando houver.
