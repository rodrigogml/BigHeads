# Diretrizes de tipografia e atalhos

Use as decisões de `gui.md` a partir do catálogo v4. Confirme as escolhas com o criador ou com as fontes aprovadas do projeto. Fundações monolíngues e com fontes, escalas ou comportamentos de teclado fixos também registram suas escolhas.

## Tipografia

Declare os papéis usados na interface, como texto corrente, títulos, rótulos, tabelas, mensagens e código. Para cada papel, registre fonte e alternativas, tamanho, peso, entrelinha, escala, quebra de linha e truncamento. Vincule os papéis aos tokens e à escala aprovados em Temas, tokens e escalas. As telas e os componentes consomem o papel compartilhado. Para fontes distribuídas pelo projeto, registre sua origem e licença.

Defina quais escritas cada família cobre. Para mais de uma escrita, informe o fallback e o comportamento de carregamento até a fonte alvo estar disponível. Preserve grafemas, ligaduras e quebras próprias das escritas suportadas. Permita que rótulos longos ou ampliados cresçam ou usem a rolagem prevista, mantendo o comando legível, alcançável e identificável. Documente como a pessoa lê o conteúdo completo quando houver truncamento.

Para `gui.typography`, confira a fonte aplicada e o fallback quando pertinente. Use texto real nas escritas adotadas, um título ou rótulo longo e a maior escala prevista em uma superfície estreita. Verifique leitura, quebra, sobreposição, visibilidade do foco e alcance dos comandos. Se a mudança afetar carregamento de fontes, confira o comportamento observado antes e depois de a fonte ficar disponível.

## Atalhos de teclado

Declare o comportamento de teclado do projeto em `gui.md`, inclusive quando ele usar somente os comandos nativos da plataforma. Para atalhos próprios, registre a intenção semântica, a combinação ou sequência por plataforma, o escopo, a elegibilidade durante edição e a forma de descoberta. Publique a referência de atalhos junto da fonte usada na execução. A ação também deve estar acessível pelo fluxo visível da interface.

Use como prioridade inicial a modal superior, a superfície ativa e os comandos globais. A modal protege as superfícies de fundo. Se houver dois destinos com prioridade igual, suspenda a ação até haver um alvo inequívoco. A disponibilidade segue o estado da interface, permissões e processamento. Acione o mesmo fluxo de validação e confirmação do comando visível. Defina a política de interceptação em campos editáveis, preservando digitação, seleção, composição por método de entrada e comandos nativos.

Para sequências, indique quando o prefixo é reconhecido, quais destinos podem receber a etapa seguinte e como encerrar a sequência. Preveja `Escape`, perda de foco, troca de contexto e tempo limite. Identifique as teclas de forma compreensível para a plataforma e mantenha um meio acessível de descoberta e acionamento.

A partir da v6, use `Ctrl+Enter` como atalho padrão para o botão primário elegível do contexto ativo. Registre o vínculo com a [política de tipos de botão](buttons.md).

Para `gui.shortcuts`, exercite dois formulários com ação equivalente e uma modal aberta, quando esse cenário for suportado. Confira o destino elegível, a proteção do fundo e a retomada do contexto após fechar a modal. Inclua um campo em edição, digitação ou seleção, comandos nativos e cancelamento de sequência. Compare os efeitos, o estado e as permissões com a ação acionada pela interface.
