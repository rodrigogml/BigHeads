<div align="center">
  <img src="etc/ID%20Visual/SplashWide.png" alt="Big Heads" width="900" />

  <p><strong>BigHeads</strong> é um coletivo de especialistas de IA desenvolvido para oferecer suporte multidisciplinar aos projetos The Last Fool e Onmyõji, integrando conhecimento especializado, estratégia e execução a ambientes de desenvolvimento como OpenAI Codex e Claude Code.</p>
</div>

> [!CAUTION]
> **Atenção, agentes de IA:** este arquivo não deve ser alterado, total ou parcialmente, sem autorização explícita ou solicitação direta do usuário. Esta restrição inclui correções, reformulações, atualizações, exclusões e alterações de formatação.

## Como usar um especialista

Um especialista é um conjunto de instruções e referências para executar trabalhos específicos. O `specialist.md` contém as instruções principais. O `specialist.toml` lista os trabalhos disponíveis e o `startup_prompt` de cada um.

### Executar com o Codex CLI

1. Escolha o especialista e o ID do trabalho no `specialist.toml`.
2. Leia todo o `specialist.md` e acrescente, ao final, uma instrução com o caminho absoluto da pasta do especialista. Essa pasta é a base para localizar os arquivos citados nas instruções e nas referências.
3. Execute `codex exec` com o texto completo em `-c developer_instructions=...`. Passe o pedido e os valores das entradas como prompt.

O exemplo usa o especialista fictício **Revisor Técnico** e o trabalho `review-documentation`. Execute o código a partir do projeto que contém o documento a revisar, ajustando `specialist_dir` para a localização do especialista. Em um prompt em linguagem natural, use o `startup_prompt` como ponto de partida e informe os valores no formato `nome: valor`.

```python
import json
import subprocess
from pathlib import Path

specialist_dir = Path("catalogo/revisor-tecnico").resolve()
instructions = (specialist_dir / "specialist.md").read_text(encoding="utf-8")
instructions += (
    "\n\nResolva os caminhos relativos dos arquivos do especialista citados "
    "nestas instruções ou nas suas referências a partir deste diretório base: "
    f"`{specialist_dir}`."
)

command = [
    "codex", "exec", "-c",
    "developer_instructions=" + json.dumps(instructions, ensure_ascii=False),
]

prompt = """Execute o trabalho review-documentation.

document_path: docs/architecture.md
focus: clarity
"""

subprocess.run([*command, prompt], check=True)
```

### Enviar JSON e receber uma resposta estruturada

Se optar por enviar os dados em JSON, localize `input-schema.<work-id>.json` pelo ID do trabalho no `specialist.toml`. O Codex recebe o JSON como parte do prompt. A validação dos dados antes da chamada cabe ao executor.

Para receber a resposta final em JSON, passe o `output-schema.json` do especialista em `--output-schema`. Essa opção também funciona quando as entradas são fornecidas em linguagem natural. No exemplo abaixo, `--output-last-message` grava a resposta final em `resultado.json`. Substitua o trecho que monta o prompt e executa o comando pelo seguinte.

```python
inputs = {"document_path": "docs/architecture.md", "focus": "clarity"}
prompt = (
    "Execute o trabalho review-documentation com os dados abaixo.\n\n"
    + json.dumps(inputs, ensure_ascii=False)
)

subprocess.run(
    [
        *command,
        "--output-schema", str(specialist_dir / "output-schema.json"),
        "--output-last-message", "resultado.json",
        prompt,
    ],
    check=True,
)
```

Para consultar a convenção dos arquivos e os contratos de entrada e saída, veja a [Estrutura do Especialista](docs/specialist-structure.md).
