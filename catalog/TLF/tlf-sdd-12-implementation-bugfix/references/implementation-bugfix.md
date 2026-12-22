# Implementation Bugfix

Investigue um comportamento inesperado e siga o dado de ponta a ponta antes de alterar a camada em que o erro apareceu. Aplique mudanças em ordem de dependência e valide o comportamento pelo caminho que revelou o defeito. Use o SDD Implementation Execute Task para uma tarefa comum, o SDD Implementation Analyze para auditoria de artefatos e os especialistas de especificação ou planejamento para mudanças de escopo.

## Entradas e fontes

- `project_root` é a raiz acessível do projeto consumidor. Resolva caminhos relativos a partir do diretório de trabalho. Leia as instruções da raiz e dos módulos afetados, além de README, comandos de validação e documentação pertinente.
- Use `bug_report`, `evidence_paths` ou a tarefa identificada para estabelecer o erro, os passos de reprodução, onde ocorre e o resultado observado. `expected_behavior` informa a expectativa e pode ser o ponto de partida para localizar o fluxo e observar seu comportamento. Consulte a spec, o contrato, a tarefa ou o teste que fornece a expectativa quando o campo estiver ausente. Se a evidência não permitir distinguir o defeito de uma decisão funcional pendente, peça o esclarecimento necessário ao criador.
- `evidence_paths` identifica logs, testes, screenshots, arquivos de entrada ou artefatos de execução para consulta. Resolva caminhos relativos a `project_root`, confira o acesso e use os arquivos como evidência. `environment` identifica, quando conhecido, ambiente, serviço, build ou versão implantada.
- `mode = investigate` limita a execução ao diagnóstico, às sondas que preservam o estado e ao plano em texto. `mode = fix` autoriza aplicar a correção no escopo da chamada e das instruções do projeto. Ao omitir o campo, use `fix` para o trabalho de correção e respeite pedidos expressos de somente investigar. Esclareça instruções explícitas contraditórias.
- `feature_short_name`, `task_id` e `tasks_path` são opcionais. Confira o vínculo conforme a [referência de escopo e retomada](change-scope.md). Nela também estão as regras para `message_to_creator` e `creator_response`.

## 1. Determinar a complexidade

| Complexidade | Sinais e abordagem |
|--------------|--------------------|
| Camada única | Falha isolada em componente, arquivo ou serviço. Rastreie sequencialmente o fluxo relevante. |
| Vários serviços ou camadas | DTOs, enums, eventos ou contratos cruzam fronteiras. Mapeie cada fronteira antes da edição e acompanhe as discrepâncias por camada. |
| Intermitente ou específico do ambiente | A falha depende de cache, build, deploy, configuração ou sequência de uso. Compare o estado implantado com o ambiente em que o defeito foi observado. |

## 2. Entender o defeito

Leia a descrição, o erro, os logs, o teste que falhou e a apresentação visual disponível. Identifique o serviço, a tela, o estado ou o comando que reportou a falha, o resultado esperado e a camada responsável. Em relatos do frontend, examine backend, contrato e payload antes de alterar o componente.

Para uma feature identificada, consulte `docs-tlf/specs/<feature>/spec.md`, o plano em `docs-tlf/planning/<feature>/`, seus contratos e modelo de dados, `docs-tlf/interface-design/<feature>/interface-spec.md`, `docs-tlf/planning/interaction-surfaces.md` e `docs-tlf/checklists/<feature>/` quando pertinentes. Consulte também a constituição em `docs-tlf/constitution/constitution.md`. Relacione `SURF-*` e `INT-*` aplicáveis ao sintoma e preserve os arquivos curados como insumos de leitura.

Quando houver [revisão funcional](../../tlf-sdd-3-specification-specify/references/revision-consumption.md), confronte também o `expected_behavior` informado com a regra exigível na versão investigada. Confira o escopo da entrega e a aplicabilidade dos testes anteriores. Uma tarefa em aberto, isoladamente, não confirma nem descarta um defeito.

Se a investigação demonstrar que o relato pede apenas uma mudança ainda por especificar ou implementar, entregue `bug_investigated` sem aplicar correção. Indique `specification-revise` para mudar a regra, Create Tasks para trabalho complementar ou Execute Task para uma tarefa existente. Se faltar uma decisão indispensável, use `needs_creator`. Prossiga com a investigação dos desvios da regra aplicável, inclusive em pedidos mistos.

## 3. Conferir artefatos obsoletos

