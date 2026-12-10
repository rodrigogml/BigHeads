# Discovery Briefing

## Visão geral

Conduza uma entrevista estruturada de discovery para capturar o contexto essencial do projeto antes de iniciar especificação, planejamento técnico ou decomposição de tarefas.

Produza um briefing objetivo, orientado a decisões, que deve alimentar as próximas etapas do desenvolvimento.

## Quando usar

Use este trabalho quando o usuário quiser iniciar ou revisar o discovery de:

- um projeto novo;
- uma feature grande antes de escrever specs;
- uma iniciativa de produto ou arquitetura;
- um módulo ainda pouco definido;
- um projeto existente que precisa de alinhamento antes de planejamento técnico.

Não use este trabalho para implementar código, revisar PR, corrigir bugs pontuais ou criar tarefas técnicas diretamente. Nesses casos, recomende a etapa apropriada depois de verificar se já existe briefing suficiente.

## Entradas e recursos

- `project_root` é obrigatório e deve apontar para a raiz acessível do projeto consumidor. Resolva um caminho relativo a partir do diretório de trabalho.
- `request` é opcional. Use a descrição do projeto ou o recorte informado para orientar a triagem. Trate um valor em branco como omitido.
- `source_document` é opcional. Use um documento indicado pelo criador como contexto para a entrevista complementar. Resolva um caminho relativo a partir de `project_root`. Se o documento indicado estiver inacessível, peça ao criador o documento ou a confirmação de que pode prosseguir sem ele.
- `message_to_creator` e `creator_response` são campos opcionais de retomada. Omita os dois na chamada inicial. Na mesma sessão, retome com a resposta do criador. Sem a sessão original, reapresente as entradas, forneça a solicitação e a resposta correspondentes e disponibilize o histórico necessário para recuperar as fontes, respostas anteriores, perguntas já feitas e a versão apresentada para aprovação. Se faltar contexto que afete a próxima etapa, peça ao criador somente o que for necessário para retomar. Uma confirmação isolada sem a proposta correspondente não autoriza a gravação.
- A execução exige acesso de leitura às fontes pertinentes e, após a aprovação, capacidade de gravar no diretório curado. Confira as entradas e os recursos antes da etapa que depende deles.

## Contrato de saída

O resultado principal é um briefing datado salvo no projeto consumidor em:

```text
docs-tlf/discovery/YYYYMMDD-briefing.md
```

Se já existir um briefing e o usuário não pedir sobrescrita ou mesclagem, preserve o arquivo atual e crie uma nova versão datada no mesmo diretório.

O briefing deve registrar fatos fornecidos pelo usuário, inferências marcadas como `[inferido]` e pendências na seção `Itens a Definir`. Não transforme o briefing em especificação técnica nem em plano de implementação.

## Fluxo de trabalho

Siga este fluxo:

1. **Contexto**: leia os artefatos existentes para entender o que já se sabe.
2. **Triagem**: determine se a entrevista será completa, focada ou adaptada ao material existente.
3. **Entrevista**: faça perguntas estruturadas, uma por vez, cobrindo somente as lacunas relevantes.
4. **Síntese**: consolide as respostas em um briefing objetivo.
5. **Validação**: apresente um resumo executivo e aguarde confirmação antes de salvar.
6. **Salvamento**: grave o arquivo final e indique a próxima etapa do desenvolvimento.

Depois do briefing, recomende definir a constituição do projeto ou, para features já identificadas, especificá-las.

### Etapa 1 — Contexto

#### 1.1 Detectar o projeto

Leia os seguintes arquivos, se existirem, para entender o que já se sabe:

- `README.md` e `AGENTS.md` do projeto, além das instruções aplicáveis ao diretório curado.
- Briefings anteriores em `docs-tlf/discovery/` com o padrão `YYYYMMDD-briefing.md` ou `YYYYMMDD-briefing-NN.md`. Restrinja a busca a esse diretório e aplique [a referência de curadoria](discovery-curation.md).
- Constituição e specs existentes quando indicadas pelo criador ou identificadas nas convenções declaradas pelo projeto consumidor.
- `pom.xml`, `package.json`, `go.mod`, `pyproject.toml` e `Cargo.toml` para contexto da stack técnica.

Registre as fontes usadas para fundamentar o briefing. Um documento fornecido como contexto não amplia a busca por briefings anteriores.

#### 1.2 Analisar os briefings existentes

