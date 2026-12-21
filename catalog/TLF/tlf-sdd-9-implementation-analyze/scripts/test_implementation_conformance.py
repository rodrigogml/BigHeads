"""Valide o contrato da auditoria de conformidade pelo executor, com o Codex simulado."""

import runpy
import unittest
from pathlib import Path
from unittest.mock import Mock, patch


PACKAGE = Path(__file__).resolve().parents[1]
run = runpy.run_path(str(PACKAGE.parents[2] / "scripts" / "call-specialist.py"))["run"]
FEATURE = "registrar-pedidos"
SPEC = f"docs-tlf/specs/{FEATURE}/spec.md"
REQUEST = {"project_root": ".", "request": "Confira o limite de itens em todos os canais de registro."}
CHECK = {
    "id": "CONF-001", "criterion": "Limite de itens por pedido", "sources": [f"{SPEC} §FR-002"],
    "target": "src/importacao.py#validar", "expected": "Aceitar até 50 itens, inclusive.",
    "observed": "A importação recusa 50 itens.", "evidence": "src/importacao.py linha 18 rejeita quantidade >= 50.",
    "classification": "nonconforming", "severity": "high", "impact": "Lotes válidos são recusados.",
    "recommendation": "Revisar o limite da importação.", "verification": "Aceitar 50 itens e recusar 51.",
    "owner": "SDD Implementation Bugfix",
}
REPORT = {
    "scope": "Limite por pedido", "assessed_version": "2.0", "checks": [CHECK], "limitations": [],
    "conformance_report": "## Conformidade\n\nCONF-001 — A importação recusa pedidos com 50 itens.",
}


