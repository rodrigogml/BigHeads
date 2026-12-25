"""Regressões do adaptador de linha de comando e do seu ponto de entrada MCP."""

import asyncio
import io
import json
import runpy
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from bigheads import BackendResult, CodexCli


SCRIPT = Path(__file__).resolve().parents[2] / "scripts" / "call-specialist.py"
TARGET = {"specialist_id": "tlf-sdd-1-discovery-briefing", "work_id": "discovery-briefing"}
CONFIG = """\
[codex]
executable = "codex-teste"
model = "modelo-teste"
model_reasoning_effort = "medium"
sandbox = "read-only"
supported_block_types = ["text", "question"]
timeout_seconds = 300

[routes.briefing]
specialist_id = "tlf-sdd-1-discovery-briefing"
work_id = "discovery-briefing"
"""
QUESTION = {
    "summary": "Escolha de interface.",
    "result": {"status": "needs_creator", "message_to_creator": "Qual será a interface?"},
}


class ScriptTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent)
        self.addCleanup(temporary.cleanup)
        self.config_path = Path(temporary.name) / "call-specialist.toml"
        self.config_path.write_text(CONFIG, encoding="utf-8")
        with patch.object(sys, "path", sys.path.copy()):
            self.script = runpy.run_path(str(SCRIPT))
        # run_path devolve uma cópia. A função lê a configuração nos globais originais.
        self.script["load_config"].__globals__["CONFIG_PATH"] = self.config_path
        self.enterContext(patch("subprocess.Popen", side_effect=AssertionError("Subprocesso inesperado.")))
        self.backend = self.enterContext(
            patch.object(CodexCli, "run", return_value=BackendResult(json.dumps(QUESTION), "sessao"))
        )

    def invoke(self, *args, stdin=b""):
        stdout = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
        stderr = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
        with patch.multiple(
            sys, argv=[str(SCRIPT), *args], stdin=io.TextIOWrapper(io.BytesIO(stdin)),
            stdout=stdout, stderr=stderr,
        ):
            status = self.script["main"]()
            stdout.flush()
            stderr.flush()
            return status, stdout.buffer.getvalue().decode(), stderr.buffer.getvalue().decode()

    def test_route_from_stdin_returns_unwrapped_specialist_response(self):
        request = {"route": "briefing", "inputs": {"project_root": ".", "request": "Cálculo."}}
        data = json.dumps(request, ensure_ascii=False).encode("utf-8-sig")
        status, output, error = self.invoke(stdin=data)
        self.assertEqual((status, error), (0, ""))
        self.assertEqual(json.loads(output), QUESTION)
        self.backend.assert_called_once()
        call, config = self.backend.call_args.args[:2]
        self.assertEqual(call.specialist_id, TARGET["specialist_id"])
        self.assertEqual(call.work_id, TARGET["work_id"])
        self.assertEqual(json.loads(call.prompt), request["inputs"])
        self.assertEqual(call.model, "modelo-teste")
        self.assertEqual(call.reasoning_effort, "medium")
        self.assertEqual(config.executable, "codex-teste")
        self.assertEqual(config.sandbox, "read-only")
        self.assertEqual(config.supported_block_types, ("text", "question"))
        self.assertEqual(call.timeout_seconds, 300)
        server = config.mcp_servers["bigheads_specialists"]
        self.assertEqual(list(server["args"]), [str(SCRIPT), "--mcp"])

    def test_explicit_identifiers_and_resume_from_json_file(self):
        self.config_path.write_text("", encoding="utf-8")
        inputs = {
            "project_root": ".",
            "message_to_creator": QUESTION["result"]["message_to_creator"],
            "creator_response": "Desktop e console.",
        }
        path = self.config_path.with_suffix(".json")
        path.write_text(json.dumps({**TARGET, "inputs": inputs}), encoding="utf-8")
        response = {"result": {"status": "failed", "reason": "Sem acesso."}, "summary": "Pendente."}
        self.backend.return_value = BackendResult(json.dumps(response))
        status, output, error = self.invoke(str(path))
        self.assertEqual((status, error), (0, ""))
        self.assertEqual(json.loads(output), response)
        call, config = self.backend.call_args.args[:2]
        self.assertEqual(json.loads(call.prompt), inputs)
        self.assertEqual(config.sandbox, "workspace-write")
        self.assertEqual(config.supported_block_types, ("text",))

    def test_invalid_configurations(self):
        self.config_path.unlink()
        with self.assertRaises(ValueError):
            self.script["load_config"]()
        for data in (
            "[other]", "routes = 1", "[codex]\ninvalid = true",
            '[codex]\nmodel = " "', '[codex]\nsandbox = "other"',
        ):
            self.config_path.write_text(data, encoding="utf-8")
            with self.subTest(config=data), self.assertRaises(ValueError):
                self.script["load_config"]()
        self.backend.assert_not_called()

    def test_reject_invalid_requests_before_execution(self):
        for request in (
            None, {"route": "briefing", "inputs": []}, {"route": "unknown", "inputs": {}},
            {"route": "briefing", **TARGET, "inputs": {}},
            {**TARGET, "work_id": "../other", "inputs": {}},
            {"route": "briefing", "inputs": {"project_root": ".", "creator_response": "Sim."}},
        ):
            with self.subTest(request=request):
                status, output, error = self.invoke(stdin=json.dumps(request).encode())
                self.assertEqual((status, output), (1, ""))
                self.assertIn("call-specialist", error)
        with self.assertRaises(ValueError):
            self.script["resolve_request"]({"route": "broken", "inputs": {}}, {"broken": {}})
        self.backend.assert_not_called()

    def test_invalid_json_and_invalid_backend_output_only_write_errors_to_stderr(self):
        for malformed in (
            b'{"route":"briefing","route":"briefing","inputs":{"project_root":"."}}',
            b'{"route":"briefing","inputs":{"project_root":NaN}}',
        ):
            with self.subTest(malformed=malformed):
                status, output, error = self.invoke(stdin=malformed)
                self.assertEqual((status, output), (1, ""))
                self.assertTrue(error)
        self.backend.assert_not_called()
        self.backend.return_value = BackendResult('{"summary": "incompleto"}')
        data = json.dumps({**TARGET, "inputs": {"project_root": "."}}).encode()
        status, output, error = self.invoke(stdin=data)
        self.backend.assert_called_once()
        self.assertEqual((status, output), (1, ""))
        self.assertIn("call-specialist", error)

    def test_mcp_stdio_uses_same_route_and_response(self):
        module = Mock()
        server = module.FastMCP.return_value
        tools = {}

        def register(function):
            tools[function.__name__] = function
            return function

        server.tool.return_value = register
        with patch.dict(sys.modules, {"mcp.server.fastmcp": module}):
            self.assertEqual(self.invoke("--mcp"), (0, "", ""))
        module.FastMCP.assert_called_once_with("bigheads_specialists")
        server.run.assert_called_once_with(transport="stdio")
        request = {"route": "briefing", "inputs": {"project_root": "."}}
        self.assertEqual(asyncio.run(tools["call_specialist"](request)), QUESTION)
        self.backend.assert_called_once()

    def test_missing_executor_dependency_reports_installation_instructions(self):
        with patch.dict(sys.modules, {"bigheads": None}), patch.object(sys, "path", sys.path.copy()):
            with self.assertRaisesRegex(SystemExit, "requirements.txt"):
                runpy.run_path(str(SCRIPT))

    def test_mcp_entrypoint_exits_with_error_when_dependency_is_missing(self):
        stdout, stderr = io.TextIOWrapper(io.BytesIO()), io.TextIOWrapper(io.BytesIO())
        with patch.dict(sys.modules, {"mcp.server.fastmcp": None}), patch.multiple(
            sys, path=sys.path.copy(), argv=[str(SCRIPT), "--mcp"], stdout=stdout, stderr=stderr,
        ):
            with self.assertRaises(SystemExit) as stopped:
                runpy.run_path(str(SCRIPT), run_name="__main__")
        self.assertEqual(stopped.exception.code, 1)
        stdout.flush()
        stderr.flush()
        self.assertEqual(stdout.buffer.getvalue(), b"")
        self.assertIn(b"requirements.txt", stderr.buffer.getvalue())
        self.backend.assert_not_called()