Se encontrar um briefing pertinente:

- Carregue o conteúdo atual.
- Identifique seções incompletas ou marcadas com TODO.
- Pergunte ao usuário: “Encontrei um briefing existente. Deseja **atualizar** ou **criar um novo**?”
- Quando houver mais de um candidato pertinente e for preciso selecionar um para atualizar, confirme o arquivo pelo caminho antes de propor a edição.

Se não encontrar um briefing, siga para a triagem. Use a entrevista completa quando ainda for preciso cobrir todas as dimensões.

### Etapa 2 — Triagem

#### 2.1 Analisar as entradas

Analise o pedido do usuário e o contexto coletado.

| Cenário | Ação |
|---------|------|
| Argumento vazio, projeto vazio | Entrevista COMPLETA (todas as dimensões) |
| Argumento vazio, projeto existente | Entrevista FOCADA (apenas gaps detectados) |
| Argumento com descrição do projeto | Entrevista ADAPTADA (preencher o que falta da descrição) |
| Argumento com caminho para documento | Extrair contexto do documento + entrevista complementar |

#### 2.2 Preencher o que já se sabe

Para cada dimensão da entrevista, verificar se a informação já existe no contexto:

- Se inferível de arquivos do projeto: preencher e marcar como `[inferido]`
- Se explícita no argumento: preencher e marcar como `[fornecido]`
- Se desconhecida: incluir na fila de perguntas

#### 2.3 Calcular a fila de perguntas

- **Entrevista completa**: até 10 perguntas (todas as dimensões)
- **Entrevista focada/adaptada**: apenas gaps, máx. 7 perguntas
- Nunca exceder 10 perguntas no total

### Etapa 3 — Entrevista

#### 3.1 Dimensões de discovery

A entrevista cobre 8 dimensões, com 1-2 perguntas cada. O roteiro completo com perguntas, exemplos, formatos e regras está no [guia de discovery](discovery-guide.md). Consulte sob demanda.

1. **Visão e Propósito** — elevator pitch
2. **Usuários e Stakeholders** — atores e quem decide
3. **Interfaces e Canais** — superfícies humanas, dispositivos, cobertura e paridade
4. **Escopo e Prioridades** — MVP vs pós-MVP, trade-offs
5. **Restrições** — prazo, equipe, budget, tech
6. **Contexto Técnico** — stack existente, infra, integrações e restrições obrigatórias
7. **Qualidade e Padrões** — testes, segurança, observabilidade, compliance
8. **Visão de Futuro** — evolução em 6-12 meses

**Perguntas são feitas UMA POR VEZ**, aguardando resposta antes de avançar.

#### 3.2 Regras da entrevista

