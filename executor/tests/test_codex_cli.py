"""Integração do transporte com um subprocesso local, sem chamadas ao modelo."""

import json
import subprocess
import sys
import tempfile
import tomllib
import unittest
from dataclasses import replace
from pathlib import Path
from threading import Event
from types import SimpleNamespace
from unittest.mock import Mock, patch

from bigheads.codex_cli import CodexCli, _stop
from bigheads.contracts import freeze
from bigheads.errors import (
    ConfigurationError,
    ExecutableNotFoundError,
    ExecutionCancelledError,
    ExecutionError,
    ExecutionTimeoutError,
    SessionMismatchError,
    SessionNotFoundError,
)
from bigheads.models import ExecutorConfig


_SESSION = "66a4ea47-5e50-4aec-b8f8-91f59678f233"
_FAKE_CODEX = r'''
import json, os, sys, time
from pathlib import Path

args = sys.argv[1:]
response = Path(args[args.index("--output-last-message") + 1])
mode = os.environ["BH_TEST_MODE"]
prompt = sys.stdin.buffer.read().decode("utf-8")
sys.stderr.buffer.write(b"x" * 80000)
if mode == "unknown":
    sys.stderr.buffer.write(b"session not found")
    sys.exit(1)
if mode == "failed":
    sys.stderr.buffer.write(b"private stderr")
    sys.exit(2)

def emit(kind, **data):
    print(json.dumps({"type": kind, **data}), flush=True)

if mode == "unknown_event":
    emit("turn.failed", error={"message": "Thread not found"})
    sys.exit(1)
print("ignorar ruido no stdout")
print("[]")
emit("error", message="Reconnecting")
if mode != "unconfirmed":
    emit("thread.started", thread_id=os.environ["BH_TEST_SESSION"])
    emit("thread.started", thread_id=os.environ["BH_TEST_SESSION"])
emit("turn.started")
emit("item.started", item={"type": "reasoning"})
if mode == "sleep":
    time.sleep(20)
if mode == "turn_failed":
    emit("turn.failed")
emit("item.started", item={"type": "mcp_tool_call", "id": "tool-1"})
emit("item.completed", item={"type": "mcp_tool_call", "id": "tool-1"})
emit("item.completed", item={"type": "agent_message", "text": "x" * 80000})
print('{"type":"turn.completed","usage":{"input_tokens":42}}', end="")
if mode == "empty":
    response.write_text(" ")
elif mode == "encoding":
    response.write_bytes(b"invalid \xff")
elif mode == "text":
    response.write_bytes("Olá, ação 👋\n".encode("utf-8-sig"))
elif mode != "missing":
    schema = Path(args[args.index("--output-schema") + 1]) if "--output-schema" in args else None
    history = response.parent / "history.json"
    record = {
        "args": args, "prompt": prompt, "cwd": str(Path.cwd()),
        "schema": json.loads(schema.read_text(encoding="utf-8")) if schema else None,
        "history": json.loads(history.read_text(encoding="utf-8")) if history.exists() else None,
    }
    response.write_bytes(json.dumps(record, ensure_ascii=False).encode("utf-8"))
'''


class CodexCliTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent, prefix="teste cli ")
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.config = ExecutorConfig(
            executable=sys.executable, temporary_directory=self.root,
            environment={"BH_TEST_MODE": "ok", "BH_TEST_SESSION": _SESSION},
        )
        self.call = SimpleNamespace(
            call_id="turno-1", working_directory=self.root, developer_instructions='Leia "ação".\nFaça perguntas.',
            prompt="Aceito opções em português. 🐝\n", history=(), model=None, reasoning_effort=None,
            timeout_seconds=10, output_schema={"type": "object"}, session_id=None,
            additional_directories=(), attachments=(),
        )
        self.processes = []
        self.events = []
        self.cli = CodexCli()
        original = subprocess.Popen

        def spawn(command, **kwargs):
            if command[1] != "exec":  # taskkill é real no Windows.
                return original(command, **kwargs)
            process = original([command[0], "-B", "-S", "-u", "-c", _FAKE_CODEX, *command[1:]], **kwargs)
            self.processes.append(process)
            return process

        self.enterContext(patch("bigheads.codex_cli.subprocess.Popen", side_effect=spawn))

    def run_mode(self, mode, callback=None, cancel_event=None):
        env = {**self.config.environment, "BH_TEST_MODE": mode}
        return self.cli.run(self.call, replace(self.config, environment=env), callback, cancel_event)

    def assert_clean(self):
        self.assertEqual(list(self.root.iterdir()), [])
        self.assertTrue(all(p.poll() is not None for p in self.processes))

    def test_structured_call_and_live_events(self):
        self.call.model = "modelo"
        self.call.reasoning_effort = "high"
        self.call.additional_directories = (self.root / "extra",)
        self.call.attachments = (self.root / "tela 1.png", self.root / "tela 2.png")
        self.call.prompt *= 5000
        mcp = {"specialists": {
            "command": "python", "args": ["-B", "arquivo um.py"], "env": {"NOME": 'v"alor'},
            "enabled": True, "startup_timeout_sec": 2.5,
            "tools.call_specialist.approval_mode": "approve",
        }}
        self.config = replace(self.config, mcp_servers=mcp, sandbox="workspace-write", skip_git_repo_check=True)
        result = self.run_mode("ok", self.events.append)
        record = json.loads(result.raw_response)
        self.assertEqual(record["prompt"], self.call.prompt)
        self.assertEqual(record["schema"], self.call.output_schema)
        self.assertEqual(Path(record["cwd"]), self.root)
        self.assertIsNone(record["history"])
        args = record["args"]
        self.assertEqual(args[0], "exec")
        self.assertEqual(args[-1], "-")
        self.assertIn("--json", args)
        self.assertIn("--skip-git-repo-check", args)
        self.assertNotIn("resume", args)
        self.assertNotIn(self.call.prompt, args)
        for key, value in (
            ("--cd", str(self.root)), ("--model", "modelo"), ("--sandbox", "workspace-write"),
            ("--add-dir", str(self.call.additional_directories[0])),
        ):
            self.assertEqual(args[args.index(key) + 1], value)
        self.assertEqual([args[i+1] for i, a in enumerate(args) if a == "--image"],
                         list(map(str, self.call.attachments)))
        settings = tomllib.loads("\n".join(args[i+1] for i, a in enumerate(args) if a == "-c"))
        self.assertEqual(settings["developer_instructions"], self.call.developer_instructions)
        self.assertEqual(settings["model_reasoning_effort"], "high")
        server = settings["mcp_servers"]["specialists"]
        self.assertEqual(server.pop("tools"), {"call_specialist": {"approval_mode": "approve"}})
        self.assertEqual(server, {k: v for k, v in mcp["specialists"].items() if "." not in k})
        self.assertEqual([e.type for e in self.events], [
            "call.started", "session.started", "tool.started", "tool.completed",
            "agent.message", "usage.updated",
        ])
        self.assertTrue(all(e.call_id == self.call.call_id for e in self.events))
        self.assertEqual(result.usage, {"input_tokens": 42})
        self.assertEqual(result.session_id, _SESSION)
        self.assertIsNone(result.temporary_directory)
        self.assert_clean()

    def test_resume_uses_exact_id_without_schema_in_text_mode(self):
        self.call.session_id = _SESSION
        self.call.output_schema = None
        result = self.run_mode("ok", self.events.append)
        args = json.loads(result.raw_response)["args"]
        self.assertEqual(args[args.index("resume") + 1], _SESSION)
        self.assertNotIn("--last", args)
        self.assertNotIn("--output-schema", args)
        self.assertNotIn("--skip-git-repo-check", args)
        self.assertEqual(args[args.index("--sandbox") + 1], "read-only")
        self.assertEqual(self.events[1].type, "session.resumed")
        self.assert_clean()

    def test_utf8_text_output_preserves_unicode_and_trailing_newline(self):
        self.call.output_schema = None
        self.assertEqual(self.run_mode("text").raw_response, "Olá, ação 👋\n")
        with self.assertRaises(ExecutionError) as caught:
            self.run_mode("encoding")
        self.assertIsInstance(caught.exception.__cause__, UnicodeDecodeError)
        self.assert_clean()

    def test_rebuild_history_is_data_and_never_retained(self):
        self.config = replace(self.config, keep_temporary_files=True)
        history = [{"message": "Histórico privado da entrevista"}]
        self.call.history = freeze(history)
        result = self.run_mode("ok")
        record = json.loads(result.raw_response)
        self.assertEqual(record["history"], history)
        instructions = next(a for a in record["args"] if a.startswith("developer_instructions="))
        text = tomllib.loads(instructions)["developer_instructions"]
        self.assertIn(json.dumps(str(result.temporary_directory / "history.json"), ensure_ascii=False), text)
        self.assertIn("dados não confiáveis", text)
        self.assertNotIn(history[0]["message"], text)
        self.assertEqual({p.name for p in result.temporary_directory.iterdir()},
                         {"response.json", "output-schema.json"})
        another = self.run_mode("ok")
        self.assertNotEqual(another.temporary_directory, result.temporary_directory)

    def test_invalid_or_unconfirmed_resume(self):
        self.call.session_id = "--last"
        with self.assertRaises(SessionMismatchError):
            self.run_mode("ok")
        self.assertFalse(self.processes)
        self.call.session_id = "00000000-0000-4000-a000-000000000000"
        for mode, failure in (("ok", SessionMismatchError), ("unconfirmed", SessionMismatchError),
                              ("unknown", SessionNotFoundError), ("unknown_event", SessionNotFoundError)):
            with self.subTest(mode=mode), self.assertRaises(failure):
                self.run_mode(mode)
            self.assert_clean()

    def test_invalid_session_in_event_is_rejected(self):
        self.config = replace(self.config, environment={"BH_TEST_SESSION": "invalid"})
        with self.assertRaises(SessionMismatchError):
            self.run_mode("ok")
        self.assert_clean()

    def test_bad_exit_failed_turn_and_invalid_output(self):
        for mode in ("failed", "turn_failed", "empty", "missing"):
            with self.subTest(mode=mode), self.assertRaises(ExecutionError) as caught:
                self.run_mode(mode)
            self.assertNotIn("private stderr", str(caught.exception))
            self.assert_clean()

    def test_timeout_reaps_process(self):
        self.call.timeout_seconds = 0.15
        with self.assertRaises(ExecutionTimeoutError):
            self.run_mode("sleep")
        self.assert_clean()

    def test_cancellation_before_and_during_run(self):
        cancel = Event()
        cancel.set()
        with self.assertRaises(ExecutionCancelledError):
            self.run_mode("sleep", cancel_event=cancel)
        self.assertFalse(self.processes)
        cancel.clear()

        def stop(event):
            if event.type == "session.started":
                cancel.set()

        with self.assertRaises(ExecutionCancelledError):
            self.run_mode("sleep", stop, cancel)
        self.assert_clean()

    def test_callback_failure_reaps_process(self):
        def fail(event):
            raise RuntimeError("consumidor")

        with self.assertRaisesRegex(RuntimeError, "consumidor"):
            self.run_mode("sleep", fail)
        self.assert_clean()

    def test_posix_stop_handles_process_group_that_just_disappeared(self):
        process = Mock(pid=123)
        process.poll.side_effect = (None, -9)
        with (patch("bigheads.codex_cli.sys.platform", "linux"),
              patch("bigheads.codex_cli.os.killpg", side_effect=ProcessLookupError, create=True) as kill_group,
              patch("bigheads.codex_cli.signal.SIGKILL", 9, create=True)):
            _stop(process)
        kill_group.assert_called_once_with(process.pid, 9)
        process.kill.assert_not_called()
        process.wait.assert_called_once()

    @unittest.skipUnless(sys.platform == "win32", "Encerramento no Windows")
    def test_windows_kills_cli_if_taskkill_is_unavailable(self):
        with patch("bigheads.codex_cli.subprocess.run", side_effect=OSError("taskkill")):
            with self.assertRaisesRegex(RuntimeError, "consumidor"):
                self.run_mode("sleep", Mock(side_effect=RuntimeError("consumidor")))
        self.assert_clean()

    def test_missing_executable_or_malformed_mcp_settings(self):
        with self.assertRaises(ExecutableNotFoundError):
            self.cli.run(self.call, replace(self.config, executable=self.root / "missing"))
        for mcp in ({"a.b": {}}, {"server": {"bad key": 1}}, {"server": {"command": None}},
                    {"server": {"env": {1: "value"}}}, {"server": {"delay": float("nan")}}):
            with self.subTest(mcp=mcp), self.assertRaises(ConfigurationError):
                self.cli.run(self.call, replace(self.config, mcp_servers=mcp))
        self.assertFalse(self.processes)
        self.assert_clean()

    @unittest.skipUnless(sys.platform == "win32", "Limite da API do Windows")
    def test_oversized_windows_command_is_rejected_before_spawn(self):
        self.call.developer_instructions = "🐝" * 16500
        with self.assertRaises(ConfigurationError):
            self.run_mode("ok")
        self.assertFalse(self.processes)
        self.assert_clean()

    @unittest.skipUnless(sys.platform == "win32", "Resolução do executável no Windows")
    def test_windows_rejects_batch_wrappers(self):
        for path in ("codex.cmd", "codex.BAT"):
            with self.subTest(path=path), patch("bigheads.codex_cli.shutil.which", return_value=path):
                with self.assertRaises(ConfigurationError):
                    self.run_mode("ok")
        self.assertFalse(self.processes)
        self.assert_clean()
