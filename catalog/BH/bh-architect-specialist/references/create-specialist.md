# Criar especialista

Conduza o criador da ideia inicial até um pacote aprovado e verificável. A ideia, o diretório de destino, a imagem de perfil e a Estrutura do Especialista podem ser indicados na chamada. Quando uma definição indispensável estiver em aberto, obtenha a decisão durante a conversa.

## 1. Definir identidade e limites

Comece por quem vai chamar o especialista, qual problema ele resolve e o que espera receber. Proponha nome, slug e descrição curta a partir dessas respostas. Confirme o que ele pode ler, criar, editar ou entregar e quais ações dependem de aprovação. Defina o diretório de destino com o criador e confira se o nome do diretório corresponde ao slug.

Use exemplos concretos para resolver ambiguidades. Se o criador disser “revisar documentos”, esclareça se espera um parecer, uma versão corrigida ou ambos. Essa decisão muda os trabalhos oferecidos, suas permissões e seus entregáveis.

## 2. Identificar os trabalhos

Peça ao criador situações típicas de chamada. Para cada situação, identifique o pedido inicial, o resultado esperado e como o chamador vai usar a entrega. Proponha trabalhos separados quando puderem ser solicitados de forma independente e tiverem objetivos ou entregáveis próprios. Organize etapas de uma mesma execução no procedimento do trabalho.

Confirme para cada trabalho o ID, a categoria, a descrição e o pedido que servirá de `startup_prompt`. Valide a lista com o criador antes de detalhar os contratos individuais.

Identifique antes de projetar os contratos quais ferramentas ou sistemas vão consumir os esquemas de entrada e de saída. Confirme com o criador a integração prevista quando ela estiver em aberto. Consulte a documentação aplicável à versão e à configuração do consumidor para verificar o dialeto e o subconjunto de JSON Schema aceitos, incluindo as restrições e palavras-chave de que o contrato precisa. Modele as restrições com recursos aceitos pelo consumidor e pela Estrutura do Especialista. Se alguma exigência não puder ser expressa nos dois, leve ao criador a incompatibilidade e as opções que preservam o contrato.

## 3. Definir as entradas de cada trabalho

Percorra um exemplo de chamada com o criador. Identifique quais valores o chamador fornece, quais o especialista pode obter de fontes disponíveis e quais dependem de configuração do ambiente. Para cada entrada, defina nome, finalidade, tipo, restrições, obrigatoriedade e comportamento quando omitida. Se for um caminho, identifique o diretório de referência e o recurso esperado.

Pergunte o que deve acontecer quando faltar um dado ou houver uma decisão em aberto. Se o trabalho precisar consultar o criador durante a execução, confirme quais situações permitem `needs_creator` e o que a solicitação deve explicar. Confira também o que acontece se a execução não puder aguardar uma resposta. Trate a indisponibilidade de ferramentas e falhas de ambiente como impedimentos de execução quando inviabilizarem a conclusão.

## 4. Definir resultados, entregáveis e variáveis de saída

Pergunte como o chamador distingue cada resultado após o trabalho terminar. Para cada `outcome`, confirme o nome legível, o ID técnico, o significado e o critério de escolha. Declare pelo menos um resultado por trabalho. Uma auditoria que conclui que o material precisa de ajustes usa `completed` com o resultado correspondente.

Pergunte o que o chamador precisa receber para usar a entrega. Defina o conteúdo, o formato e o destino dos artefatos e, para cada variável de saída, confirme o ID, o valor representado, o tipo, as restrições e em quais variantes ela é exigida. Um relatório e o caminho para esse relatório são entregas diferentes. Devolva o caminho como variável somente quando ele for útil ao chamador e fizer parte do contrato aprovado.

Revise com o criador pelo menos uma chamada que termina normalmente e um caso que exige tratamento específico. Use esses cenários para confirmar quando a execução continua, aguarda o criador, conclui ou falha.

## 5. Escrever as instruções e os contratos

Use no `specialist.md` a frase de abertura com o nome e o slug do manifesto. Coloque ali o propósito, as responsabilidades e os limites comuns. Nas referências, documente o método de cada trabalho, as entradas e ferramentas necessárias, as etapas, os caminhos alternativos, os pontos de verificação, os critérios de aceite e como corrigir e rever a própria entrega. Encerre o `specialist.md` com o roteamento das referências por ID de trabalho.

No `specialist.toml`, declare os metadados, os trabalhos, seus prompts padrão, os resultados e as variáveis de saída aprovadas. Relacione cada entrada usada no prompt ao campo correspondente do esquema.

