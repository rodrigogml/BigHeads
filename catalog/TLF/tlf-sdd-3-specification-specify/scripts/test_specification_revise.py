"""Valide os contratos do Specify pelo executor local, sem iniciar o Codex."""

import runpy
import unittest
from pathlib import Path
from unittest.mock import Mock, patch


PACKAGE = Path(__file__).resolve().parents[1]
run = runpy.run_path(str(PACKAGE.parents[2] / "scripts" / "call-specialist.py"))["run"]
CREATE = "specification-specify"
REVISE = "specification-revise"
TARGET = {"feature_short_name": "exportar-pedidos", "spec_path": "docs-tlf/specs/exportar-pedidos/spec.md"}
CREATE_INPUT = {"project_root": ".", "feature_description": "Exportar pedidos."}
PREVIEW = {"project_root": ".", "feature_short_name": TARGET["feature_short_name"],
           "change_request": "Limitar a exportação à unidade."}
CHANGE = {"kind": "modify", "location": "Functional Requirements",
          "before_ids": ["FR-002"], "after_ids": ["FR-002"],
          "before": "Exportar pedidos.", "after": "Exportar pedidos da própria unidade."}
PROPOSAL = {**TARGET, "base_sha256": "a" * 64, "revision": "2",
            "reason": "Escopo por unidade.", "changes": [CHANGE]}
APPLY = {"project_root": ".", "mode": "apply", "proposal": PROPOSAL}


class SpecificationReviseTest(unittest.TestCase):
    def setUp(self):
        self.codex = Mock()
        self.enterContext(patch.dict(run.__globals__, execute_codex=self.codex))

    def call(self, work, inputs, outcome, outputs):
        self.codex.return_value = {
            "result": {"status": "completed", "outcome": outcome, "outputs": outputs},
            "summary": outcome,
        }
        request = {"specialist_id": PACKAGE.name, "work_id": work, "inputs": inputs}
        return run(request, {}, {})["result"]["outputs"]

    def test_preview_outputs_feed_apply_without_conversion(self):
        proposal = self.call(REVISE, PREVIEW, "revision_proposed", PROPOSAL)
        applied = self.call(REVISE, {**APPLY, "proposal": proposal}, "spec_revised", proposal)
        self.assertEqual(applied, PROPOSAL)
        self.assertEqual(self.call(REVISE, APPLY, "spec_unchanged", TARGET), TARGET)

    def test_change_kinds_keep_origin_and_successor_ids(self):
        for change in (
            {**CHANGE, "kind": "add", "before": "", "before_ids": []},
            {**CHANGE, "kind": "remove", "after": "", "after_ids": []},
            {**CHANGE, "kind": "split", "after_ids": ["FR-003", "FR-004"],
             "after": "Exportar pedidos da unidade. Excluir pedidos cancelados da exportação."},
            {**CHANGE, "kind": "merge", "before_ids": ["FR-003", "FR-004"],
             "before": "Exportar pedidos. Restringir a consulta à própria unidade."},
        ):
            with self.subTest(kind=change["kind"]):
                outputs = {**PROPOSAL, "changes": [change]}
                proposal = self.call(REVISE, PREVIEW, "revision_proposed", outputs)
                self.assertEqual(self.call(REVISE, {**APPLY, "proposal": proposal}, "spec_revised", proposal), outputs)

    def test_invalid_changes_are_rejected_in_both_directions(self):
        for kind in ("add", "remove", "split", "merge"):
            with self.subTest(kind=kind):
                invalid = {**PROPOSAL, "changes": [{**CHANGE, "kind": kind}]}
                with self.assertRaisesRegex(ValueError, "Saída inválida"):
                    self.call(REVISE, PREVIEW, "revision_proposed", invalid)
                with self.assertRaisesRegex(ValueError, "Entrada inválida"):
                    self.call(REVISE, {**APPLY, "proposal": invalid}, "spec_revised", invalid)

    def test_preview_by_path_with_resumed_decision(self):
        inputs = {"project_root": ".", "mode": "preview", "spec_path": TARGET["spec_path"],
                  "change_request": PREVIEW["change_request"], "message_to_creator": "Qual unidade?",
                  "creator_response": "A própria."}
        self.assertEqual(self.call(REVISE, inputs, "revision_proposed", PROPOSAL), PROPOSAL)

    def test_invalid_requests_stop_before_execution(self):
        for inputs in (
            {"project_root": ".", "change_request": PREVIEW["change_request"]},
            {**PREVIEW, "change_request": " "}, {**PREVIEW, "mode": "write"},
            {**PREVIEW, "mode": "apply"}, {**PREVIEW, "creator_response": "Sim"},
            {**APPLY, "mode": "preview"}, {**APPLY, "spec_path": TARGET["spec_path"]},
            {**APPLY, "proposal": {**PROPOSAL, "base_sha256": "abc"}},
            {**APPLY, "proposal": {**PROPOSAL, "changes": []}},
            {**APPLY, "proposal": {**PROPOSAL, "changes": [{**CHANGE, "kind": "add"}]}},
            {**APPLY, "proposal": {**PROPOSAL, "changes": [{**CHANGE, "kind": "remove"}]}},
        ):
            with self.subTest(inputs=inputs), self.assertRaises(ValueError):
                self.call(REVISE, inputs, "spec_unchanged", TARGET)
        self.codex.assert_not_called()

    def test_incomplete_proposal_is_not_a_valid_response(self):
        with self.assertRaises(ValueError):
            self.call(REVISE, PREVIEW, "revision_proposed", TARGET)
        self.codex.assert_called_once()

    def test_creation_and_duplicate_detection_still_work(self):
        created = {**TARGET, "user_story_count": 1, "functional_requirement_count": 2,
                   "pending_clarification_count": 0, "curation_file_created": True}
        self.assertEqual(self.call(CREATE, CREATE_INPUT, "spec_created", created), created)
        self.assertEqual(self.call(CREATE, CREATE_INPUT, "spec_already_exists", TARGET), TARGET)

    def test_same_output_fields_do_not_make_outcomes_interchangeable(self):
        with self.assertRaises(ValueError):
            self.call(CREATE, CREATE_INPUT, "spec_unchanged", TARGET)
        with self.assertRaises(ValueError):
            self.call(REVISE, PREVIEW, "spec_already_exists", TARGET)


if __name__ == "__main__":
    unittest.main()
