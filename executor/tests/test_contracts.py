"""Contratos legados e seleção de blocos por chamada, sem executar especialistas."""

import json
import unittest
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy

from bigheads.contracts import (
    effective_schema, freeze, loads_json, thaw, validate_inputs, validate_output,
)
from bigheads.errors import ConfigurationError, InputValidationError, OutputValidationError


def closed(**properties):
    return {
        "type": "object",
        "properties": properties,
        "required": list(properties),
        "additionalProperties": False,
    }


def contract():
    alternatives = [
        closed(type={"const": "text"}, text={"type": "string"}),
        closed(type={"enum": ["markdown"]}, markdown={"type": "string"}),
        closed(type={"const": "question"}, question={"type": "string"}),
        closed(type={"const": "table"}, rows={"type": "array"}),
        closed(type={"const": "html"}, html={"type": "string"}),
    ]
    message = closed(
        version={"const": 1},
        blocks={
            "type": "array",
            "minItems": 1,
            "maxItems": 3,
            "items": {"anyOf": alternatives},
        },
    )
    message["description"] = "Use text, markdown, question, table ou html."
    return closed(
        result={"anyOf": [
            closed(status={"const": "continue"}),
            closed(status={"enum": ["needs_creator"]}, message_to_creator=message),
            closed(status={"const": "completed"}, outcome={"type": "string"}, outputs={"type": "object"}),
            closed(status={"const": "failed"}, reason={"type": "string"}),
        ]},
        summary={"type": "string"},
    )


def creator_fields(schema):
    return schema["properties"]["result"]["anyOf"][1]["properties"]


def pause(*blocks):
    return {"status": "needs_creator", "message_to_creator": {"version": 1, "blocks": list(blocks)}}


def response(result):
    return {"result": result, "summary": "Etapa da entrevista."}


def validate(schema, result):
    return validate_output(schema, json.dumps(response(result)), ("saved",), ("path",))


TEXT = {"type": "text", "text": "Qual o espaçamento?"}
QUESTION = {"type": "question", "question": "Compacto ou confortável?"}
CHANNEL = ("table", "question", "markdown", "text")


class JsonTests(unittest.TestCase):
    def test_utf8_bom_and_immutable_copy(self):
        raw = '\ufeff{"espaço":[null, 0, false, {"valor":"ação"}]}'
        source = loads_json(raw.encode())
        self.assertEqual(source, loads_json(raw))
        frozen = freeze(source)
        source["espaço"].clear()
        with self.assertRaises(TypeError):
            frozen["espaço"][3]["valor"] = None
        with self.assertRaises(TypeError):
            frozen["espaço"][1] = 2
        mutable = thaw(frozen)
        mutable["espaço"][3]["valor"] = "mudou"
        self.assertEqual(thaw(frozen), loads_json(raw))

    def test_malformed_documents(self):
        for raw in (
            None, b"\xff", "[] {}", '[{"x":0,"\\u0078":1}]', "NaN", "-Infinity",
            "1e400", '"\\ud800"', "[" * 10000 + "]" * 10000, b"\xef\xbb\xbf\xef\xbb\xbf{}",
        ):
            with self.subTest(raw=str(raw)[:25]), self.assertRaises(ValueError):
                loads_json(raw)

    def test_input_validation(self):
        schema = closed(name={"type": "string"})
        validate_inputs(schema, freeze({"name": "Calculadora"}))
        for value in (None, [], {}, {"name": {"sigiloso"}}, {"name": float("nan")}, {"name": ["sigiloso"]}):
            with self.subTest(value=value), self.assertRaises(InputValidationError) as caught:
                validate_inputs(schema, value)
            self.assertNotIn("sigiloso", str(caught.exception))

    def test_unresolvable_reference_is_local_error(self):
        with self.assertRaises(InputValidationError):
            validate_inputs({"$ref": "#/$defs/missing"}, {})


