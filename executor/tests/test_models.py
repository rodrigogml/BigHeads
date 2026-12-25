"""Opções do consumidor, solicitações e persistência de uma pausa."""

import json
import unittest
from dataclasses import FrozenInstanceError, replace
from pathlib import Path

from bigheads.errors import ConfigurationError, InputValidationError, SessionError
from bigheads.models import ExecutionContinuation, ExecutionRequest, ExecutorConfig


class ConfigTests(unittest.TestCase):
    def test_defaults(self):
        config = ExecutorConfig()
        self.assertEqual(config.supported_block_types, ("text",))
        self.assertEqual(config.sandbox, "read-only")
        self.assertTrue(config.structured_output)
        self.assertFalse(config.keep_temporary_files)

    def test_paths_and_options_are_copied(self):
        environment = {"TOKEN": "sigiloso"}
        servers = {"local": {"command": "servidor", "args": ["sigiloso"]}}
        support = ["text", "table"]
        config = ExecutorConfig(
            executable=Path("bin/codex"), catalog_paths=["catalog"], temporary_directory=Path("tmp"),
            model="modelo", reasoning_effort="medium", sandbox="workspace-write", timeout_seconds=0.5,
            supported_block_types=support, environment=environment, mcp_servers=servers,
            developer_instructions=["sigiloso"],
        )
        self.assertEqual(config.executable, str(Path("bin/codex")))
        self.assertEqual(config.catalog_paths, (Path.cwd() / "catalog",))
        self.assertEqual(config.temporary_directory, Path.cwd() / "tmp")
        support.clear()
        servers["local"]["args"].clear()
        environment.clear()
        self.assertEqual(config.supported_block_types, ("text", "table"))
        self.assertEqual(config.environment["TOKEN"], "sigiloso")
        self.assertEqual(config.mcp_servers["local"]["args"], ("sigiloso",))
        self.assertNotIn("sigiloso", repr(config))
        with self.assertRaises(TypeError):
            config.environment["TOKEN"] = "alterado"

    def test_invalid_options(self):
        for options in (
            {"timeout_seconds": 0}, {"timeout_seconds": True}, {"timeout_seconds": float("inf")},
            {"timeout_seconds": None}, {"structured_output": None}, {"model": "\ud800"},
            {"timeout_seconds": float("nan")}, {"structured_output": 1}, {"model": " "},
            {"reasoning_effort": 0}, {"sandbox": "unrestricted"}, {"skip_git_repo_check": "sim"},
            {"keep_temporary_files": 1}, {"catalog_paths": "catalog"}, {"catalog_paths": [""]},
            {"temporary_directory": 1}, {"supported_block_types": "text"},
            {"developer_instructions": [""]}, {"executable": "\0"}, {"environment": []},
            {"environment": {"": "valor"}}, {"environment": {"A=B": "valor"}},
            {"environment": {"A": "x\0"}}, {"environment": {"A": 1}},
            {"mcp_servers": []}, {"mcp_servers": {"local": "x"}},
        ):
            with self.subTest(options=options), self.assertRaises(ConfigurationError):
                ExecutorConfig(**options)


