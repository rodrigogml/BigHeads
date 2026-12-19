# Manual de uso dos componentes

Use a ficha para responder a uma pergunta de quem vai implementar uma interação. Qual componente já atende à necessidade e como configurá-lo com a API disponível no projeto?

## Onde registrar

O trabalho de definição do SDD Interaction Standards mantém a ficha no projeto consumidor. Use o índice de `docs-tlf/interaction-standards/gui.md` para localizar os contratos em `components/`. Para controles simples ou próprios sem arquivo no catálogo, use **Manual de uso** em `gui.md`. Para layouts, complete **Integração e exemplos** na ficha existente. Preserve os vínculos de `gui.md` e os IDs das capacidades.

Quando a biblioteca já oferecer um manual confiável, vincule a página e a versão pertinentes. Acrescente apenas as decisões de adoção, as restrições e os exemplos específicos que faltarem. Mantenha uma ficha por componente público, mesmo que ele seja usado em várias telas. Se o arquivo reunir vários controles, identifique cada um pelo nome público e pela origem. Referencie somente fontes do projeto ou da biblioteca adotada.

## Como preparar a ficha

1. **Identifique o contrato em uso.** Confira o símbolo público, módulo ou pacote, versão ou revisão examinada, dependências diretas relevantes e origem dos tokens. Compare exportações, tipos, documentação, testes e usos reais. Se uma divergência mudar a decisão de uso, apresente as evidências e encaminhe a escolha ao responsável.
2. **Explique a adoção.** Declare a finalidade, quando usar, limites, alternativas próximas e o que cabe à tela consumidora. Inclua uma prática recomendada e um erro de uso que ela evita. Mostre como selecionar variantes prontas e quando uma necessidade exige avaliar uma [mudança compartilhada](component-impact.md).
3. **Descreva a API pública comprovada.** Para propriedades e pontos de extensão, declare tipo, obrigatoriedade, padrão, ausência e valores aceitos. Para métodos e eventos, registre assinatura, parâmetros, retorno ou dados emitidos, momento, efeitos e limites. Identifique quem controla o valor e como as alterações retornam ao consumidor. Omita membros privados e seções sem aplicação.
4. **Mostre o uso mínimo.** Forneça um trecho funcional curto ou um link direto para exemplo reproduzível da versão usada. Informe os dados sintéticos, a ação, o resultado observável e a capacidade exercitada. Adicione uma variante quando esclarecer outro estado, configuração ou limite. Evite dependência de telas, serviços externos ou dados reais para demonstrar o controle isolado.
5. **Documente a interação.** Indique semântica e nome acessível, foco, teclas, toque, ajuda, erros e anúncios pertinentes. Diferencie as garantias do componente das responsabilidades do consumidor, como fornecer o rótulo. Vincule os contratos de estados e adaptação pertinentes.
6. **Vincule as evidências.** Para comportamentos difíceis de explicar em texto, como redimensionar colunas ou navegar por uma árvore, proponha uma demonstração interativa local na implementação. Quando disponível, vincule-a e indique como reproduzir os estados relevantes com a API pública. Mostre o efeito de cada controle. Vincule também testes e exemplos mantidos com o código. Uma demonstração local comprova somente os comportamentos exercitados.

## Estado e manutenção

Antes da implementação, descreva a necessidade e o cenário esperado como `planned`. Evite inventar assinaturas ou publicar código hipotético como utilizável. Use `unverified` quando faltar comprovação, `confirmed` para o que foi demonstrado e `n/a` com justificativa. Nas fichas detalhadas, a tabela **Capacidades** continua sendo a fonte desses estados. Na ficha de um controle simples, informe a situação junto da evidência. Em projetos existentes, preserve as capacidades encontradas e explicite lacunas de documentação.

Após uma entrega, confira a versão efetivamente consumida, os membros públicos, os exemplos e os resultados. Atualize a ficha pelo trabalho de definição. Para uma capacidade modificada, reavalie a evidência anterior antes de mantê-la como confirmada. A implementação mantém os testes e demonstrações em código quando autorizada. A auditoria registra divergências e encaminha as correções ao curador. Mantenha o histórico da mudança no plano e nas tarefas correspondentes.

## Exemplo de verificação

Em uma tabela com marcação, ordene por grupo e depois por nome, mantendo os dois critérios. Aumente a largura disponível. Confira que a ordem permanece e que a coluna de marcação conserva a largura, enquanto as demais distribuem o espaço conforme a configuração. A ficha deve mostrar como acionar a ordenação múltipla na biblioteca adotada e vincular as capacidades e evidências de ordenação e largura separadamente.
