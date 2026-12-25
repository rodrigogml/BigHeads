"""Entrevista com o contrato publicado do Discovery e um transporte determinístico."""

import json
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path
from threading import Event
from unittest.mock import patch

from bigheads import (
    BackendResult, BigHeadsExecutor, ConfigurationError, ExecutionCancelledError,
    ExecutionContinuation, ExecutionError, ExecutionRequest, ExecutorConfig,
    InputValidationError, OutputValidationError, SessionError, SessionMismatchError,
    SessionNotFoundError,
)


CATALOG = Path(__file__).resolve().parents[2] / "catalog"
DISCOVERY = "tlf-sdd-1-discovery-briefing"
INPUTS = {"project_root": ".", "request": "Calculadora financeira para desktop e console."}
QUESTION = "As duas versões devem funcionar sem conexão?"
ANSWER = "Sim, ambas devem funcionar offline."


def reply(status, **details):
    data = {"result": {"status": status, **details}, "summary": "Etapa da entrevista."}
    return json.dumps(data, ensure_ascii=False)


PAUSE = reply("needs_creator", message_to_creator=QUESTION)
SAVED = reply("completed", outcome="briefing_saved", outputs={
    "briefing_path": "docs-tlf/discovery/20261225-briefing.md",
    "dimensions_covered": 8, "open_item_count": 0, "curation_file_created": False,
})


class Interview:
    def __init__(self):
        self.calls = []
        self.responses = []

    def run(self, call, config, *, on_event, cancel_event):
        self.calls.append(call)
        response = self.responses.pop(0)
        if isinstance(response, BackendResult):
            return response
        return BackendResult(response, session_id="original", usage={"input_tokens": 9})


class ExecutorTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent)
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name)
        self.backend = Interview()
        self.config = ExecutorConfig(
            catalog_paths=(CATALOG,), temporary_directory=self.project,
            model="modelo", reasoning_effort="low", developer_instructions=("Responda em português.",),
            environment={"CHAVE": "segredo"}, supported_block_types=("text", "question"),
        )
        self.executor = BigHeadsExecutor(self.config, backend=self.backend)
        self.request = ExecutionRequest(
            specialist_id=DISCOVERY, work_id="discovery-briefing",
            inputs=INPUTS, working_directory=self.project,
        )

    def test_preparation_is_private_reproducible_and_independent_of_cli(self):
        request = replace(self.request, model="outro", reasoning_effort="high", timeout_seconds=23,
                          developer_instructions=("Uma pergunta por vez.",))
        call = self.executor.prepare(request)
        self.assertIs(self.executor.config, self.config)
        self.assertEqual((call.model, call.reasoning_effort, call.timeout_seconds), ("outro", "high", 23))
        self.assertEqual(json.loads(call.prompt), INPUTS)
        self.assertEqual(call.allowed_block_types, ())
        self.assertIn("Responda em português.", call.developer_instructions)
        self.assertIn("Uma pergunta por vez.", call.developer_instructions)
        self.assertIn("discovery-briefing.md", call.developer_instructions)
        self.assertNotIn(INPUTS["request"], call.developer_instructions)
        self.assertNotIn("segredo", repr(call) + repr(self.config))
        self.assertEqual(list(self.project.iterdir()), [])
        self.assertEqual(self.backend.calls, [])

        call.input_schema.clear()
        call.output_schema.clear()
        self.assertEqual(call.input_schema["required"], ["project_root"])
        self.assertEqual(call.validate(SAVED.encode()), json.loads(SAVED))
        with self.assertRaises(OutputValidationError):
            call.validate('{"result":{"status":"completed"},"summary":"X"}')
        with patch.object(self.executor.catalog, "get_specialist", side_effect=AssertionError):
            self.backend.responses.append(SAVED)
            result = self.executor.execute(call)
        self.assertEqual(result.call_id, call.call_id)

    def test_explicit_package_and_four_combinations(self):
        directory = self.executor.catalog.get_specialist(DISCOVERY).directory
        group = BigHeadsExecutor(ExecutorConfig(catalog_paths=(directory.parent,)))
        self.assertEqual(group.prepare(self.request).specialist_directory, directory)
        for use_prompt in (True, False):
            for structured in (True, False):
                with self.subTest(use_prompt=use_prompt, structured=structured):
                    request = replace(
                        self.request, specialist_id=None, specialist_path=directory,
                        inputs=None if use_prompt else INPUTS, prompt="Vamos começar?" if use_prompt else None,
                        structured_output=structured,
                    )
                    executor = BigHeadsExecutor(ExecutorConfig(structured_output=not structured), backend=self.backend)
                    call = executor.prepare(request)
                    self.assertEqual(call.output_schema is not None, structured)
                    self.assertEqual(call.prompt if use_prompt else json.loads(call.prompt),
                                     request.prompt if use_prompt else INPUTS)
                    self.backend.responses.append(PAUSE)
                    result = executor.execute(call)
                    if structured:
                        self.assertEqual(result.status, "needs_creator")
                    else:
                        self.assertEqual(result.response, PAUSE)
                        self.assertIsNone(result.status)
                        self.assertIsNone(result.summary)
                        self.assertIsNone(result.continuation)
                        self.assertEqual(call.validate("Olá".encode()), "Olá")
                        for invalid in (b"\xff", " ", None):
                            with self.assertRaises(OutputValidationError):
                                call.validate(invalid)

    def test_interview_resume_then_continue_and_complete(self):
        self.backend.responses.extend([PAUSE, reply("continue"), SAVED])
        events = []
        first = self.executor.execute(self.request, on_event=events.append)
        self.assertEqual(first.status, "needs_creator")
        self.assertEqual(first.message_to_creator, QUESTION)
        self.assertEqual(first.raw_response, PAUSE)
        self.assertEqual(first.summary, "Etapa da entrevista.")
        self.assertEqual(first.model, "modelo")
        self.assertEqual(first.reasoning_effort, "low")
        self.assertEqual(first.usage, {"input_tokens": 9})
        self.assertEqual(first.exit_code, 0)
        self.assertGreaterEqual(first.finished_at, first.started_at)
        self.assertGreaterEqual(first.duration_seconds, 0)
        self.assertEqual([e.type for e in events], ["call.prepared", "call.completed"])
        serialized = json.dumps(first.continuation.to_dict())
        self.assertNotIn("segredo", serialized)
        restored = ExecutionContinuation.from_dict(json.loads(serialized))
        for answer in (None, "  ", 1, "\0", "\ud800"):
            with self.assertRaises(InputValidationError):
                self.executor.resume(restored, creator_response=answer)
        with self.assertRaises(ConfigurationError):
            self.executor.prepare_resume(restored, creator_response=ANSWER, reconstruct="false")
        second = self.executor.resume(restored, creator_response=ANSWER)
        self.assertEqual(self.backend.calls[1].prompt, ANSWER)
        self.assertEqual(self.backend.calls[1].session_id, "original")
        self.assertEqual(self.backend.calls[1].history, ())
        self.assertEqual(first.execution_id, second.execution_id)
        self.assertNotEqual(first.call_id, second.call_id)
        self.assertEqual(second.status, "continue")
        with self.assertRaises(InputValidationError):
            self.executor.resume(second.continuation, creator_response=ANSWER)
        third = self.executor.resume(second.continuation)
        self.assertEqual(len(self.backend.calls), 3)
        self.assertEqual(third.execution_id, first.execution_id)
        self.assertEqual(third.status, "completed")
        self.assertEqual(third.outcome, "briefing_saved")
        self.assertEqual(third.outputs["dimensions_covered"], 8)
        self.assertIsNone(third.continuation)
        with self.assertRaises(SessionError):
            self.executor.resume(third.continuation)

    def test_reconstruction_uses_original_inputs_pairs_and_attachments(self):
        image = self.project / "menu.png"
        image.touch()
        previous = self.project / "início.png"
        previous.touch()
        self.backend.responses.extend([
            PAUSE, reply("needs_creator", message_to_creator="Aprova?"),
            BackendResult(reply("continue"), session_id="nova"),
        ])
        first = self.executor.execute(replace(self.request, attachments=(previous.name,)))
        second = self.executor.resume(first.continuation, creator_response=ANSWER, attachments=(image.name,))
        self.assertEqual(self.backend.calls[-1].attachments, (image,))
        lost = replace(second.continuation, session_id=None)
        with self.assertRaises(SessionNotFoundError):
            self.executor.resume(lost, creator_response="Aprovo.")
        self.assertEqual(len(self.backend.calls), 2)
        third = self.executor.resume(lost, creator_response="Aprovo.", reconstruct=True)
        self.assertEqual(third.session_id, "nova")
        recovery = self.backend.calls[-1]
        self.assertIsNone(recovery.session_id)
        self.assertEqual(recovery.attachments, (previous, image))
        self.assertEqual(json.loads(recovery.prompt), INPUTS | {
            "message_to_creator": "Aprova?", "creator_response": "Aprovo.",
        })
        self.assertEqual(recovery.history[0]["creator_response"], ANSWER)
        call = self.executor.prepare_resume(third.continuation, reconstruct=True)
        self.assertEqual(json.loads(call.prompt), INPUTS)
        self.assertEqual(call.history[-1]["status"], "continue")
        self.assertEqual(call.history[-2]["creator_response"], "Aprovo.")

    def test_reconstruction_of_unstructured_prompt(self):
        self.backend.responses.append(PAUSE)
        first = self.executor.execute(replace(self.request, inputs=None, prompt="Minha calculadora"))
        call = self.executor.prepare_resume(first.continuation, creator_response=ANSWER, reconstruct=True)
        for text in ("Minha calculadora", QUESTION, ANSWER):
            self.assertIn(text, call.prompt)

    def test_legacy_work_can_pause_without_supporting_reconstruction(self):
        request = replace(self.request, specialist_id="tlf-sdd-10-implementation-execute-task",
                          work_id="implementation-execute-task", inputs={"project_root": ".", "task_id": "1.2"})
        self.backend.responses.append(PAUSE)
        state = self.executor.execute(request).continuation
        self.assertEqual(self.executor.prepare_resume(state, creator_response=ANSWER).prompt, ANSWER)
        with self.assertRaises(InputValidationError):
            self.executor.prepare_resume(state, creator_response=ANSWER, reconstruct=True)

    def test_channel_may_narrow_future_blocks_without_losing_prior_questions(self):
        package = self.executor.catalog.get_specialist(DISCOVERY)
        blocks = [
            {"type": "object", "properties": {"type": {"const": kind}, "body": {"type": "string"}},
             "required": ["type", "body"], "additionalProperties": False}
            for kind in ("text", "question", "html")
        ]
        message = {
            "type": "object", "additionalProperties": False, "required": ["version", "blocks"],
            "properties": {"version": {"const": 1}, "blocks": {"type": "array", "items": {"anyOf": blocks}}},
        }
        variants = package.output_schema["properties"]["result"]["anyOf"]
        for variant in variants:
            if "message_to_creator" in variant["properties"]:
                variant["properties"]["message_to_creator"] = message
        package.get_work(self.request.work_id).input_schema["properties"]["message_to_creator"] = message
        question = {"version": 1, "blocks": [{"type": "question", "body": QUESTION}]}
        self.backend.responses.append(reply("needs_creator", message_to_creator=question))
        with patch.object(self.executor.catalog, "get_specialist", return_value=package):
            first = self.executor.execute(self.request)
            self.assertEqual(self.backend.calls[0].allowed_block_types, ("text", "question"))
            first.message_to_creator["blocks"].clear()
            call = self.executor.prepare_resume(first.continuation, creator_response=ANSWER, reconstruct=True,
                                                allowed_block_types=("text", "html"))
            self.assertEqual(call.allowed_block_types, ("text",))
            self.assertEqual(json.loads(call.prompt)["message_to_creator"]["blocks"][0]["type"], "question")
            with self.assertRaises(OutputValidationError):
                call.validate(first.raw_response)
            self.assertEqual(len(blocks), 3)
            with self.assertRaises(ConfigurationError):
                self.executor.prepare(replace(self.request, allowed_block_types=("html",)))

    def test_invalid_preparation_and_legacy_import(self):
        with self.assertRaises(ConfigurationError):
            BigHeadsExecutor(None)
        with self.assertRaises(ConfigurationError):
            self.executor.prepare(None)
        with self.assertRaises(ConfigurationError):
            BigHeadsExecutor(self.config).execute(self.executor.prepare(self.request))
        for options in (
            {"additional_directories": ("ausente",)}, {"attachments": ("ausente",)},
            {"structured_output": False, "allowed_block_types": ("text",)},
        ):
            with self.subTest(options=options), self.assertRaises(ConfigurationError):
                self.executor.prepare(replace(self.request, **options))
        with self.assertRaises(InputValidationError):
            self.executor.execute(replace(self.request, inputs={}))
        pair = {"message_to_creator": QUESTION, "creator_response": ANSWER}
        recovered = replace(self.request, inputs=INPUTS | pair)
        with self.assertRaises(InputValidationError):
            self.executor.prepare(recovered)
        with self.assertRaises(ConfigurationError):
            self.executor.prepare(recovered, recovery=1)
        call = self.executor.prepare(recovered, recovery=True)
        self.assertEqual(json.loads(call.prompt), INPUTS | pair)
        self.assertEqual(call.request.inputs, INPUTS)
        self.assertEqual(self.backend.calls, [])

    def test_domain_failure_and_transport_errors(self):
        events = []
        self.backend.responses.extend([
            reply("failed", reason="Sem autorização."), BackendResult("", exit_code=1),
            "não é JSON", PAUSE, BackendResult(SAVED, session_id="outra"),
        ])
        result = self.executor.execute(self.request, on_event=events.append)
        self.assertEqual(result.reason, "Sem autorização.")
        self.assertIsNone(result.continuation)
        self.assertEqual(events[-1].type, "call.completed")
        for failure in (ExecutionError, OutputValidationError):
            with self.assertRaises(failure):
                self.executor.execute(self.request, on_event=events.append)
            self.assertEqual(events[-1].type, "call.failed")
        state = self.executor.execute(self.request).continuation
        with self.assertRaises(SessionMismatchError):
            self.executor.resume(replace(state, specialist_version=2), creator_response=ANSWER)
        with self.assertRaises(SessionMismatchError):
            self.executor.resume(state, creator_response=ANSWER)
        cancel = Event()
        cancel.set()
        with self.assertRaises(ExecutionCancelledError):
            self.executor.execute(self.request, cancel_event=cancel)
        self.assertEqual(len(self.backend.calls), 5)
