"""Verifique os contratos de gravação, adoção e auditoria dos padrões de interação."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import standards


BASIC_COMPONENT_RULES = {
    "gui.tooltip", "gui.tag-input", "gui.checkbox", "gui.switch", "gui.radio", "gui.select",
    "gui.data-table", "gui.tabs",
}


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

    def all_checks(self, channel, iconography_applies=False):
        rules = standards.documents_for(standards.catalog(standards.VERSION), [channel])
        return [self.check(channel, rule["id"]) for name, document in rules.items() for rule in document
                if name != standards.ICONOGRAPHY or iconography_applies or rule["id"] == "iconography.scope"]

    def confirmed_documents(self, channels, version=standards.VERSION):
        return {name: contents.replace(" | pending | required | ", " | adopted | required | ")
                for name, contents in standards.draft(channels, version).items()}

    def textual_documents(self, channels, version=standards.VERSION):
        documents = self.confirmed_documents(channels, version)
        name = standards.ICONOGRAPHY
        documents[name] = documents[name].replace("pending | Confira as superfícies e os artefatos do canal.",
                                                 "n/a | As superfícies aprovadas exibem apenas texto.")
        return documents

    def illustrated_documents(self, channels):
        documents = self.confirmed_documents(channels)
        name = standards.ICONOGRAPHY
        channels = ", ".join(channels)
        documents[name] = (documents[name]
            .replace("pending | Confira as superfícies e os artefatos do canal.",
                     "applies | O botão de exportação e os avisos exibem ícones aprovados.")
            .replace("## Inventário", "| actions | svg | 24 | - | - | Contorno e fundo transparente | Design 1 |\n\n"
                     "| modules | png | 36 | 24, 36, 48 | 512 | Cor e fundo transparente | Design 2 |\n\n"
                     "## Inventário")
            .replace("## Estilo e geração", f"| save | actions | system | Salvar | {channels} | Gravar alterações | "
                     "ui/icons.svg#save | approved | Biblioteca do projeto |\n\n"
                     f"| workManagement | modules | module | Identidade do módulo | {channels} | Pontos de entrada | "
                     "assets/workManagement_36.png | approved | Design interno |\n\n## Estilo e geração"))
        return documents

    def test_templates_only_include_the_selected_channels_and_shared_messages(self):
        console = standards.draft(["console"])
        self.assertEqual(set(console), {"foundation.md", "messages.md", "console.md", "iconography.md"})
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
        documents = self.textual_documents(["console"])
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
        self.publish(self.textual_documents(["console"]))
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
        documents = self.textual_documents(["gui"])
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
        self.publish(self.textual_documents(["reports", "emails"]))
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

    def test_iconography_is_required_even_for_projects_without_user_channels(self):
        documents = standards.draft([])
        self.assertEqual(set(documents), {"foundation.md", "iconography.md"})
        self.assertIn("[Iconografia](iconography.md)", documents["foundation.md"])
        self.assertIn("| N/A | n/a |", documents["iconography.md"])
        plan = self.write_plan("| N/A | N/A | Processo interno |\n")
        self.assertTrue(standards.gate(self.root, plan, adoption=True)["blocked"])
        with self.assertRaisesRegex(ValueError, "Documento aplicável ausente: iconography.md"):
            self.publish({"foundation.md": documents["foundation.md"]})
        with self.assertRaisesRegex(ValueError, "Vincule iconography.md"):
            self.publish({**documents, "foundation.md": documents["foundation.md"].replace("(iconography.md)", "(../icons.md)")})
        self.assertFalse(self.curated.exists())
        published = self.publish(documents)
        self.assertEqual(published["iconography"], {"N/A": "n/a"})
        self.assertFalse(standards.gate(self.root, plan, adoption=True)["blocked"])

    def test_adoption_upgrades_v1_without_replacing_project_decisions(self):
        old = standards.draft(["gui"], version=1)
        custom = old["gui.md"].replace("Defina navegação global", "Use navegação lateral para consultas")
        old["gui.md"] = custom
        self.curated.mkdir(parents=True)
        for name, content in old.items():
            (self.curated / name).write_text(content, encoding="utf-8")
        result = standards.validate(self.root)
        self.assertEqual(result["catalog_version"], 1)
        self.assertFalse((self.curated / "iconography.md").exists())
        plan = self.write_plan("| gui | EXISTING | Exportação |\n")
        self.assertFalse(standards.gate(self.root, plan)["blocked"])
        self.assertTrue(standards.gate(self.root, plan, adoption=True)["blocked"])
        new = self.illustrated_documents(["gui"])
        new["gui.md"] = new["gui.md"].replace("Defina navegação global", "Use navegação lateral para consultas")
        upgraded = self.publish(new, result["revision"])
        self.assertEqual(upgraded["catalog_version"], standards.VERSION)
        self.assertEqual(upgraded["decisions"]["gui.md"]["gui.page-layout"], result["decisions"]["gui.md"]["gui.page-layout"])
        gate = standards.gate(self.root, plan, adoption=True)
        self.assertFalse(gate["blocked"])
        self.assertEqual(gate["iconography_path"], "docs-tlf/interaction-standards/iconography.md")

    def test_publication_requires_current_catalog_and_refuses_downgrade(self):
        old = standards.draft([], version=2)
        with self.assertRaisesRegex(ValueError, f"A publicação exige o catálogo v{standards.VERSION}"):
            self.publish(old)
        self.assertFalse(self.curated.exists())
        current = self.publish(standards.draft([]))
        with self.assertRaisesRegex(ValueError, f"A publicação exige o catálogo v{standards.VERSION}"):
            self.publish(old, current["revision"])
        self.assertEqual(standards.validate(self.root)["revision"], current["revision"])

    def test_iconography_requires_explicit_applicability_and_consistent_technical_fields(self):
        draft = self.confirmed_documents(["gui"])
        plan = self.write_plan("| gui | NEW | Superfície de exportação |\n")
        stage = self.publish(draft)
        self.assertEqual(stage["iconography"], {"gui": "pending"})
        self.assertTrue(standards.gate(self.root, plan)["blocked"])
        document = self.illustrated_documents(["gui"])["iconography.md"]
        for before, after, reason in (
            ("svg | 24 |", "svg | 512 |", "matriz 24 ou 36"),
            ("24, 36, 48 | 512", "24, 36, 512 | 512", "reserve 512 px"),
            ("24, 36, 48 | 512", "24, 36, 48 | 36", "reserve 512 px"),
            ("| workManagement | modules", "| Save | modules", "inválida ou duplicada"),
            ("iconography.technical | adopted | required", "iconography.technical | adopted | recommended", "é obrigatória"),
        ):
            with self.subTest(reason=reason, after=after):
                with self.assertRaisesRegex(ValueError, reason):
                    self.publish({"iconography.md": document.replace(before, after)}, stage["revision"])
        approved = self.publish({"iconography.md": document}, stage["revision"])
        self.assertEqual(approved["iconography"], {"gui": "applies"})
        self.assertFalse(standards.gate(self.root, plan)["blocked"])

    def test_audit_applies_iconography_rules_to_visual_artifacts_and_stays_read_only(self):
        document = self.illustrated_documents(["gui", "emails"])
        self.publish(document)
        snapshot = self.files()
        checks = self.all_checks("gui", iconography_applies=True) + self.all_checks("emails", iconography_applies=True)
        for check in checks:
            if (check["channel"], check["rule_id"]) == ("gui", "iconography.technical"):
                check.update(state="nonconforming", evidence="A janela carregou a guarda de 512 px.")
            if (check["channel"], check["rule_id"]) == ("emails", "iconography.inventory"):
                check.update(state="unverified", evidence="A prévia ainda não foi renderizada.")
        report = standards.audit(self.root, {"scope": "Ícone da exportação", "channels": ["gui", "emails"],
            "checks": checks}, save=False)
        self.assertEqual(report["blocking_count"], 2)
        self.assertEqual({item["rule_id"] for item in report["findings"]}, {"iconography.technical", "iconography.inventory"})
        self.assertEqual(self.files(), snapshot)

    def test_gate_detects_iconography_removed_from_an_adopted_foundation(self):
        self.publish(self.illustrated_documents(["gui"]))
        (self.curated / "iconography.md").unlink()
        plan = self.write_plan("| gui | EXISTING | Formulário de cadastro |\n")
        gate = standards.gate(self.root, plan)
        self.assertTrue(gate["blocked"])
        self.assertEqual(gate["legacy_channels"], [])
        self.assertIn("Documento aplicável ausente: iconography.md", gate["issues"][0])

    def test_fundamentals_require_project_decisions_and_apply_only_to_their_channels(self):
        documents = self.textual_documents(["console", "gui"])
        draft = standards.draft(["console", "gui"])
        for name in ("foundation.md", "messages.md", "gui.md"):
            documents[name] = draft[name]
        stage = self.publish(documents)
        gui_plan = self.write_plan("| gui | NEW | Formulário |\n")
        gui_issues = standards.gate(self.root, gui_plan)["issues"]
        self.assertEqual(set(gui_issues), {
            f"Decisão obrigatória pendente: {code}." for code in (
                "foundation.regional-preferences", "foundation.data-formatting", "messages.localization",
                "messages.mixed-text", "messages.presentation", "gui.appearance", "gui.writing-direction",
                "gui.typography", "gui.shortcuts", "gui.field-states", "gui.field-presentation",
                "gui.regional-selectors", "gui.text-input", "gui.button-types", *BASIC_COMPONENT_RULES,
            )
        })
        console_plan = self.write_plan("| console | EXISTING | Consulta |\n")
        console_issues = standards.gate(self.root, console_plan)["issues"]
        self.assertEqual(len(console_issues), 5)
        self.assertTrue(all("gui." not in issue for issue in console_issues))
        self.publish(self.textual_documents(["console", "gui"]), stage["revision"])
        self.assertFalse(standards.gate(self.root, console_plan)["blocked"])

    def test_migrate_v2_with_its_iconography_and_channel_artifacts_preserved(self):
        prior = self.textual_documents(["console"], version=2)
        self.curated.mkdir(parents=True)
        for name, contents in prior.items():
            (self.curated / name).write_text(contents, encoding="utf-8")
        result = standards.validate(self.root)
        self.assertEqual(result["catalog_version"], 2)
        plan = self.write_plan("| console | EXISTING | Consulta |\n")
        self.assertFalse(standards.gate(self.root, plan)["blocked"])
        self.assertTrue(standards.gate(self.root, plan, adoption=True)["blocked"])
        snapshot = self.files()
        current = self.textual_documents(["console"])
        upgraded = self.publish({name: current[name] for name in ("foundation.md", "messages.md")}, result["revision"])
        self.assertEqual(upgraded["catalog_version"], standards.VERSION)
        self.assertFalse(standards.gate(self.root, plan, adoption=True)["blocked"])
        for name in ("iconography.md", "console.md"):
            path = (standards.BASE / name).as_posix()
            self.assertEqual(self.files()[path], snapshot[path])

    def test_localization_and_formatting_findings_block_only_for_the_affected_channels(self):
        self.publish(self.textual_documents(["console", "emails"]))
        snapshot = self.files()
        checks = self.all_checks("console") + self.all_checks("emails")
        for check in checks:
            if (check["channel"], check["rule_id"]) == ("console", "foundation.data-formatting"):
                check.update(state="nonconforming", evidence="A saída automatizada serializou o decimal com vírgula.")
            if (check["channel"], check["rule_id"]) == ("emails", "messages.localization"):
                check.update(state="unverified", evidence="A tradução usada pelo destinatário não foi conferida.")
        report = standards.audit(self.root, {"scope": "Valores e idiomas", "channels": ["console", "emails"],
            "checks": checks}, save=False)
        self.assertEqual(report["blocking_count"], 2)
        self.assertEqual({(item["channel"], item["rule_id"]) for item in report["findings"]}, {
            ("console", "foundation.data-formatting"), ("emails", "messages.localization"),
        })
        self.assertEqual(self.files(), snapshot)

    def test_v5_upgrade_preserves_adopted_choices_and_tracks_new_decisions_by_channel(self):
        channels = ["gui", "console"]
        prior = self.textual_documents(channels, version=4)
        prior["gui.md"] += ("\n| gui.appearance | gui | SURF-WEB-ADMIN | required | Tema escuro fixo | "
                            "Abrir cadastro com foco visível | Decisão de aparência aprovada |\n")
        self.curated.mkdir(parents=True)
        for name, contents in prior.items():
            (self.curated / name).write_text(contents, encoding="utf-8")
        snapshot = self.files()
        old = standards.validate(self.root)
        self.assertEqual(old["catalog_version"], 4)
        plan = self.write_plan("| gui | EXISTING | Cadastro |\n")
        self.assertFalse(standards.gate(self.root, plan)["blocked"])
        self.assertTrue(standards.gate(self.root, plan, adoption=True)["blocked"])

        draft = standards.draft(channels)
        gui_rows = [line for line in draft["gui.md"].splitlines()
                    if line.startswith(("| gui.field-presentation |", "| gui.regional-selectors |",
                                        "| gui.text-input |", "| gui.button-types |"))]
        basic_prefixes = tuple(f"| {rule} |" for rule in BASIC_COMPONENT_RULES)
        basic_rows = [line.replace(" | pending | required | ", " | adopted | required | ")
                      for line in draft["gui.md"].splitlines() if line.startswith(basic_prefixes)]
        message_row = next(line for line in draft["messages.md"].splitlines() if line.startswith("| messages.presentation |"))
        draft_gui = prior["gui.md"].replace("## Variações aprovadas",
            "\n".join(gui_rows + basic_rows) + "\n\n## Variações aprovadas")
        draft_messages = prior["messages.md"].replace("## Variações aprovadas", message_row + "\n\n## Variações aprovadas")
        foundation = prior["foundation.md"].replace("| Versão do catálogo | 4 |", f"| Versão do catálogo | {standards.VERSION} |")
        updated = self.publish({"foundation.md": foundation, "gui.md": draft_gui, "messages.md": draft_messages}, old["revision"])
        self.assertEqual(updated["variations"], old["variations"])
        for name, code in (("gui.md", "gui.typography"), ("gui.md", "gui.field-states"), ("messages.md", "messages.mixed-text")):
            self.assertEqual(updated["decisions"][name][code], old["decisions"][name][code])
        self.assertEqual(set(standards.gate(self.root, plan)["issues"]), {
            f"Decisão obrigatória pendente: {code}." for code in (
                "gui.field-presentation", "gui.regional-selectors", "gui.text-input", "gui.button-types",
                "messages.presentation",
            )
        })
        console_plan = self.write_plan("| console | NEW | Consulta |\n")
        self.assertEqual(standards.gate(self.root, console_plan)["issues"], ["Decisão obrigatória pendente: messages.presentation."])
        messages = draft_messages.replace(message_row,
            "| messages.presentation | adopted | required | Forme a frase inteira com os dados da consulta. | Confira o total em stdout. |")
        updated = self.publish({"messages.md": messages}, updated["revision"])
        self.assertFalse(standards.gate(self.root, console_plan)["blocked"])

        approved_gui = draft_gui.replace("gui.field-presentation | pending", "gui.field-presentation | adopted")
        approved_gui = approved_gui.replace("gui.text-input | pending", "gui.text-input | adopted")
        approved_gui = approved_gui.replace("gui.button-types | pending", "gui.button-types | adopted")
        approved_gui = approved_gui.replace(gui_rows[1],
            "| gui.regional-selectors | n/a | required | Idioma e região são fixos no cadastro. | Confira a política regional do projeto. |")
        self.publish({"gui.md": approved_gui}, updated["revision"])
        self.assertFalse(standards.gate(self.root, self.write_plan("| gui | EXISTING | Cadastro |\n"), adoption=True)["blocked"])
        for name in ("console.md", "iconography.md"):
            path = (standards.BASE / name).as_posix()
            self.assertEqual(self.files()[path], snapshot[path])

    def test_v5_refines_existing_rules_without_changing_prior_catalogs_or_duplicating_ids(self):
        old = {rule["id"]: rule for rule in standards.catalog(4)["rules"]}
        current_rules = standards.catalog(5)["rules"]
        current = {rule["id"]: rule for rule in current_rules}
        self.assertEqual(len(current), len(current_rules))
        self.assertEqual(set(current) - set(old), {
            "messages.presentation", "gui.field-presentation", "gui.regional-selectors", "gui.text-input",
        })
        self.assertIn("direção automática", current["messages.mixed-text"]["recommendation"])
        self.assertIn("precedência", current["gui.field-states"]["recommendation"])
        self.assertNotEqual(current["messages.mixed-text"], old["messages.mixed-text"])
        self.assertNotEqual(current["gui.field-states"], old["gui.field-states"])

    def test_visual_audit_reports_typography_and_shortcut_violations_for_gui(self):
        self.publish(self.textual_documents(["gui", "console"]))
        checks = self.all_checks("gui") + self.all_checks("console")
        for check in checks:
            if check["rule_id"] == "gui.typography":
                check.update(state="nonconforming", evidence="Rótulo ampliado cobre o botão de confirmação.")
            if check["rule_id"] == "gui.shortcuts":
                check.update(state="nonconforming", evidence="Ctrl+Enter confirmou o cadastro sob a modal.")
        audit = standards.audit(self.root, {"scope": "Formulário de cadastro", "channels": ["gui", "console"],
            "checks": checks}, save=False)
        self.assertEqual(audit["blocking_count"], 2)
        self.assertEqual({(finding["channel"], finding["rule_id"]) for finding in audit["findings"]}, {
            ("gui", "gui.typography"), ("gui", "gui.shortcuts"),
        })
        self.assertIsNone(audit["report_path"])

    def test_component_audit_checks_text_input_in_gui_and_mixed_text_in_other_channels(self):
        self.publish(self.textual_documents(["gui", "emails"]))
        checks = self.all_checks("gui") + self.all_checks("emails")
        for check in checks:
            if (check["channel"], check["rule_id"]) == ("gui", "gui.text-input"):
                check.update(state="nonconforming", evidence="Enter enviou o formulário durante a composição do nome.")
            if (check["channel"], check["rule_id"]) == ("emails", "messages.mixed-text"):
                check.update(state="nonconforming", evidence="A cópia reorganizou a pontuação do valor incorporado.")
        report = standards.audit(self.root, {"scope": "Nome no cadastro e no e-mail", "channels": ["gui", "emails"],
            "checks": checks}, save=False)
        self.assertEqual(report["blocking_count"], 2)
        self.assertEqual({(item["channel"], item["rule_id"]) for item in report["findings"]}, {
            ("gui", "gui.text-input"), ("emails", "messages.mixed-text"),
        })

    def test_button_types_scope_and_approved_activation_policy(self):
        button_rule_id = "gui.button-types"
        old = {rule["id"]: rule for rule in standards.catalog(5)["rules"]}
        current = {rule["id"]: rule for rule in standards.catalog(6)["rules"]}
        self.assertEqual(current[button_rule_id]["options"], ["primary", "danger", "default"])
        self.assertEqual(old["gui.action-buttons"], current["gui.action-buttons"])

        self.publish(self.textual_documents(["gui", "console"]))
        checks = self.all_checks("gui") + self.all_checks("console")
        for check in checks:
            if check["rule_id"] == button_rule_id:
                check.update(state="nonconforming", evidence="Salvar e Pré-visualizar são primários na mesma tela.")
        report = standards.audit(self.root, {"scope": "Ações do editor", "channels": ["gui", "console"],
            "checks": checks}, save=False)
        self.assertEqual(report["blocking_count"], 1)
        self.assertEqual([(finding["channel"], finding["rule_id"]) for finding in report["findings"]],
                         [("gui", button_rule_id)])

    def test_v7_preserves_buttons_and_refines_the_existing_text_input_rule(self):
        prior = {rule["id"]: rule for rule in standards.catalog(6)["rules"]}
        rules = standards.catalog(7)["rules"]
        current = {rule["id"]: rule for rule in rules}
        self.assertEqual(len(rules), len(current))
        self.assertEqual(current.keys() - prior.keys(), BASIC_COMPONENT_RULES)
        self.assertEqual(current["gui.button-types"], prior["gui.button-types"])
        self.assertIn("valor canônico", current["gui.text-input"]["recommendation"])
        self.assertIn("erro externo", current["gui.text-input"]["check"])

    def test_table_audit_checks_selection_scope_and_respects_component_applicability(self):
        docs = self.textual_documents(["gui", "console"])
        omitted = BASIC_COMPONENT_RULES - {"gui.data-table"}
        for rule in omitted:
            docs["gui.md"] = docs["gui.md"].replace(f"| {rule} | adopted | required |",
                f"| {rule} | n/a | required | O componente está fora do escopo desta interface. ")
        self.publish(docs)
        plan = self.write_plan("| gui | NEW | Tabela interativa |\n")
        self.assertFalse(standards.gate(self.root, plan)["blocked"])

        checks = [check for check in self.all_checks("gui") if check["rule_id"] not in omitted]
        checks.extend(self.all_checks("console"))
        for check in checks:
            if check["rule_id"] == "gui.data-table":
                check.update(state="nonconforming", evidence="O comando anuncia a consulta e marca apenas a página.")
        report = standards.audit(self.root, {"scope": "Marcação em uma tabela paginada", "channels": ["gui", "console"],
            "checks": checks}, save=False)
        self.assertEqual(report["blocking_count"], 1)
        self.assertEqual([(finding["channel"], finding["rule_id"]) for finding in report["findings"]],
                         [("gui", "gui.data-table")])


if __name__ == "__main__":
    unittest.main()