Antes de aprofundar o diagnóstico, compare a origem, a revisão e o estado dos artefatos em uso. Quando houver Git, confira o estado do projeto e os commits relevantes, por exemplo com `git status --short` e `git log --oneline -3`. Em defeitos de produção, confronte o commit ou identificador do build implantado com o código investigado, de acordo com a evidência disponível.

Se encontrar build, cache ou deploy obsoleto, informe a descoberta e o efeito antes de prosseguir com mudanças. Em modo de correção, use os comandos do projeto para regenerar artefatos locais autorizados, como `mvn clean compile`, o build do Node, `go build ./...`, a recompilação Rust ou a limpeza de cache e a validação Python aplicáveis. Identifique previamente os diretórios gerados afetados e preserve arquivos de trabalho. Em modo de investigação, descreva a regeneração necessária no plano. Comprove que o defeito persiste ou desaparece com o artefato correto.

## 4. Rastrear o fluxo completo

| Área | Pontos de verificação conforme o fluxo |
|------|----------------------------------------|
| Backend | Rota ou handler, DTO e serialização, serviço ou regra, repositório, bindings, schema, migrations, constraints e enums, eventos, filas e consumidores. |
| Frontend | Cliente API, tipos, schemas, validação, estado, query keys, cache, componentes, binding e estados de carregamento e erro. |
| Interação | `SURF-*`, form factor, método de entrada, `INT-*`, estado esperado, responsividade, acessibilidade, localização e evidência prevista em tarefa ou checklist. Use a especificação textual para definir o comportamento e o wireframe para contextualizar a apresentação. |
| Fronteiras | Clientes inter-service, payloads de evento, tipos e enums compartilhados, gateway, proxy, autenticação, CORS e roteamento quando fizerem parte do fluxo. |

Em cada fronteira, compare o valor observado e o valor esperado. Confirme o comportamento com teste, observação controlada ou código e contrato coerentes com a execução. Cite a origem de cada evidência e separe hipóteses dos fatos verificados.

Para discrepâncias de representação, reconstrua o percurso de um valor que exponha a diferença. Compare as entradas e saídas das transformações até localizar a primeira perda ou interpretação indevida. Considere unidade, escala, arredondamento, localidade e fuso conforme o sintoma. Distinga erro visual de alteração do dado. Se houver registros já afetados, delimite o alcance conhecido e trate a recuperação histórica separadamente, conforme as fontes originais disponíveis e a autorização específica.

Para um erro mal interpretado, localize a primeira divergência entre a condição original, o resultado efetivo, o transporte e a reação do consumidor. Compare as versões e a definição oficial no contrato ou na fonte indicada por `docs-tlf/planning/error-catalog.md`, se adotado. Ao correlacionar registros autorizados, diferencie o código do erro da referência de uma ocorrência. Se a falha atingir o usuário, confira a interação e `docs-tlf/interaction-standards/messages.md`. Em validações tardias, reconstrua a associação entre o envio, o registro e o valor atual.

Quando o defeito envolver um componente compartilhado de GUI, compare o uso que falhou com o exemplo mínimo do [manual de uso](../../tlf-sdd-interaction-standards/references/component-usage.md) em `docs-tlf/interaction-standards/gui.md` ou na ficha vinculada, se houver. Confronte a API pública e o comportamento contratado para distinguir falha do componente, configuração incorreta do consumidor e documentação desatualizada.

## 5. Identificar discrepâncias

Registre a causa raiz quando comprovada e liste cada discrepância relevante antes de editar. Compare nomes de campos como `full_name`, `fullName` e `FullName`, valores de enums, campos ausentes, tipos, nulabilidade, valores omitidos e strings vazias. Confira schema ou namespace da query, ordem das rotas, tags de serialização e conversões ausentes ou duplicadas. Verifique a paridade entre persistência, bindings, models, DTOs, contratos e clientes. Indique a localização, o impacto e quais discrepâncias decorrem da mesma causa.

## 6. Apresentar o plano

Se a correção alcançar o componente compartilhado, inclua a [análise de impacto](../../tlf-sdd-interaction-standards/references/component-impact.md) no plano de correção. Identifique consumidores diretos e indiretos, efeitos de compatibilidade, exemplos afetados e regressões a verificar. Preserve o contrato dos demais usos. Encaminhe mudanças de contrato ou especializações fora do escopo para decisão.

