"""Execute um trabalho do catálogo BigHeads com entrada e saída em JSON."""

import argparse
import asyncio
import json
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path
from typing import Any

try:
    from jsonschema import Draft202012Validator
    from jsonschema.exceptions import SchemaError, ValidationError
except ModuleNotFoundError as error:
    raise SystemExit(
        f"call-specialist: dependência ausente ({error.name}). "
        "Instale scripts/requirements.txt no Python usado para chamar o executor."
    ) from error


SCRIPTS = Path(__file__).resolve().parent
CATALOG = SCRIPTS.parent / "catalog"
CONFIG_PATH = SCRIPTS / "call-specialist.toml"
IDENTIFIER = re.compile(r"[a-z0-9][a-z0-9_-]*")


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Chave JSON repetida: {key}")
        result[key] = value
    return result


def invalid_json_constant(value):
    raise ValueError(f"Valor fora do padrão JSON: {value}")


def read_json(data):
    return json.loads(
        data.decode("utf-8-sig"),
        object_pairs_hook=unique_object,
        parse_constant=invalid_json_constant,
    )


def load_toml(path):
    with path.open("rb") as file:
        return tomllib.load(file)


def load_config():
    try:
        config = load_toml(CONFIG_PATH)
    except FileNotFoundError as error:
        raise ValueError(
            "Configuração ausente. Copie scripts/call-specialist.toml.example "
            "para scripts/call-specialist.toml."
        ) from error

    codex = config.get("codex", {})
    routes = config.get("routes", {})
    if (
        set(config) - {"codex", "routes"}
        or not isinstance(codex, dict)
        or not isinstance(routes, dict)
    ):
        raise ValueError("A configuração aceita as tabelas [codex] e [routes].")
    if set(codex) - {"executable", "model", "model_reasoning_effort", "sandbox"}:
        raise ValueError("Opção desconhecida na tabela [codex].")
    for key, value in codex.items():
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"codex.{key} deve ser um texto não vazio.")
    if codex.get("sandbox", "workspace-write") not in {"read-only", "workspace-write"}:
        raise ValueError("codex.sandbox deve ser read-only ou workspace-write.")
    return codex, routes


def resolve_request(request, routes):
    if not isinstance(request, dict) or not isinstance(request.get("inputs"), dict):
        raise ValueError("A chamada deve ser um objeto JSON com um objeto inputs.")
    if request.keys() == {"route", "inputs"}:
        route = request["route"]
        if not isinstance(route, str) or route not in routes:
            raise ValueError(f"Rota não configurada: {route!r}")
        target = routes[route]
    elif request.keys() == {"specialist_id", "work_id", "inputs"}:
        target = {key: request[key] for key in ("specialist_id", "work_id")}
    else:
        raise ValueError("Envie route e inputs, ou specialist_id, work_id e inputs.")
    if not isinstance(target, dict) or target.keys() != {"specialist_id", "work_id"}:
        raise ValueError("A rota deve declarar specialist_id e work_id.")
    for key, value in target.items():
        if not isinstance(value, str) or not IDENTIFIER.fullmatch(value):
            raise ValueError(
                f"{key} deve ser um ID com letras minúsculas, números, hífens ou sublinhados."
            )
    return target["specialist_id"], target["work_id"], request["inputs"]


def resolve_work(specialist_id, work_id):
    candidates = [CATALOG / specialist_id / "specialist.toml"]
    candidates.extend(CATALOG.glob(f"*/{specialist_id}/specialist.toml"))
    manifests = [path for path in candidates if path.is_file()]
    if len(manifests) != 1:
        raise ValueError(f"Esperado um pacote para {specialist_id!r} no catálogo, encontrados {len(manifests)}.")

    manifest_path = manifests[0]
    if not manifest_path.resolve().is_relative_to(CATALOG.resolve()):
        raise ValueError(f"O manifesto de {specialist_id!r} aponta para fora do catálogo.")
    manifest = load_toml(manifest_path)
    if manifest.get("specialist", {}).get("id") != specialist_id:
        raise ValueError(f"O ID em {manifest_path} não corresponde a {specialist_id!r}.")
    works = [work for work in manifest.get("works", []) if work.get("id") == work_id]
    if len(works) != 1:
        raise ValueError(f"Esperado um trabalho {work_id!r} em {specialist_id!r}, encontrados {len(works)}.")
    return manifest_path.parent, works[0]


def load_schema(path):
    schema = read_json(path.read_bytes())
    try:
        Draft202012Validator.check_schema(schema)
    except SchemaError as error:
        raise ValueError(f"Esquema inválido em {path}: {error.message}") from error
    return Draft202012Validator(schema)


def validate(validator, instance, label):
    try:
        validator.validate(instance)
    except ValidationError as error:
        raise ValueError(f"{label} inválida em {error.json_path}: {error.message}") from error


