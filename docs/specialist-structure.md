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
