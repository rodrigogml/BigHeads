# Normalização e unicidade de nomes

Use esta referência quando a feature envolver nomes declarados únicos. Aplique as decisões aprovadas do projeto. Leve aos artefatos existentes do consumidor as regras e os exemplos pertinentes, sem criar um documento de unicidade ou depender de links para o catálogo de especialistas.

## Escopo e equivalência

Identifique na spec o requisito, a entidade, o campo, os registros participantes e onde o nome precisa ser exclusivo. O escopo pode ser global, por empresa, estabelecimento, usuário, catálogo, entidade superior ou combinação de atributos. Declare como tratar um escopo opcional, como a raiz de uma hierarquia. Confirme se o próprio nome é obrigatório e como tratar sua ausência.

Ofereça o padrão abaixo para nomes de cadastro. Considere separadamente nomes de pessoas, razões sociais, códigos, identificadores, e-mails e nomes de usuário. Para cada exceção, registre a distinção relevante, os campos ou idiomas afetados, a justificativa e exemplos aprovados. Se uma escolha pendente mudar quais registros podem coexistir, encaminhe-a ao criador ou ao SDD Specification Clarify.

## Entrada, apresentação e comparação

Preserve a **entrada original** no rascunho para correção. O contrato recebe o nome informado. A chave de comparação é interna e fica fora dos campos de entrada e saída do cliente.

Para obter o **nome normalizado** que será armazenado e exibido, preserve caixa, acentos, pontuação, hífens e dígitos.

1. Valide o texto Unicode e normalize em NFC.
2. Converta espaços Unicode, tabulações e quebras de linha em espaço comum (`U+0020`). Remova apenas os separadores invisíveis definidos como sem significado no contexto, por padrão `U+200B`, `U+2060` e `U+FEFF`. Rejeite controles não permitidos.
3. Elimine espaços das extremidades, reduza sequências internas a um espaço e assegure NFC ao final. Rejeite nomes informados sem conteúdo visível.
4. Aplique os limites de comprimento na unidade definida pelo projeto após a normalização, sem truncar. Confira que repetir a normalização mantém o resultado.

Derive a **chave de comparação** do nome normalizado. Por padrão, aplique *case folding* Unicode, decomposição canônica (NFD), remoção dos diacríticos ignorados pela política e recomposição em NFC. Declare quais marcas têm significado nas escritas atendidas. Preserve pontuação, espaços entre palavras e números, inclusive zeros iniciais. Evite transliteração ou eliminação indiscriminada de marcas. Rejeite uma chave vazia para um nome informado.

Use os pares abaixo como exemplos do padrão no mesmo escopo. A notação `\uXXXX` representa o caractere Unicode indicado.

| Entrada A | Nome A para exibição | Entrada B | Equivalentes? |
|---|---|---|---|
| `  Gestão   Comercial  ` | `Gestão Comercial` | `GESTAO COMERCIAL` | Sim |
| `Financeiro` | `Financeiro` | `financeiro` | Sim |
| `Plano  A` | `Plano A` | `Plano A` | Sim |
| `Sa\u0303o\u00A0Paulo` | `São Paulo` | `sao paulo` | Sim |
| `Equipe\u0009Sul\u200B` | `Equipe Sul` | `EQUIPE SUL` | Sim |
| `Plano-A` | `Plano-A` | `Plano A` | Não |
| `Produto 01` | `Produto 01` | `Produto 1` | Não |
| `A&B` | `A&B` | `AB` | Não |

## Gravação e consulta

Registre em `data-model.md`, na matriz de persistência e integridade, a camada responsável pela derivação, a regra de participação e a garantia atômica sobre escopo e chave. Identifique como o serviço determina o escopo autorizado e recalcula a chave a cada gravação do nome. Aplique o mesmo critério nas integrações, importações e consultas por equivalência. Busca parcial, ordenação e sugestões podem ter critérios próprios. Uma consulta prévia de disponibilidade é apenas orientativa.

Escolha um mecanismo compatível com o armazenamento, como coluna técnica com restrição única, índice funcional ou gravação condicional atômica. Verifique se a comparação efetiva do mecanismo preserva os pares equivalentes e distintos da spec. Registre a implementação e a versão das regras de comparação quando afetarem a reprodução do resultado.

| Operação | Comportamento a planejar |
|---|---|
| Inclusão e duplicação | Exigir um nome livre no destino. A cópia recebe identidade própria. |
| Alteração | Desconsiderar somente a identidade em edição. Permitir corrigir a grafia do próprio nome mesmo que a chave permaneça igual. Se houver conflito com outro item, preservar o registro anterior. |
| Inativação e reativação | Aplicar a política aprovada de reserva ou liberação do nome. Revalidar ao reativar e prever o conflito se o nome puder ser reutilizado. |
| Exclusão lógica e restauração | Aplicar a política expressa de liberação ou reserva. Conferir a disponibilidade na restauração antes de mudar o estado. |
| Mudança de escopo | Validar no destino e preservar a origem se a transferência falhar. |
| Importação | Detectar duplicidades no lote e com dados já gravados. Vincular erros às linhas e declarar se o lote é atômico ou admite sucesso parcial. |

Defina um erro de domínio estável de duplicidade associado ao campo. Nos contratos aplicáveis, trate de modo consistente a detecção antecipada e a recusa na gravação. Se a própria existência do outro registro for restrita, preserve o sigilo tanto no código público quanto na [mensagem de recuperação](../../tlf-sdd-interaction-standards/references/fundamental-components.md#duplicidade-de-nomes).

## Adoção e mudanças

Ao introduzir ou revisar a política, planeje recalcular as chaves com as novas regras. Considere todos os registros que reservam o nome, inclusive inativos quando aplicável. Agrupe as colisões por escopo e chave, incluindo conflitos entre estados diferentes.

Antes de recomendar a migração, submeta as colisões ao responsável. Se os dados estiverem indisponíveis, identifique o levantamento pendente. Nunca presuma autorização para mesclar, excluir ou renomear registros. Registre no modelo o tratamento aprovado, a proteção contra novas colisões durante a transição e a conferência final da garantia. Use `research.md` para decisões técnicas novas conforme a Fase 0.

## Verificação

Use exemplos sintéticos da spec na matriz e, para fluxos críticos, em `quickstart.md`. Planeje as verificações aplicáveis e seus resultados observáveis.

- Exercite os pares de comparação, texto inválido, controles proibidos, entrada formada apenas por espaços ou separadores invisíveis, limite após normalização e excesso. Confira a grafia após salvar e reabrir.
- Compare a inclusão por canais diferentes, o envio indevido de uma chave pelo cliente e os caminhos de alteração, cópia, reativação, restauração, transferência e importação. Confirme que uma chave fornecida pelo cliente jamais modifica a decisão.
- Simule duas inclusões independentes e simultâneas de nomes equivalentes inicialmente livres. No mesmo escopo, espere um registro e uma recusa identificável. Em escopos independentes, espere dois sucessos. Confira os dados finais, a ausência de gravação parcial indevida e a orientação para correção.
- Para mudanças de política, inclua registros antes distintos que passem a colidir e registros que devam continuar distintos. Confira o tratamento de cada grupo e a equivalência das consultas após a transição.