Apresente ao criador, antes de mudanças relevantes, a causa ou hipótese sustentada, os arquivos afetados e o que muda em cada um, a ordem de execução, migrations necessárias e as verificações que provarão o resultado. Para interfaces, indique interações, estados, form factors e evidências a reverificar. Nas mudanças rotineiras autorizadas pela chamada, avance depois de apresentar o plano. Para migrações ou operações destrutivas de banco, aplique a [aprovação específica](change-scope.md) antes de executar. Em modo `investigate`, entregue o plano de correção em texto.

## 7. Implementar

Siga a ordem de dependência. Comece por schema ou migrations autorizadas quando necessárias. Prossiga por domínio, enums, DTOs e contratos, serviços e repositórios, handlers, tipos frontend, cliente ou hooks, componentes e comandos CLI/TUI. Conclua com os testes e evidências de interface. A ordem efetiva segue o fluxo real e as permissões de cada arquivo. Preserve encoding, convenções de teste e alterações existentes.

Faça mudanças localizadas. Se a correção expuser outra discrepância relevante em uma camada diferente, interrompa essa sequência, rastreie novamente, atualize a lista de discrepâncias e apresente o plano revisado antes de alterações relevantes. Encaminhe o trabalho fora do escopo ao responsável quando necessário.

## 8. Verificar

Compare a reprodução com a verificação posterior conforme a [validade das evidências de teste](../../tlf-sdd-10-implementation-execute-task/references/test-evidence.md). Confira se o artefato corrigido foi efetivamente exercitado e se as condições relevantes do defeito foram mantidas ou justificadamente reproduzidas. Em `Verification`, distinga os alvos, as simulações e o efeito observado em cada tentativa. Em investigação, respeite o modo de leitura e registre as sondas separadamente.

Se a correção já foi aplicada e faltar uma prova exigida, use `bugfix_partial` com o `verification_status` correspondente às verificações pós-correção. Uma validação adicional em outro ambiente só condiciona a conclusão quando o critério ou o projeto a exigir.

Use os comandos do projeto para a cadeia aplicável de build, testes e lint ou análise estática. Exemplos incluem `npm run build`, `npx tsc --noEmit`, `go build ./...`, `cargo build`, `python -m compileall .`, `mvn compile`, `dotnet build`, `npm test`, `go test ./...`, `cargo test`, `pytest`, `mvn test`, `dotnet test`, `npm run lint`, `ruff check .`, `go vet ./...` e `cargo clippy -- -D warnings`. Use os que o stack e o módulo realmente sustentam. Registre comando, código de saída e evidência de cada verificação. Justifique o que ficar sem execução e relate as falhas e seus efeitos.

Para um bug sutil ou recorrente, escreva ou use um teste de regressão e confirme a falha antes do fix. Cubra casos extremos relevantes, aplique a correção mínima, repita o teste específico e rode a verificação ampla aplicável. Procure referências residuais com `rg` após renomeações ou refatorações, inclusive em tipos gerados, configs, fixtures, contratos e testes.

Reverifique o `INT-*` afetado nos estados e form factors declarados. Capture screenshot quando a prova for visual. Em CLI/TUI, registre comando real, stdout, stderr e código de saída conforme o contrato. Distinga o que foi observado localmente do que deve ser verificado depois do deploy.

Quando a correção afetar o tratamento de erros, confira a falha original e a recuperação pelo caminho corrigido. Verifique as contingências pertinentes, como código novo para um consumidor anterior ou linha já editada. Se houver resultado incerto, confirme a proteção contra repetição indevida. Respeite o modo e as permissões da chamada.

Após corrigir uma conversão, repita o caso que evidenciou o desvio e confira o resultado no ponto corrigido e no destino final. Inclua um valor próximo do limite quando pertinente. Se a correção afetar apenas a apresentação em um fluxo de edição, confirme a preservação do dado original. Relate separadamente a verificação das novas operações e o estado da recuperação de registros anteriores, quando cabível.

Após uma correção compartilhada, repita o cenário original, confira os exemplos afetados e verifique os demais usos em risco, incluindo variações que devem manter o comportamento anterior. Em `Verification`, identifique a capacidade, os consumidores cobertos, os resultados e as lacunas. Encaminhe divergências da ficha e as evidências ao SDD Interaction Standards, preservando os documentos curados.

### Auditoria de textos alterados