class RequestTests(unittest.TestCase):
    def test_structured_request_round_trip(self):
        inputs = {"itens": [{"valor": "sigiloso"}, False, None]}
        request = ExecutionRequest(
            work_id="briefing", specialist_id="autor", inputs=inputs,
            working_directory="projeto", additional_directories=["docs"], attachments=["imagem.png"],
            allowed_block_types=["text"], developer_instructions=["sigiloso"],
        )
        cwd = (Path.cwd() / "projeto").resolve()
        self.assertEqual(request.additional_directories, (cwd / "docs",))
        self.assertEqual(request.attachments, (cwd / "imagem.png",))
        self.assertEqual(request.allowed_block_types, ("text",))
        self.assertNotIn("sigiloso", repr(request))
        inputs["itens"].clear()
        serialized = request.to_dict()
        self.assertEqual(ExecutionRequest(**json.loads(json.dumps(serialized))), request)
        serialized["inputs"]["itens"].clear()
        self.assertEqual(request.inputs["itens"][0]["valor"], "sigiloso")
        with self.assertRaises(FrozenInstanceError):
            request.work_id = "outro"

    def test_prompt_and_explicit_directory(self):
        request = ExecutionRequest(
            work_id="briefing", specialist_path=Path("pacote"), prompt="sigiloso",
            structured_output=False, timeout_seconds=1,
        )
        self.assertNotIn("sigiloso", repr(request))
        self.assertEqual(request.specialist_path, Path.cwd() / "pacote")
        self.assertEqual(ExecutionRequest(**request.to_dict()), request)

    def test_invalid_selection(self):
        options = {"work_id": "briefing", "specialist_id": "autor", "inputs": {}}
        for overrides in (
            {"specialist_id": None}, {"specialist_path": "pacote"}, {"specialist_id": ""},
            {"work_id": " "}, {"attachments": [None]}, {"allowed_block_types": "text"},
            {"working_directory": ""}, {"timeout_seconds": -1}, {"inputs": None, "prompt": " "},
        ):
            with self.subTest(overrides=overrides), self.assertRaises(ConfigurationError):
                ExecutionRequest(**(options | overrides))

    def test_requires_one_input_source_and_json_compatible_values(self):
        cycle = {}
        cycle["self"] = cycle
        for options in (
            {}, {"inputs": {}, "prompt": "também"}, {"inputs": []}, {"inputs": cycle},
            {"inputs": {"nested": [{1: "a"}]}}, {"inputs": {"name": {"set"}}},
            {"inputs": {"n": float("nan")}}, {"inputs": {"n": "\ud800"}},
        ):
            with self.subTest(options=options), self.assertRaises(InputValidationError):
                ExecutionRequest(work_id="briefing", specialist_id="autor", **options)


class ContinuationTests(unittest.TestCase):
    def setUp(self):
        self.pending = ExecutionContinuation(
            execution_id="execucao", call_id="turno", session_id="sessao",
            specialist_id="autor", specialist_version=1, specialist_directory=Path.cwd(),
            request=ExecutionRequest(work_id="briefing", specialist_id="autor", inputs={}),
            status="needs_creator", summary="sigiloso", message_to_creator="Onde salvar?",
            history=({"role": "user", "content": "sigiloso"},),
        )

    def test_persist_legacy_block_and_progress_records(self):
        message = {"version": 1, "blocks": [{"type": "text", "text": "Onde salvar?"}]}
        rich = replace(self.pending, message_to_creator=message)
        message["blocks"].clear()
        progress = replace(self.pending, status="continue", message_to_creator=None, session_id=None)
        for pending in (self.pending, rich, progress):
            with self.subTest(status=pending.status):
                snapshot = pending.to_dict()
                self.assertNotIn("sigiloso", repr(pending))
                self.assertEqual(snapshot["version"], 1)
                self.assertEqual(ExecutionContinuation.from_dict(json.loads(json.dumps(snapshot))), pending)
                snapshot["history"].clear()
                self.assertEqual(len(pending.history), 1)
        self.assertEqual(rich.message_to_creator["blocks"][0]["text"], "Onde salvar?")

    def test_invalid_pause(self):
        for changes in (
            {"status": "completed"}, {"status": "failed"}, {"status": "continue"},
            {"message_to_creator": None}, {"message_to_creator": " "}, {"message_to_creator": True},
            {"message_to_creator": {"blocks": [{"type": "text", "text": "Teste"}]}},
            {"message_to_creator": {"version": 1, "blocks": []}}, {"session_id": " "}, {"summary": ""},
            {"specialist_version": True}, {"specialist_version": 0}, {"history": ["texto"]},
            {"history": [{"n": float("nan")}]}, {"request": None}, {"specialist_directory": ""},
        ):
            with self.subTest(changes=changes), self.assertRaises(SessionError):
                replace(self.pending, **changes)

    def test_invalid_snapshot(self):
        record = self.pending.to_dict()
        for data in (
            None, {}, record | {"version": 2}, record | {"version": True},
            record | {"request": None}, record | {"extra": 1},
            record | {"request": record["request"] | {"specialist_id": ""}},
            record | {"request": record["request"] | {"inputs": None}},
        ):
            with self.subTest(data=data), self.assertRaises(SessionError):
                ExecutionContinuation.from_dict(data)