class SelectionTests(unittest.TestCase):
    def test_legacy_and_no_pause(self):
        legacy = contract()
        creator_fields(legacy)["message_to_creator"] = {"type": "string"}
        original = deepcopy(legacy)
        selected, kinds = effective_schema(legacy, (), None)
        self.assertEqual((selected, kinds), (original, ()))
        request = {"status": "needs_creator", "message_to_creator": "  Continuar?  "}
        self.assertEqual(validate(selected, request), response(request))
        selected["properties"].clear()
        self.assertEqual(legacy, original)

        no_pause = deepcopy(legacy)
        no_pause["properties"]["result"]["anyOf"].pop(1)
        self.assertEqual(len(no_pause["properties"]["result"]["anyOf"]), 3)
        self.assertEqual(effective_schema(no_pause, (), ()), (no_pause, ()))
        with self.assertRaises(OutputValidationError):
            validate(no_pause, request)

    def test_parallel_channels_and_resume(self):
        published = contract()
        original = deepcopy(published)
        previous = pause(TEXT, QUESTION)
        resume = closed(message_to_creator=creator_fields(published)["message_to_creator"])
        with ThreadPoolExecutor(max_workers=2) as pool:
            wide = pool.submit(effective_schema, published, CHANNEL, None)
            narrow = pool.submit(effective_schema, published, CHANNEL, ("text", "html", "new"))
        chat, kinds = wide.result()
        self.assertEqual(kinds, ("text", "markdown", "question", "table"))
        self.assertEqual(validate(chat, previous), response(previous))
        text, kinds = narrow.result()
        self.assertEqual(kinds, ("text",))
        self.assertNotIn("html", json.dumps(text))
        self.assertEqual(validate(text, pause(TEXT)), response(pause(TEXT)))
        for rejected in (previous, pause(), pause(TEXT, TEXT, TEXT, TEXT)):
            with self.assertRaises(OutputValidationError):
                validate(text, rejected)
        validate_inputs(resume, {"message_to_creator": previous["message_to_creator"]})
        self.assertEqual(published, original)
        self.assertEqual(effective_schema(published, CHANNEL + ("html", "new"), None)[0], original)

    def test_local_references_leave_shared_definitions_intact(self):
        schema = contract()
        fields = creator_fields(schema)
        message = fields.pop("message_to_creator")
        items = message["properties"]["blocks"]["items"]
        schema["$defs"] = {"msg/1": message, "choices": items, "text": items["anyOf"][0]}
        items["anyOf"][0] = {"$ref": "#/$defs/text"}
        message["properties"]["blocks"]["items"] = {"$ref": "#/$defs/choices"}
        fields["message_to_creator"] = {"$ref": "#/$defs/msg~11"}
        completed = schema["properties"]["result"]["anyOf"][2]
        completed["properties"]["outputs"] = closed(path={"$ref": "#/$defs/msg~11"})
        text, kinds = effective_schema(freeze(schema), ("text",), None)
        self.assertEqual(kinds, ("text",))
        self.assertEqual(text["$defs"], schema["$defs"])
        validate(text, pause(TEXT))
        with self.assertRaises(OutputValidationError):
            validate(text, pause(QUESTION))
        validate(text, {"status": "completed", "outcome": "saved",
                        "outputs": {"path": pause(QUESTION)["message_to_creator"]}})

    def test_no_implicit_fallback(self):
        for supported, allowed in (
            ((), None), (CHANNEL, ()), (CHANNEL, ("html",)), (("future",), None),
            ("text", None), (CHANNEL, (" ",)), (CHANNEL, (1,)),
        ):
            with self.subTest(supported=supported, allowed=allowed), self.assertRaises(ConfigurationError):
                effective_schema(contract(), supported, allowed)

    def test_incompatible_schema(self):
        with self.assertRaises(ConfigurationError):
            effective_schema({}, CHANNEL, None)
        for ref in ({"$ref": "#/missing"}, {"$ref": "#/$defs/message", "type": "string"},
                    {"$ref": "https://example.invalid/schema"}, {"$ref": "#/$defs/cycle"}):
            schema = contract()
            fields = creator_fields(schema)
            schema["$defs"] = {"message": fields["message_to_creator"], "cycle": {"$ref": "#/$defs/cycle"}}
            fields["message_to_creator"] = ref
            with self.subTest(ref=ref), self.assertRaises(ConfigurationError):
                effective_schema(schema, CHANNEL, None)

    def test_ambiguous_alternatives(self):
        schema = contract()
        variants = schema["properties"]["result"]["anyOf"]
        alternatives = creator_fields(schema)["message_to_creator"]["properties"]["blocks"]["items"]["anyOf"]
        alternatives.append(deepcopy(alternatives[0]))
        with self.assertRaises(ConfigurationError):
            effective_schema(schema, CHANNEL, None)
        alternatives[-1]["properties"]["type"] = {"enum": ["text", "other"]}
        with self.assertRaises(ConfigurationError):
            effective_schema(schema, CHANNEL, None)
        variants[:] = [variants[1], deepcopy(variants[1])]
        with self.assertRaises(ConfigurationError):
            effective_schema(schema, CHANNEL, None)


class OutputTests(unittest.TestCase):
    def test_noninteractive_states(self):
        selected, _ = effective_schema(contract(), ("text",), None)
        for result in (
            {"status": "continue"},
            {"status": "failed", "reason": "Falta o arquivo."},
            {"status": "completed", "outcome": "saved", "outputs": {"path": "docs/briefing.md"}},
        ):
            self.assertEqual(validate(selected, result), response(result))

    def test_invalid_work_responses(self):
        for result in (
            {"status": "completed", "outcome": "other", "outputs": {}},
            {"status": "completed", "outcome": "saved", "outputs": {"other": "sigiloso"}},
            {"status": "needs_creator"}, {"status": "failed", "reason": " "},
            {"status": "continue", "extra": "sigiloso"},
        ):
            with self.subTest(result=result), self.assertRaises(OutputValidationError) as caught:
                validate(contract(), result)
            self.assertNotIn("sigiloso", str(caught.exception))

    def test_protocol_checks_with_permissive_schema(self):
        for raw in (
            b"\xff", "[]", '{"result":{},"summary":" "}', '{"result":{},"summary":"oi","extra":0}',
            json.dumps(response({"status": "unknown"})),
            json.dumps(response({"status": "continue", "outcome": "saved"})),
            json.dumps(response({"status": "needs_creator", "message_to_creator": {"blocks": [TEXT]}})),
            json.dumps(response({"status": "needs_creator", "message_to_creator": " "})),
            json.dumps(response(pause())),
        ):
            with self.subTest(raw=raw), self.assertRaises(OutputValidationError):
                validate_output({}, raw, (), ())
