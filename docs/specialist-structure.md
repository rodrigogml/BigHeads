# Estrutura do Especialista

Todo especialista deve seguir a estrutura abaixo. O nome do seu diretório deve ser o ID do especialista, chamado de slug. O diretório pode ficar diretamente no catálogo (`<slug>/`) ou dentro de uma pasta que agrupa especialistas por função (`<grupo>/<slug>/`).

Na raiz do diretório do especialista, devem existir dois arquivos:

- `specialist.md` identifica o especialista, contém suas instruções-base e é o ponto de partida para carregá-las.
- `specialist.toml` define os metadados do especialista, incluindo o slug, o nome completo e as definições de parâmetros, propriedades e variáveis de entrada.

O `specialist.toml` organiza os metadados em uma seção `[specialist]`, com o slug (`id`), o nome completo (`name`), uma descrição curta do especialista (`short_description`) e a versão do contrato (`version`). Cada bloco `[[works]]` declara um trabalho com ID (`id`), categoria (`category`), descrição (`description`) e prompt inicial (`startup_prompt`). Quando aplicáveis, `[[works.outcomes]]` declara os resultados condicionais e `[[works.outputs]]` declara os dados devolvidos pelo trabalho.

## Exemplo de `specialist.toml`

```toml
[specialist]
id = "revisor-tecnico"
name = "Revisor Técnico"
short_description = "Revisa documentação técnica."
version = 1

[[works]]
id = "review-documentation"
category = "audit"
description = "Avaliar a clareza e a consistência da documentação técnica."
startup_prompt = "Revise a documentação indicada e registre os ajustes necessários."
```

# Mandamentos do Especialista

## 1. Estado final do trabalho

O especialista deve retornar um estado final ao encerrar a execução de um trabalho.

- `failed` (falha): o especialista não conseguiu concluir o trabalho. O retorno deve identificar o impedimento.
- `completed` (concluído): o especialista concluiu o trabalho. Se o trabalho declarar resultados condicionais em `[[works.outcomes]]`, o retorno deve indicar um desses resultados.

Um resultado negativo não caracteriza falha de execução. Uma auditoria pode ser concluída e indicar que o material precisa de revisão.

## 2. Frase de abertura do especialista

O primeiro conteúdo textual de `specialist.md` deve ser a frase `Assuma o papel de {{nome_do_especialista}}.`, antes de qualquer título ou introdução.

O marcador deve ser substituído pelo nome oficial declarado em `specialist.toml`. O restante da frase deve permanecer inalterado.

Exemplo: `Assuma o papel de Specialist Architect.`

## 3. Instruções gerais e referências

O `specialist.md` deve reunir as regras, responsabilidades e limites que se aplicam a todos os trabalhos. Os procedimentos específicos de cada trabalho devem ficar em arquivos próprios na pasta `References/`.

A última seção de `specialist.md` deve listar as referências, resumir o conteúdo de cada uma e indicar quando sua leitura é obrigatória. O especialista deve ler apenas as referências pertinentes ao trabalho solicitado.