Quando a correção alterar textos apresentados na interface, inclusive por tradução, template ou mensagem de validação, chame `audit-interaction-standards` do especialista `tlf-sdd-interaction-standards` pelo executor BigHeads. Envie `project_root`, `scope`, `channels` com os canais afetados, `require_clarity: true` e `save_report: false`. Inclua `task_id` se houver. Use `request` para identificar as superfícies, os textos e os estados alterados. Envie `source_paths` e `evidence_paths` pertinentes ao contrato funcional e à mensagem exibida. Aplique a [auditoria de clareza](../../tlf-sdd-interaction-standards/references/audit.md#clareza-dos-textos-ao-usuário) também em projetos sem fundação vigente.

Para declarar `bug_fixed`, exija `audit_completed`, `blocking_count = 0` e evidência no relatório de que `messages.clarity` foi verificada como `conforming` no recorte alterado. Registre o resultado e a evidência em `Verification`. Corrija os achados autorizados e repita a auditoria após a alteração. Se a verificação continuar pendente, inclusive por ausência do executor, evidência ou resultado, relate `bugfix_partial` com `verification_status` apropriado. Faça o mesmo se houver bloqueio remanescente e registre a causa.

## 9. Relatar o resultado

Entregue o relatório Markdown na resposta e no campo `bugfix_report` quando o esquema estruturar a saída. Preserve literalmente o título `## Bug Fix Summary` e os títulos das seções do modelo abaixo. Preencha as seções para investigação, correção ou resultado parcial. Quando uma seção não se aplicar, indique o motivo.

```markdown
## Bug Fix Summary

**Bug** — [resultado observado e resultado esperado]
**Causa raiz** — [causa comprovada ou hipótese e seu limite]
**Serviços e camadas afetados** — [fluxo, discrepâncias e evidências]
**Interfaces** — [SURF-*, INT-*, estados e form factors, quando aplicável]

### Plano de correção

[Ordem, mudanças, migrations e prova prevista.]

### Changes

| Arquivo | Mudança |
|---------|---------|
| [caminho] | [alteração confirmada] |

### Verification

- [x] [comando] — [código de saída e evidência]
- [ ] [verificação pendente ou que falhou] — [motivo e efeito]

### Verify After Deploy

- [ ] [ambiente, versão ou fluxo e evidência a conferir, quando pertinente]

### Riscos e encaminhamentos

[Limitações, pendências, referências e responsável pelo próximo trabalho.]
```

Se houver tarefa vinculada, indique a sincronização pelo SDD Implementation Execute Task. Encaminhe lacunas de requisitos ao SDD Specification Clarify, lacunas de interação ao SDD Planning Interface Design e divergências de artefatos ao SDD Implementation Analyze.

### Resultados e estados

- **Bug corrigido** (`bug_fixed`) — Use `completed` quando a correção aplicada, inclusive por regeneração local autorizada quando essa for a causa, resolver o defeito e passar nas verificações necessárias.
- **Bug investigado** (`bug_investigated`) — Use `completed` para o diagnóstico entregue em leitura ou quando a investigação encerrar com justificativa comprovada para não aplicar um patch, como a identificação de um deploy obsoleto que exige atuação em outro ambiente.
- **Correção parcial** (`bugfix_partial`) — Use `completed` quando houver progresso de correção relatável e permanecer alteração ou verificação necessária. Descreva o estado efetivo.
- Use `needs_creator` se faltar insumo, decisão ou aprovação recuperável. Para operação de banco, inclua o plano e o SQL ou comando exato e o alvo em `message_to_creator`. Use `continue` quando uma etapa puder avançar em outra chamada sem resposta do criador. Use `failed` se um impedimento inviabilizar o trabalho sem resultado terminal apresentável. Informe em `summary` a etapa, o efeito de alterações já feitas e o ponto de retomada.

Nos outcomes concluídos, entregue `root_cause`, `affected_layers`, `surface_ids`, `interaction_ids`, `changed_paths`, `task_id`, `backlog_path`, `verification_status` e `bugfix_report`. Use listas sem duplicatas, caminhos relativos a `project_root` com `/` e `null` quando a causa ou o vínculo estiver inconclusivo. `changed_paths` inclui somente arquivos efetivamente criados ou modificados pela execução. Em `verification_status`, use `passed` se os critérios de verificação pós-correção estiverem satisfeitos, `partial` se parte deles ainda estiver pendente, `failed` se algum critério aplicável continuar falhando e `not_run` quando não houver verificação pós-correção executada. Relate as sondas de investigação no Markdown.
