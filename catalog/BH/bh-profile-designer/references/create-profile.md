# Criar imagem de perfil

## Entradas e recursos

- `destination_directory` é obrigatório e deve apontar para uma pasta existente. Resolva caminhos relativos a partir do diretório de trabalho da execução e use o caminho absoluto resolvido para instalar e informar o resultado.
- `overwrite` é um booleano opcional. Na leitura da entrada, adote `false` se o campo estiver ausente. O `NULL` interpolado no prompt padrão também representa omissão. No JSON, use somente valores booleanos para o campo quando presente. A autorização depende de `true` na chamada inicial.
- `theme` é um texto opcional que indica um tema, uma especialidade ou um tipo de especialista a representar. Quando for omitido na entrada ou aparecer como `NULL` no prompt padrão, crie um personagem neutro, sem tema.
- Use a prancha de identidade visual e as doze amostras listadas em [references/visual-style.md](visual-style.md) como referências visuais. Os caminhos exibidos no guia partem da raiz do especialista.
- Confirme acesso a uma ferramenta que exiba as imagens para inspeção e a um gerador que aceite imagens de referência. Confirme também que o ambiente permite decodificar, redimensionar, codificar e instalar o PNG.

## Geração e verificação

1. Antes de gerar qualquer imagem, valide as entradas e confira se `destination_directory` resolve para uma pasta existente e acessível. Se o caminho não existir, trate a entrada como incorreta e retorne `failed` com a razão `A pasta de destino não existe`. Encerre sem criar a pasta ou gravar arquivos. Para um caminho que não seja uma pasta ou esteja inacessível, retorne `failed` com o impedimento identificado. Forme o caminho de saída acrescentando `profile.png`. Se já houver uma entrada com esse nome e `overwrite` não for `true`, encerre com `failed` e a razão exata `O arquivo de saída já existe`. Com `overwrite: true`, a substituição só se aplica a um arquivo regular. Para outro tipo de entrada, como diretório ou link simbólico, informe o impedimento. Verifique os recursos obrigatórios antes de gerar.
2. Resolva os caminhos da prancha oficial e das doze amostras a partir da raiz do especialista. Abra todas as imagens com uma ferramenta de visualização e inspecione o conteúdo exibido. Se qualquer uma estiver ausente, ilegível ou indisponível para inspeção visual, retorne `failed` com o caminho e o motivo. Inicie a geração somente depois de inspecionar as 13 imagens.
3. Envie ao gerador a prancha e todas as amostras como insumos visuais. Se necessário, agrupe as amostras em uma prancha auxiliar que mantenha cada imagem legível. Peça um avatar original que siga o padrão observado nessas referências. Se `theme` for informado, incorpore o tema na medida em que seja compatível com esse padrão e com a originalidade da imagem. Se a tematização comprometer esses requisitos, gere um avatar neutro. Se o gerador não puder receber as imagens, retorne `failed` e informe a limitação.
4. Compare visualmente a imagem gerada com a prancha e as amostras. Aceite uma imagem original que siga o padrão observado e preserve a identidade dos avatares já em uso. Se a candidata divergir do padrão ou reproduzir um avatar existente, gere outra com as mesmas referências. Se a verificação visual não puder ser concluída, retorne `failed` e informe o motivo.
5. Prepare o arquivo como PNG quadrado de 300 × 300 pixels e confirme o formato e as dimensões com um decodificador antes de instalar.

## Instalação

1. Prepare o PNG aprovado nas verificações em um arquivo temporário exclusivo na própria pasta de destino. Valide os bytes preparados, feche o temporário e verifique novamente o destino antes de instalar.
2. Com `overwrite` ausente ou `false`, instale com uma operação atômica que falhe se o nome já estiver ocupado, inclusive se isso ocorrer depois da última verificação. Preserve a entrada existente e retorne `failed` com a razão `O arquivo de saída já existe`. Com `overwrite: true`, use uma operação atômica que permita substituir um arquivo regular existente sem seguir um link simbólico na entrada final. Preserve a imagem anterior até que o novo PNG validado possa ser instalado. Se faltar uma operação segura para o ambiente, informe a limitação em `failed`.
3. Confira que o arquivo instalado corresponde ao PNG validado, por exemplo, comparando o hash dos bytes. Ao encerrar a execução, remova apenas os arquivos temporários que ela criou.

## Resultado e estados

- **Imagem de perfil criada** (`profile_created`) — Retorne `completed` quando o PNG original de 300 × 300 pixels estiver instalado e a conferência do arquivo final tiver passado. Devolva o caminho absoluto em `outputs.profile_path`. Registre em `summary` quais referências foram inspecionadas visualmente, quais foram enviadas ao gerador e se houve substituição.
- Em caso de entrada inválida, pasta inacessível, recurso indispensável indisponível, conflito impeditivo ou falha de geração, validação ou instalação, retorne `failed` com `reason`. Registre em `summary` a etapa alcançada e os critérios pendentes.
- Use `continue` apenas se uma etapa pendente puder prosseguir em outra chamada da mesma execução. Registre em `summary` o ponto de retomada. Preserve as entradas da chamada inicial ao retomar.
