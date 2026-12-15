"""Verifique os contratos de gravação, adoção e auditoria dos padrões de interação."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import standards


class InteractionStandardsTest(unittest.TestCase):
    def setUp(self):
        workspace = Path.cwd().resolve()
        temporary = tempfile.TemporaryDirectory(prefix=".interaction-test-", dir=workspace)
        self.root = Path(temporary.name).resolve()
        self.assertEqual(self.root.parent, workspace)
        self.assertTrue(self.root.name.startswith(".interaction-test-"))
        self.addCleanup(temporary.cleanup)
        self.curated = self.root / standards.BASE

    def publish(self, documents, revision=None):
        return standards.publish(self.root, {"documents": documents, "expected_revision": revision})

    def files(self):
        return {
            path.relative_to(self.root).as_posix(): path.read_bytes()
            for path in self.root.rglob("*") if path.is_file()
        }

    def write_plan(self, rows):
        plan = self.root / "plan.md"
        plan.write_text("# Plano\n\n## Comunicação com o usuário\n\n"
                        "| Canal | Situação | Recorte |\n|---|---|---|\n" + rows, encoding="utf-8")
        return plan.name

    def check(self, channel, rule, result="conforming", evidence="Execução local registrada.", **fields):
        return {"channel": channel, "rule_id": rule, "location": "fixture.txt", "state": result,
                "evidence": evidence, **fields}

    def all_checks(self, channel):
        rules = standards.documents_for(standards.catalog(1), [channel])
        return [self.check(channel, rule["id"]) for document in rules.values() for rule in document]

    def test_templates_only_include_the_selected_channels_and_shared_messages(self):
        console = standards.draft(["console"])
        self.assertEqual(set(console), {"foundation.md", "messages.md", "console.md"})
        self.assertIn("messages.failure", console["messages.md"])
        self.assertNotIn("gui.action-buttons", "".join(console.values()))
        all_channels = standards.draft(["gui", "console", "reports", "emails", "notifications"])
        self.assertIn("gui.action-buttons", all_channels["gui.md"])
        self.assertIn("Somente leitura exibe o valor", all_channels["gui.md"])
        self.assertIn("reports.context", all_channels["reports.md"])
        self.assertIn("emails.content", all_channels["emails.md"])
        self.assertIn("notifications.content", all_channels["notifications.md"])
        self.assertEqual(self.files(), {})

    def test_publish_and_update_keep_files_in_the_curated_tree(self):
        initial = standards.draft(["console"])
        result = self.publish(initial)
        self.assertEqual(result["status"], "valid")
        self.assertEqual(set(self.files()), {
            (standards.BASE / name).as_posix() for name in [*initial, "AGENTS.md"]
        })
        self.assertTrue(all(not data.startswith(b"\xef\xbb\xbf") for data in self.files().values()))
        curat = (self.curated / "AGENTS.md").read_bytes()
        amended = initial["messages.md"].replace("Identifique o que aconteceu", "Informe a entrada inválida")
        updated = self.publish({"messages.md": amended}, result["revision"])
        self.assertNotEqual(updated["revision"], result["revision"])
        self.assertEqual((self.curated / "AGENTS.md").read_bytes(), curat)
        self.assertEqual((self.curated / "foundation.md").read_text(encoding="utf-8"), initial["foundation.md"])
        snapshot = self.files()
        with self.assertRaisesRegex(ValueError, "fundação foi alterada"):
            self.publish({"messages.md": initial["messages.md"]}, result["revision"])
        self.assertEqual(self.files(), snapshot)

    def test_invalid_contract_and_escaped_paths_are_rejected_before_writing(self):
        documents = standards.draft(["gui"])
        unknown = documents["gui.md"].replace("gui.field-states", "gui.unregistered")
        with self.assertRaisesRegex(ValueError, "Regra desconhecida"):
            self.publish(dict(documents, **{"gui.md": unknown}))
        for escape in ("../../report.md", str(self.root / "report.md")):
            with self.subTest(escape=escape):
                with self.assertRaisesRegex(ValueError, "documentos canônicos"):
                    self.publish(dict(documents, **{escape: "# Saída"}))
                with self.assertRaisesRegex(ValueError, "Caminho inválido"):
                    standards.audit(self.root, {"scope": "Tela", "channels": ["gui"], "checks": [],
                                                "attachments": [escape]}, save=True)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_foreign_curation_stays_intact(self):
        self.curated.mkdir(parents=True)
        (self.curated / "AGENTS.md").write_text(
            "Sob responsabilidade do projeto.\nEsta pasta está sob curadoria do especialista "
            "Documentador de APIs REST (`tlf-documentador-api-rest`).\n", encoding="utf-8")
        snapshot = self.files()
        with self.assertRaisesRegex(ValueError, "Curadoria atribuída a outro especialista"):
            self.publish(standards.draft(["console"]))
        with self.assertRaisesRegex(ValueError, "Curadoria atribuída a outro especialista"):
            standards.audit(self.root, {"scope": "Console", "channels": ["console"], "checks": []}, save=True)
        self.assertEqual(self.files(), snapshot)

    def test_gate_distinguishes_new_adoption_and_legacy_and_checks_pending_choices(self):
        existing = self.write_plan("| console | EXISTING | Exportar |\n")
        legacy = standards.gate(self.root, existing)
        self.assertFalse(legacy["blocked"])
        self.assertEqual(legacy["legacy_channels"], ["console"])
        self.assertTrue(standards.gate(self.root, existing, adoption=True)["blocked"])
        new = self.write_plan("| console | NEW | Exportar |\n")
        self.assertTrue(standards.gate(self.root, new)["blocked"])
        documents = standards.draft(["console"])
        pending = documents["messages.md"].replace("messages.failure | adopted", "messages.failure | pending")
        result = self.publish(dict(documents, **{"messages.md": pending}))
        self.assertEqual(standards.gate(self.root, new)["issues"], ["Decisão obrigatória pendente: messages.failure."])
        self.publish({"messages.md": documents["messages.md"]}, result["revision"])
        self.assertFalse(standards.gate(self.root, new, adoption=True)["blocked"])
        unrelated = self.write_plan("| N/A | N/A | Refatoração interna |\n")
        self.assertFalse(standards.gate(self.root, unrelated)["blocked"])
        with self.assertRaisesRegex(ValueError, "Preencha a tabela"):
            standards.gate(self.root, self.write_plan(""))

    def test_read_only_console_audit_distinguishes_generic_and_actionable_errors(self):
        self.publish(standards.draft(["console"]))
        snapshot = self.files()
        other_checks = [check for check in self.all_checks("console") if check["rule_id"] != "messages.failure"]
        for state, observed, blockers in (
            ("nonconforming", "Erro inesperado.", 1),
            ("conforming", "Data de exportação inválida. Use AAAA-MM-DD.", 0),
            ("unverified", "A saída do comando não foi obtida.", 1),
        ):
            with self.subTest(state=state):
                result = standards.audit(self.root, {"scope": "Exportar via console", "channels": ["console"],
                    "checks": [*other_checks, self.check("console", "messages.failure", state, observed)]}, save=False)
                self.assertEqual(result["blocking_count"], blockers)
                self.assertIsNone(result["report_path"])
                self.assertIn(observed, result["audit_report"])
                self.assertNotIn("gui.", result["audit_report"])
        self.assertEqual(self.files(), snapshot)

    def test_surface_variation_can_elevate_a_recommendation(self):
        documents = standards.draft(["gui"])
        documents["gui.md"] += ("\n| gui.action-buttons | gui | SURF-WEB-ADMIN | required | "
                                 "Validar ao acionar | Executar formulário inválido | Decisão 12 |\n")
        self.publish(documents)
        checks = []
        for surface in ("SURF-WEB-ADMIN", "SURF-WEB-PUBLIC"):
            for check in self.all_checks("gui"):
                check["surface"] = surface
                if check["rule_id"] == "gui.action-buttons":
                    check.update(state="nonconforming", evidence="Botão desativado sem explicação.")
                checks.append(check)
        result = standards.audit(self.root, {"scope": "Ações na web", "channels": ["gui"], "checks": checks,
            "surfaces": {"gui": ["SURF-WEB-ADMIN", "SURF-WEB-PUBLIC"]}}, save=False)
        self.assertEqual(result["blocking_count"], 1)
        self.assertEqual([finding["blocking"] for finding in result["findings"]], [True, False])

    def test_audit_persists_report_and_exact_evidence_only_when_requested(self):
        self.publish(standards.draft(["reports", "emails"]))
        source = self.root / "preview.txt"
        source.write_bytes(b"Subject: Export ready\r\nTotal = 42\r\n")
        snapshot = self.files()
        payload = {"scope": "Prévia do relatório e do e-mail", "channels": ["reports", "emails"],
                   "checks": self.all_checks("reports") + self.all_checks("emails"), "attachments": [source.name]}
        with self.assertRaisesRegex(ValueError, "exige uma auditoria salva"):
            standards.audit(self.root, payload, save=False)
        self.assertEqual(self.files(), snapshot)
        result = standards.audit(self.root, payload, save=True)
        report = self.root / result["report_path"]
        evidence = report.parent / "evidence" / "01-preview.txt"
        self.assertEqual(report.parent.parent, self.curated / "audits")
        self.assertEqual(report.read_text(encoding="utf-8"), result["audit_report"])
        self.assertEqual(evidence.read_bytes(), source.read_bytes())
        self.assertEqual(set(self.files()) - snapshot.keys(),
                         {result["report_path"], evidence.relative_to(self.root).as_posix()})
        self.assertEqual(result["blocking_count"], 0)

    def test_legacy_audit_uses_the_reported_contract_and_its_obligation(self):
        result = standards.audit(self.root, {"scope": "Exportar via console", "channels": ["console"],
            "checks": [self.check("console", "cli.error-output", "nonconforming", "O erro foi para stdout.")],
            "legacy_rules": [{"channel": "console", "rule_id": "cli.error-output", "required": True,
                              "location": "contract.md#saídas"}]}, save=False)
        self.assertEqual(result["blocking_count"], 1)
        self.assertIn("Canais sem fundação adotada: console.", result["audit_report"])
        self.assertIn("contract.md#saídas", result["audit_report"])
        self.assertEqual(self.files(), {})

    def test_save_refuses_a_redirected_audits_directory(self):
        self.publish(standards.draft(["console"]))
        outside = self.root / "outside-curation"
        outside.mkdir()
        link = self.curated / "audits"
        if sys.platform == "win32":
            subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command",
                            f"New-Item -ItemType Junction -Path '{str(link).replace(chr(39), chr(39)*2)}' "
                            f"-Target '{str(outside).replace(chr(39), chr(39)*2)}' | Out-Null"], check=True)
            self.addCleanup(link.rmdir)
        else:
            link.symlink_to(outside, target_is_directory=True)
            self.addCleanup(link.unlink)
        with self.assertRaisesRegex(ValueError, "Redirecionamento"):
            standards.audit(self.root, {"scope": "Console", "channels": ["console"], "checks": []}, save=True)
        self.assertEqual(list(outside.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
