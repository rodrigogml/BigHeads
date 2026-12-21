"""Valide as chamadas de análise e revisão no executor local, com o Codex simulado."""

import runpy
import unittest
from pathlib import Path
from unittest.mock import Mock, patch


PACKAGE = Path(__file__).resolve().parents[1]
run = runpy.run_path(str(PACKAGE.parents[2] / "scripts" / "call-specialist.py"))["run"]
SPECIFY = "tlf-sdd-3-specification-specify"
TARGET = {"feature_short_name": "exportar-pedidos", "spec_path": "docs-tlf/specs/exportar-pedidos/spec.md"}
REQUEST = {"feature_short_name": TARGET["feature_short_name"], "change_request": "Rever o escopo da exportação."}


def change(kind, before_ids, after_ids, before, after):
    return {"kind": kind, "location": "Functional Requirements", "before_ids": before_ids,
            "after_ids": after_ids, "before": before, "after": after}


PROPOSAL = {
    **TARGET, "base_sha256": "a" * 64, "revision": "2", "reason": "Exportar por unidade.",
    "changes": [
        change("modify", ["FR-001"], ["FR-001"], "Exportar todos os pedidos.", "Exportar os da unidade."),
        change("remove", ["FR-002"], [], "Permitir selecionar outra unidade.", ""),
        change("split", ["FR-003"], ["FR-006", "FR-007"], "Listar erros e totais.", "Listar erros. Somar totais."),
        change("merge", ["FR-004", "FR-005"], ["FR-008"], "Gerar CSV. Gerar PDF.", "Gerar CSV ou PDF."),
        change("add", [], ["FR-009"], "", "Identificar a unidade no arquivo."),
    ],
}
ITEM = {
    "change_refs": ["change_request"], "target": TARGET["spec_path"], "classification": "confirmed",
    "evidence": "FR-001 admite todas as unidades.", "follow_up": "revise",
    "owner": "SDD Specification Specify", "recommendation": "Restringir FR-001 à unidade.",
}
IMPACT = {
    "feature_short_name": TARGET["feature_short_name"], "change_state": "proposed",
    "impacts": [ITEM], "limitations": ["Backlog ausente."], "impact_report": "## Impacto em FR-001",
}


class ChangeImpactTest(unittest.TestCase):
    def setUp(self):
        self.codex = Mock()
        self.enterContext(patch.dict(run.__globals__, execute_codex=self.codex))

    def call(self, inputs, outputs, outcome="impact_analyzed", work="change-impact", specialist=PACKAGE.name):
        self.codex.return_value = {
            "result": {"status": "completed", "outcome": outcome, "outputs": outputs}, "summary": outcome,
        }
        request = {"specialist_id": specialist, "work_id": work, "inputs": {"project_root": ".", **inputs}}
        return run(request, {}, {})["result"]["outputs"]

    def test_both_revision_results_feed_impact_directly(self):
        preview = self.call(REQUEST, PROPOSAL, "revision_proposed", "specification-revise", SPECIFY)
        applied = self.call({"mode": "apply", "proposal": preview}, PROPOSAL,
                            "spec_revised", "specification-revise", SPECIFY)
        for proposal, state in ((preview, "proposed"), (applied, "applied")):
            with self.subTest(state=state):
                item = {**ITEM, "change_refs": [f"changes[{i}]" for i in range(5)]}
                if state == "applied":
                    item.update(evidence="Revisão 2 integrada.", follow_up="none", owner=None, recommendation=None)
                expected = {**IMPACT, "change_state": state, "impacts": [item]}
                self.assertEqual(self.call({"proposal": proposal}, expected), expected)

    def test_text_without_backlog_and_resumption_by_path(self):
        self.assertEqual(self.call(REQUEST, IMPACT), IMPACT)
        resumed = {"spec_path": TARGET["spec_path"], "change_request": REQUEST["change_request"],
                   "message_to_creator": "Qual escopo?", "creator_response": "A própria unidade."}
        self.assertEqual(self.call(resumed, IMPACT), IMPACT)

    def test_uncertainty_is_distinct_from_an_unaffected_item(self):
        for state, classification, evidence in (
            ("diverged", "potential", "A regra mudou parcialmente. A consolidação pode consumir a exportação."),
            ("undetermined", "undetermined", "A versão anterior do cenário de aceite está indisponível."),
        ):
            with self.subTest(state=state):
                check = {**ITEM, "classification": classification, "evidence": evidence,
                         "follow_up": "verify", "recommendation": "Conferir o cenário com o responsável."}
                keep = {**ITEM, "target": "FR-010", "classification": "no_impact",
                        "evidence": "O idioma dos cabeçalhos independe da unidade.",
                        "follow_up": "none", "owner": None, "recommendation": None}
                expected = {**IMPACT, "change_state": state, "impacts": [check, keep]}
                self.assertEqual(self.call(REQUEST, expected), expected)

    def test_incomplete_or_mixed_inputs_stop_before_execution(self):
        for inputs in (
            {}, {"change_request": "Rever pedidos."}, {**REQUEST, "change_request": " "},
            {**REQUEST, "creator_response": "Sim"}, {**REQUEST, "message_to_creator": "Qual unidade?"},
            {"proposal": TARGET}, {**REQUEST, "proposal": PROPOSAL},
            {"proposal": {**PROPOSAL, "changes": []}}, {"proposal": {**PROPOSAL, "base_sha256": "abc"}},
            {"proposal": {**PROPOSAL, "changes": [{**PROPOSAL["changes"][0], "kind": "split"}]}},
        ):
            with self.subTest(inputs=inputs), self.assertRaisesRegex(ValueError, "Entrada inválida"):
                self.call(inputs, IMPACT)
        self.codex.assert_not_called()

    def test_impact_requires_evidence_and_traceability(self):
        for override in (
            {"evidence": ""}, {"classification": "high"}, {"change_refs": ["FR-001"]},
            {"owner": None}, {"recommendation": None}, {"follow_up": "none"},
        ):
            with self.subTest(override=override), self.assertRaisesRegex(ValueError, "Saída inválida"):
                self.call(REQUEST, {**IMPACT, "impacts": [{**ITEM, **override}]})

    def test_full_audit_and_impact_outcomes_are_not_interchangeable(self):
        audit = {
            "feature_short_name": TARGET["feature_short_name"], "analysis_report": "Sem achados.",
            "finding_counts": dict(critical=0, high=0, medium=0, low=0, reported=0, overflow=0),
            "coverage": dict(requirement_count=1, covered_requirement_count=1, requirement_coverage_percent=100,
                             task_count=1, unmapped_task_count=0, applicable_surface_count=None,
                             covered_surface_count=None, applicable_interaction_count=None, covered_interaction_count=None),
        }
        self.assertEqual(self.call(TARGET, audit, "analysis_completed", "implementation-analyze"), audit)
        with self.assertRaisesRegex(ValueError, "Outcome"):
            self.call(REQUEST, audit, "analysis_completed")
        with self.assertRaisesRegex(ValueError, "Outcome"):
            self.call(TARGET, IMPACT, work="implementation-analyze")


if __name__ == "__main__":
    unittest.main()