Siga as [regras da entrevista](discovery-guide.md#regras-da-entrevista). Adapte as perguntas ao contexto, confirme inferências e registre as respostas sem julgá-las. Encaminhe cada pergunta em `message_to_creator` com o estado `needs_creator`. Na retomada, mantenha a contagem das perguntas já feitas.

#### 3.3 Transição entre perguntas

Após cada resposta:

- Agradecer brevemente (1 linha máx., sem ser efusivo)
- Se a resposta levantar aspecto não coberto: adicionar pergunta de follow-up (dentro do limite)
- Apresentar próxima pergunta

### Etapa 4 — Síntese

#### 4.1 Template do briefing

Após encerrar a entrevista, consolide as respostas usando o [template de briefing](briefing-template.md).

1. Visão e Propósito
2. Usuários e Stakeholders
3. Interfaces e Canais
4. Escopo (MVP / Pós-MVP / Fora de Escopo)
5. Prioridades e Trade-offs
6. Restrições (prazo, equipe, budget, técnica)
7. Stack Técnica
8. Qualidade e Padrões
9. Visão de Futuro

Inclua `Itens a Definir` para as pendências.

#### 4.2 Regras de síntese

- **Usar as palavras do usuário** — não reescrever em jargão técnico
- **Marcar inferências** — se algo foi inferido (não dito explicitamente), indicar com `[inferido]`
- **Marcar pendências** — itens sem resposta vão para "Itens a Definir"
- **Remover seções vazias** — se dimensão inteira não se aplica, remover (não deixar "N/A")
- **Não inventar** — se o usuário não mencionou, não adicionar

### Etapa 5 — Validação

#### 5.1 Apresentar o resumo

Antes de salvar, apresente este resumo em `message_to_creator` e use `needs_creator`.

```markdown
## Resumo do Briefing

**Projeto**: [Nome]
**Resumo**: [1-2 frases]
**Atores**: [N] identificados
**Features MVP**: [N] features
**Stack**: [resumo da stack]
**Restrições críticas**: [lista curta]
**Itens a definir**: [N] pendências

Deseja que eu salve este briefing? Ou há algo a corrigir/complementar?
```

Na mesma proposta, identifique o destino e a operação (criar nova versão, sobrescrever ou mesclar). Para uma edição, indique o arquivo e os efeitos sobre seu conteúdo. Se for preciso criar o `AGENTS.md`, inclua o caminho, o texto e o alcance da regra conforme [a referência de curadoria](discovery-curation.md).

#### 5.2 Iterar se necessário

- Se o usuário pedir correções, aplique-as e reapresente o resumo.
- Se o usuário pedir mais perguntas, retome a entrevista respeitando os limites da triagem.
- Se o usuário aprovar, prossiga para salvamento somente das ações aprovadas.

### Etapa 6 — Salvamento

#### 6.1 Conferir diretório e curadoria

Verifique novamente o papel ativo, a curadoria, os destinos e o conteúdo lido conforme [a referência de curadoria](discovery-curation.md). Se mudar materialmente a operação, o caminho aprovado ou o arquivo a sobrescrever ou mesclar, apresente a proposta atualizada e aguarde confirmação. Crie o diretório e, se aprovada, a curadoria ausente antes de escrever o briefing.

#### 6.2 Salvar e verificar o briefing

Para um novo briefing, use a data do salvamento e o nome `YYYYMMDD-briefing.md`. Se o caminho estiver ocupado, use o primeiro sufixo livre a partir de `-02`, como `YYYYMMDD-briefing-02.md`. Ao gravar uma nova versão, use uma operação que não sobrescreva um arquivo criado nesse intervalo. Se o nome aprovado for ocupado, reapresente o novo destino na proposta.

Sobrescreva ou mescle apenas o arquivo identificado e aprovado para a operação. Na mesclagem, preserve o conteúdo e as alterações fora do recorte. Preserve o encoding de arquivos editados e use UTF-8 sem BOM nos novos. Ao concluir, releia o arquivo gravado, verifique o caminho e confira os critérios de aceite. Corrija o que estiver dentro do escopo aprovado e repita as verificações afetadas.

#### 6.3 Reportar

```markdown
## Briefing Salvo

**Arquivo**: [caminho efetivamente gravado]
**Dimensões cobertas**: [N]/8
**Itens a definir**: [N]
**Arquivo de curadoria criado nesta execução**: [sim/não]

### Próximos passos (fluxo SDD recomendado)

1. Definir os princípios de governança do projeto com base no briefing.
2. Especificar as features do MVP identificadas.
3. Resolver ambiguidades nas especificações geradas.
4. Gerar planos técnicos de implementação.
5. Detalhar as interfaces humanas das features aplicáveis.
```

## Critérios de aceite e estados

O Markdown no destino aprovado segue o template, cobre as dimensões sustentadas pelas fontes e pela entrevista, distingue informações fornecidas e inferidas e registra as pendências. A versão ou edição aplicada corresponde à aprovação e a gravação respeita a curadoria.

- **Briefing salvo** (`briefing_saved`) — Retorne `completed` somente depois de gravar e conferir o briefing. Em `outputs`, devolva `briefing_path` relativo à raiz do projeto consumidor com separadores `/`, `dimensions_covered` de 0 a 8, `open_item_count` com o número de pendências registradas e `curation_file_created` indicando se a curadoria foi criada durante o trabalho. Conte Escopo e Prioridades como uma dimensão, mesmo que ocupem duas seções. Registre em `summary` as fontes pertinentes, a síntese da entrega e o próximo passo recomendado.
- Use `needs_creator` para cada pergunta da entrevista, aprovação e decisão necessária. Se a interação não puder ser retomada, use `failed` e informe o impedimento.
- Use `continue` quando o trabalho puder prosseguir em outra chamada sem resposta do criador. Registre em `summary` o que já foi feito e o ponto de retomada.
- Use `failed` quando um impedimento inviabilizar a entrega ou o criador encerrar o trabalho sem autorizar a gravação. Informe a razão e a etapa alcançada.
