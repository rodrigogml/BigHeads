# Composição de ações

Use os comandos, os estados e a hierarquia de [botões](../buttons.md). A tela fornece os controles, a ordem e o contexto de execução. Cada comando preserva seu nome, permissões, validação e efeito. A composição define como os controles ocupam a superfície e como são alcançados.

## Barra de ações

- Use para agrupar comandos relacionados, com nome acessível e zonas lógicas de início, centro e fim. Cada zona preserva a ordem recebida e associa somente os próprios comandos. Mantenha a zona central e os extremos alinhados mesmo quando seus conteúdos têm larguras diferentes.
- Ocupe a largura disponível e ajuste a altura aos controles. A superfície hospedeira define margens e recuos. Quando houver uma única zona, ela dispõe de toda a largura. Quando faltar espaço, deixe a barra inteira rolar horizontalmente e preserve zonas, alvos e foco.
- Preserve rótulos visíveis por padrão. Quando uma ação admitir versão compacta, mantenha o nome acessível e use a mesma identidade, ordem e consequência em todos os tamanhos. Registre a política de compactação por contexto e o atendimento a LTR e RTL.

## Associações

- Agrupe botões, campos, seletores ou controles compostos que precisem formar uma faixa única. Use nome acessível para o grupo, mantendo os nomes de cada membro. O contorno externo, a altura e os cantos encostados são comuns. A divisória é retirada entre dois botões adjacentes e permanece quando um dos vizinhos for campo, seletor ou outro controle.
- Preserve o fundo e a variante de cada membro, inclusive primário, perigo, padrão e pressionado. Botões conservam seus alvos e campos ocupam o espaço flexível. Rótulo, ajuda e validação ficam fora da faixa, associados ao campo e sem alterar a altura dos botões.
- Estados de foco, disponibilidade, processamento e pressão pertencem aos membros. A associação visual permite que alternadores independentes permaneçam ligados simultaneamente. Para exclusividade, declare explicitamente a regra do grupo de seleção.
- Tab segue a ordem dos membros. Em espaço reduzido, mantenha uma única linha com rolagem, alvos preservados e revelação do membro focado. Use início e fim lógicos para aplicar o mesmo contrato em RTL.
- Se uma superfície recolher uma associação para um painel, mantenha o conjunto completo, o estado dos membros e o vínculo com o acionador. Feche o painel ao rolar a página ou um ancestral do gatilho. A rolagem dos próprios controles e do painel preserva a abertura.

## Split Button

- Use para oferecer uma ação imediata e alternativas diretamente relacionadas. A entrada contém exatamente uma ação principal e um conjunto de alternativas, ou um modelo central com essa mesma estrutura. O botão principal executa sua ação. Um acionador separado abre o [menu contextual](context-menu.md) de alternativas.
- Nomeie o acionador e exponha seu estado aberto ou fechado. Ao abrir, dê foco à primeira alternativa disponível. Setas e Home/End navegam. Escape devolve o foco ao acionador. Clique fora preserva o destino normal do foco.
- A ação escolhida produz a intenção de comando para o consumidor. Por exemplo, o modelo de alternância do Rinos One oferece alternar como ação imediata, Ativar como alternativa primária e Inativar como alternativa de perigo. Registre o efeito e a variante semântica de cada opção quando adotar um modelo semelhante.

## Critérios de aceitação

- Compare zonas, rótulos, ordem e foco em largura confortável e restrita, nas direções de escrita adotadas.
- Verifique uma associação de botões e outra com campo. Confira divisórias, alinhamento, erro ligado ao campo, foco durante rolagem e indisponibilidade limitada ao membro afetado.
- Acione a ação imediata e abra as alternativas. Confira efeitos distintos, estado do acionador, fechamento e foco por teclado, ponteiro e toque quando aplicável.
