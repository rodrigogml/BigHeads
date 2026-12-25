"""Execute um trabalho do catálogo BigHeads com entrada e saída em JSON."""

import argparse
import asyncio
import json
import re
import sys
import tomllib
from pathlib import Path
from typing import Any

SCRIPTS = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS.parent / "executor" / "src"))

try:
    from bigheads import BigHeadsError, BigHeadsExecutor, ExecutionRequest, ExecutorConfig
    from bigheads.contracts import loads_json as read_json
except ModuleNotFoundError as error:
    raise SystemExit(
        f"call-specialist: dependência ausente ({error.name}). "
        "Instale scripts/requirements.txt no Python usado para chamar o executor."
    ) from error

CATALOG = SCRIPTS.parent / "catalog"
CONFIG_PATH = SCRIPTS / "call-specialist.toml"
IDENTIFIER = re.compile(r"[a-z0-9][a-z0-9_-]*")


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
    texts = {"executable", "model", "model_reasoning_effort", "sandbox"}
    if set(codex) - texts - {"supported_block_types", "timeout_seconds"}:
        raise ValueError("Opção desconhecida na tabela [codex].")
    for key in texts.intersection(codex):
        value = codex[key]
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


def run(request, config, routes):
    specialist_id, work_id, inputs = resolve_request(request, routes)
    mcp_settings = {
        "command": sys.executable,
        "args": [str(Path(__file__).resolve()), "--mcp"],
        "cwd": str(Path.cwd()),
        "env_vars": ["CODEX_HOME", "CODEX_API_KEY", "OPENAI_API_KEY"],
        "tool_timeout_sec": 900,
        "tools.call_specialist.approval_mode": "approve",
    }
    executor = BigHeadsExecutor(ExecutorConfig(
        catalog_paths=(CATALOG,),
        executable=config.get("executable", "codex"),
        sandbox=config.get("sandbox", "workspace-write"),
        model=config.get("model"),
        reasoning_effort=config.get("model_reasoning_effort"),
        **{key: config[key] for key in ("supported_block_types", "timeout_seconds") if key in config},
        mcp_servers={"bigheads_specialists": mcp_settings},
    ))
    call = executor.prepare(ExecutionRequest(
        specialist_id=specialist_id, work_id=work_id, inputs=inputs,
    ), recovery=True)
    return executor.execute(call).response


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
    except (BigHeadsError, OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(f"call-specialist: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
