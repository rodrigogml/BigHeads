# Seleção de arquivos

Use para receber referências locais de arquivos. O botão abre o seletor nativo e a área opcional de soltura aceita arquivos sobre o conteúdo existente. Tanto a seleção nativa quanto a soltura entregam as referências aceitas ao mesmo fluxo do consumidor. Use [upload](file-upload.md) quando houver fila e estados de transferência.

## Entradas, validação e retorno

- Mantenha um botão com nome acessível e foco visível para teclado e toque. `Enter` ou `Espaço` abre o seletor. A zona de soltura recebe nome acessível próprio e conserva a ordem de navegação de seus controles internos. Revele orientação sobreposta ao arrastar arquivos e retire-a ao sair, soltar ou cancelar. Preserve as dimensões do conteúdo e o comportamento de arrastes de texto, links ou itens da interface.
- Configure a mesma cardinalidade nas duas entradas. Na seleção simples, recuse um lote com vários arquivos por inteiro e explique a correção. Recuse pastas identificáveis por metadados da plataforma e oriente a selecionar os arquivos. Em um lote que também viole a quantidade, informe primeiro a pasta detectada. A detecção usa os metadados disponíveis e dispensa percorrer diretórios. Seleção vazia ou cancelada preserva a escolha anterior.
- Entregue as referências em memória na ordem recebida, incluindo arquivos de mesmo nome e uma nova escolha deliberada do mesmo arquivo. O consumidor decide acumular ou substituir e anuncia o resultado na região apropriada, com isolamento de nomes livres. O componente entrega referências, e qualquer leitura ou envio é uma operação posterior.
- Use MIME e extensões como dicas do seletor nativo. Regras da operação e verificações do conteúdo pertencem ao consumidor e ao destino. Use o serviço de validação compartilhado para orientar lotes recusados, preservando seu fluxo de foco e evitando repetir a mesma mensagem enquanto estiver aberta.

## Campo de formulário

Para a variante integrada ao [formulário](form.md), registre referências controladas, rótulo, ajuda, obrigatoriedade, restrições e erros locais, externos e de grupo. Ela usa seleção nativa e participa da validação conforme os [estados dos campos](../fundamental-components.md). Ao revelar e focar por erro, preserve a escolha sem abrir o seletor. Limpar os erros mantém as referências. Em `readonly`, exiba todos os nomes como texto copiável e retire o controle de seleção. `disabled` e `loading` prevalecem.

## Verificação

- Compare seletor e soltura para referência única, lote, pasta detectável e nova seleção do mesmo arquivo. Confira ordem dos resultados, valor preservado no cancelamento e orientação ao recusar o lote inteiro.
- Teste o acionamento por teclado e toque e a devolução de foco. Confirme que arrastes alheios preservam seu comportamento e que a indicação de soltura preserva o layout.
- Registre as variantes de entrada, cardinalidade, mensagens, regras reais aplicadas pelo consumidor e evidência por plataforma. Se houver a variante de formulário, confirme estado somente leitura, validação e preservação das referências ao limpar erros.