Crie um `input-schema.<work-id>.json` para cada trabalho. Use JSON Schema Draft 2020-12, descreva os campos em `properties` e liste em `required` os que precisam estar presentes. Nos trabalhos que preveem `needs_creator`, inclua os campos opcionais `message_to_creator` e `creator_response` e documente a retomada na referência aplicável.

Crie um único `output-schema.json`. Exija `result` e `summary` na raiz e use `anyOf` dentro de `result`. Modele `failed` com `reason`, `continue` com `status`, e `completed` com um `outcome` declarado e os `outputs` que a variante exigir. Quando pelo menos um trabalho previr `needs_creator`, inclua a variante com `message_to_creator`. Use objetos fechados e associe cada variável de saída ao mesmo ID do manifesto. A identificação do trabalho vem da chamada.

## 6. Preparar a imagem de perfil

Inclua no pacote proposto um `profile.png` quadrado de 300 × 300 pixels. Use `profile_source` quando fornecido e confira o formato e as dimensões com um decodificador. Resolva o caminho relativo a partir do diretório de trabalho. Em uma chamada em linguagem natural, `NULL` representa a omissão do campo.

Quando `profile_source` for omitido, obtenha a imagem pelo serviço de perfil configurado no ambiente. No BigHeads, use a rota `profile` do [executor de especialistas](../../../../docs/specialist-structure.md#chamar-um-especialista-pelo-executor). Localize `scripts/call-specialist.py` na raiz do BigHeads, a partir da raiz informada pelo ambiente ou da cópia do catálogo que contém este especialista. Use o Python de `scripts/.venv/Scripts/python.exe` no Windows ou `scripts/.venv/bin/python` em Unix quando o ambiente virtual local estiver presente. Em outra instalação, use o Python com as dependências do executor instaladas.

1. Crie uma pasta temporária exclusiva e gravável pelo executor, fora do destino do pacote. Ao executar na raiz do BigHeads, use o prefixo `.bigheads-profile-` para que a pasta fique fora do versionamento. Execute a partir de um diretório de trabalho que permita ao Codex gravar nessa área.
2. Use a ferramenta MCP `call_specialist` do servidor `bigheads_specialists` quando disponível. Passe o objeto abaixo em `request`. Se a ferramenta estiver indisponível, confira com `codex login status` se o CLI está autenticado no mesmo ambiente que executará o script. Com o CLI autenticado, envie o mesmo JSON ao script por arquivo ou pela entrada padrão. Use o caminho absoluto da pasta preparada e descreva em `theme` a especialidade definida para o pacote.

   ```json
   {
     "route": "profile",
     "inputs": {
       "destination_directory": "C:/projeto/.bigheads-profile-execucao",
       "theme": "Especialista em documentação de arquitetura",
       "overwrite": false
     }
   }
   ```

3. Na resposta `completed` com `outcome: profile_created`, use `result.outputs.profile_path`. Confira que o caminho absoluto corresponde ao `profile.png` na pasta preparada e confirme formato e dimensões com um decodificador.
4. Em caso de erro do executor ou retorno `failed`, corrija o que estiver ao seu alcance e informe o motivo se a geração continuar inviável. Trate uma pausa do provedor como trabalho pendente e preserve sua etapa de retomada quando disponível. Use `failed` quando não houver como retomar ou obter a imagem pelos recursos do ambiente. A omissão de `profile_source` aciona a geração automaticamente.

## 7. Conferir, aprovar e criar

Audite a proposta usando `references/audit-specialist.md`. Confira os arquivos, valide os esquemas segundo o Draft 2020-12 e execute casos válidos e inválidos. Teste também os esquemas que serão entregues no consumidor previsto, com dados fictícios e uma chamada mínima sem efeitos. Quando a saída for consumida pelo Codex CLI, passe o esquema completo a `codex exec --output-schema <arquivo>` e confira o JSON retornado. Registre o consumidor, a versão ou configuração relevante e o resultado. Se o consumidor estiver indisponível, informe a limitação e registre a compatibilidade como não verificada. Corrija as divergências encontradas e repita as verificações afetadas.

Apresente ao criador os caminhos, o conteúdo exato dos arquivos e a imagem de perfil. Identifique as decisões ainda em aberto e aguarde a aprovação antes de gravar o pacote no destino. Preserve a imagem proposta durante a pausa e registre seu caminho e hash junto à proposta para poder conferi-la na retomada.

Após a aprovação, confira a imagem proposta e instale os mesmos bytes como `profile.png` no pacote. Se precisar obter outra imagem, apresente a nova proposta para aprovação. Compare o pacote gravado com a proposta e repita as verificações afetadas por qualquer ajuste. Ao concluir, remova apenas os temporários criados por esta execução. Use **Especialista criado** (`specialist_created`) quando o pacote aprovado estiver gravado e conferido. Informe o diretório em `outputs.specialist_path`.