def execute_codex(config, specialist_dir, work_id, inputs, output_schema):
    executable_name = config.get("executable", "codex")
    executable = shutil.which(executable_name)
    if not executable:
        raise ValueError(f"Executável do Codex não encontrado: {executable_name}")
    if sys.platform == "win32" and Path(executable).suffix.lower() in {".bat", ".cmd"}:
        raise ValueError("No Windows, aponte codex.executable para o binário codex.exe.")

    instructions = (specialist_dir / "specialist.md").read_text(encoding="utf-8")
    instructions += (
        f"\n\nExecute o trabalho `{work_id}` com o objeto JSON recebido como mensagem. "
        "Resolva os caminhos dos arquivos do especialista citados nas instruções e referências "
        f"a partir de `{specialist_dir}`. A raiz do BigHeads fica em `{SCRIPTS.parent}`."
    )
    command = [
        executable, "exec", "--color", "never",
        "--sandbox", config.get("sandbox", "workspace-write"),
        "-c", "developer_instructions=" + json.dumps(instructions, ensure_ascii=False),
        "--output-schema", str(output_schema),
    ]
    if "model" in config:
        command.extend(["--model", config["model"]])
    if "model_reasoning_effort" in config:
        reasoning = json.dumps(config["model_reasoning_effort"], ensure_ascii=False)
        command.extend(["-c", f"model_reasoning_effort={reasoning}"])

    mcp_settings = {
        "command": sys.executable,
        "args": [str(Path(__file__).resolve()), "--mcp"],
        "cwd": str(Path.cwd()),
        "env_vars": ["CODEX_HOME", "CODEX_API_KEY", "OPENAI_API_KEY"],
        "tool_timeout_sec": 900,
        "tools.call_specialist.approval_mode": "approve",
    }
    for key, value in mcp_settings.items():
        command.extend(["-c", f"mcp_servers.bigheads_specialists.{key}={json.dumps(value)}"])

    with tempfile.TemporaryDirectory(prefix="bigheads-call-") as directory:
        last_message = Path(directory) / "response.json"
        process = subprocess.run(
            [*command, "--output-last-message", str(last_message), "-"],
            input=json.dumps(inputs, ensure_ascii=False, allow_nan=False).encode("utf-8"),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.PIPE,
            check=False,
        )
        if process.returncode:
            diagnostic = process.stderr.decode("utf-8", errors="replace").strip()
            raise ValueError(f"Codex terminou com código {process.returncode}.\n{diagnostic[-3000:]}")
        if not last_message.is_file() or not last_message.stat().st_size:
            raise ValueError("O Codex terminou sem uma resposta final.")
        return read_json(last_message.read_bytes())


def run(request, config, routes):
    specialist_id, work_id, inputs = resolve_request(request, routes)
    specialist_dir, work = resolve_work(specialist_id, work_id)
    input_schema = specialist_dir / f"input-schema.{work_id}.json"
    output_schema = specialist_dir / "output-schema.json"
    validate(load_schema(input_schema), inputs, "Entrada")
    output_validator = load_schema(output_schema)
    response = execute_codex(config, specialist_dir, work_id, inputs, output_schema)
    validate(output_validator, response, "Saída")
    result = response["result"]
    if result["status"] == "completed":
        outcomes = {item["id"] for item in work["outcomes"]}
        if result["outcome"] not in outcomes:
            raise ValueError(f"Outcome {result['outcome']!r} não declarado no trabalho {work_id!r}.")
        outputs = {item["id"] for item in work.get("outputs", [])}
        unexpected = result.get("outputs", {}).keys() - outputs
        if unexpected:
            raise ValueError(f"Saídas não declaradas em {work_id!r}: {', '.join(sorted(unexpected))}.")
    return response


def serve_mcp():
    try:
        from mcp.server.fastmcp import FastMCP
    except ModuleNotFoundError as error:
        raise ValueError(
            f"Dependência ausente ({error.name}). Instale scripts/requirements.txt no Python do executor."
        ) from error

    server = FastMCP("bigheads_specialists")

    @server.tool()
    async def call_specialist(request: dict[str, Any]) -> dict[str, Any]:
        """Execute um trabalho com inputs e route ou com inputs, specialist_id e work_id."""
        config, routes = load_config()
        return await asyncio.to_thread(run, request, config, routes)

    server.run(transport="stdio")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request", nargs="?", default="-", help="Arquivo JSON em UTF-8 ou - para stdin.")
    parser.add_argument("--mcp", action="store_true", help="Exponha a chamada como ferramenta MCP por stdio.")
    args = parser.parse_args()
    try:
        if args.mcp:
            serve_mcp()
            return 0
        config, routes = load_config()
        data = sys.stdin.buffer.read() if args.request == "-" else Path(args.request).read_bytes()
        response = run(read_json(data), config, routes)
        serialized = json.dumps(response, ensure_ascii=False, allow_nan=False)
        sys.stdout.buffer.write((serialized + "\n").encode("utf-8"))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(f"call-specialist: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