class ImplementationConformanceTest(unittest.TestCase):
    def setUp(self):
        self.codex = Mock()
        self.enterContext(patch.dict(run.__globals__, execute_codex=self.codex))

    def call(self, inputs, outputs, work="implementation-conformance", outcome="conformance_assessed"):
        self.codex.return_value = {
            "result": {"status": "completed", "outcome": outcome, "outputs": outputs}, "summary": outcome,
        }
        request = {"specialist_id": PACKAGE.name, "work_id": work, "inputs": inputs}
        return run(request, {}, {})["result"]["outputs"]

    def test_scope_by_rule_feature_or_path_without_backlog(self):
        for inputs in (
            REQUEST, {"project_root": ".", "feature_short_name": FEATURE}, {"project_root": ".", "spec_path": SPEC},
            {**REQUEST, "target_version": "2.0", "source_paths": [SPEC, "src/importacao.py"],
             "message_to_creator": "Qual entrega?", "creator_response": "A versão 2.0."},
        ):
            with self.subTest(inputs=inputs):
                self.assertEqual(self.call(inputs, REPORT), REPORT)

    def test_incomplete_inputs_and_requests_to_write_stop_before_execution(self):
        for inputs in (
            {"request": "Confira o limite."}, {"project_root": "."}, {**REQUEST, "project_root": " "},
            {**REQUEST, "request": " "}, {**REQUEST, "feature_short_name": "Pedidos"}, {**REQUEST, "spec_path": ""},
            {**REQUEST, "source_paths": []}, {**REQUEST, "source_paths": [" "]}, {**REQUEST, "target_version": ""},
            {**REQUEST, "message_to_creator": "Qual versão?"}, {**REQUEST, "creator_response": "2.0"},
            {**REQUEST, "save_report": True}, {**REQUEST, "mode": "fix"},
        ):
            with self.subTest(inputs=inputs), self.assertRaisesRegex(ValueError, "Entrada inválida"):
                self.call(inputs, REPORT)
        self.codex.assert_not_called()

    def test_same_criterion_can_have_distinct_results_by_path(self):
        form = {
            **CHECK, "target": "src/formulario.py#validar", "observed": "Aceita até 50 itens.",
            "evidence": "src/formulario.py linha 7 rejeita somente acima de 50.",
            "classification": "conforming", "severity": None, "impact": None, "recommendation": None,
            "verification": None, "owner": None,
        }
        report = {
            **REPORT, "checks": [form, {**CHECK, "id": "CONF-002"}],
            "conformance_report": "CONF-001 — Formulário conforme. CONF-002 — Importação recusa o limite.",
        }
        self.assertEqual(self.call(REQUEST, report), report)

    def test_classifications_and_severity(self):
        no_action = dict(severity=None, impact=None, recommendation=None, verification=None, owner=None)
        pending = dict(severity=None, impact="O limite efetivo está em aberto.",
                       verification="Conferir as regras aplicáveis à entrega e as provas dos casos 50 e 51.")
        for classification, details in (
            ("conforming", dict(no_action, observed="Aceita 50 itens.", evidence="A linha 18 rejeita acima de 50.")),
            ("not_applicable", dict(no_action, observed="A importação está fora da entrega.",
                                    evidence="FR-002 só abrange o canal manual até a versão 2.1.")),
            ("unverified", dict(pending, observed="O limite depende de configuração externa.",
                                evidence="A linha 18 consulta um parâmetro indisponível.",
                                recommendation="Obter o valor utilizado.", owner="Responsável pelo ambiente")),
            ("conflict", dict(pending, observed="O contrato permite apenas 49 itens.",
                              sources=[f"{SPEC} §FR-002", f"docs-tlf/planning/{FEATURE}/contracts/importacao.md"],
                              evidence="FR-002 inclui 50 itens, enquanto o contrato v2 exclui esse limite.",
                              recommendation="Conciliar a regra e o contrato.", owner="SDD Planning Plan")),
            ("partial", dict(criterion="Conteúdo do recibo anual", sources=[f"{SPEC} §FR-003"],
                             target="src/recibos.py#recibo", expected="Exibir ano e quantidade de pedidos juntos.",
                             observed="O recibo contém o ano e omite a quantidade.",
                             evidence="src/recibos.py linha 3 devolve apenas o campo ano.", severity="medium",
                             impact="A conferência anual perde o total de pedidos.",
                             recommendation="Incluir a quantidade no recibo.",
                             verification="Conferir o ano e o total em um recibo com dois pedidos.")),
            ("nonconforming", {"severity": "critical"}), ("nonconforming", {"severity": "low"}),
        ):
            with self.subTest(classification=classification, details=details):
                check = {**CHECK, "classification": classification, **details}
                outputs = {**REPORT, "scope": check["criterion"], "checks": [check],
                           "limitations": ["Somente inspeção estática."],
                           "conformance_report": "## Conformidade\n\nCONF-001 — " + check["observed"]}
                self.assertEqual(self.call({**REQUEST, "request": check["criterion"]}, outputs), outputs)

    def test_results_require_evidence_and_consistent_remediation(self):
        for override in (
            {"id": "CONF-1"}, {"sources": []}, {"sources": [" "]}, {"target": ""}, {"criterion": " "},
            {"expected": ""}, {"observed": ""}, {"evidence": " "}, {"classification": "approved"},
            {"severity": None}, {"severity": "unknown"}, {"impact": ""}, {"recommendation": " "},
            {"verification": None}, {"owner": None}, {"classification": "partial", "severity": None},
            {"classification": "unverified"}, {"classification": "conflict", "severity": None, "owner": None},
            {"classification": "conforming", "severity": None}, {"classification": "not_applicable"},
        ):
            with self.subTest(override=override), self.assertRaisesRegex(ValueError, "Saída inválida"):
                self.call(REQUEST, {**REPORT, "checks": [{**CHECK, **override}]})

    def test_empty_or_incomplete_report_is_invalid(self):
        for override in (
            {"checks": []}, {"scope": " "}, {"assessed_version": ""}, {"limitations": [" "]},
            {"conformance_report": ""}, {"report_path": "relatorio.md"},
        ):
            with self.subTest(override=override), self.assertRaisesRegex(ValueError, "Saída inválida"):
                self.call(REQUEST, {**REPORT, **override})

    def test_conformance_cannot_complete_other_audits(self):
        for work, inputs in (
            ("implementation-analyze", REQUEST),
            ("change-impact", {"project_root": ".", "spec_path": SPEC, "change_request": "Ampliar o limite."}),
        ):
            with self.subTest(work=work), self.assertRaisesRegex(ValueError, "Outcome"):
                self.call(inputs, REPORT, work=work)


if __name__ == "__main__":
    unittest.main()
