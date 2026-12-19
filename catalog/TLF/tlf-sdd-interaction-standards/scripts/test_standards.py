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

    def all_checks(self, channel, iconography_applies=False, version=standards.VERSION):
        rules = standards.documents_for(standards.catalog(version), [channel])
        return [self.check(channel, rule["id"]) for name, document in rules.items() for rule in document
                if not rule.get("component")
                and (name != standards.ICONOGRAPHY or iconography_applies or rule["id"] == "iconography.scope")]

    def confirmed_documents(self, channels, version=standards.VERSION, components=()):
        documents = {name: contents.replace(" | pending | required | ", " | adopted | required | ")
                     for name, contents in standards.draft(channels, version, components).items()}
        if "gui" in channels:
            for rule in standards.catalog(version)["rules"]:
                if not (component := rule.get("component")):
                    continue
                code = rule["id"]
                if component in components:
                    documents[f"components/{component}.md"] += (
                        f"| {code} | contrato | confirmed | Adote o contrato do catálogo. | "
                        "Execute o cenário da superfície. | Demonstração registrada. |\n")
                else:
                    documents["gui.md"] = documents["gui.md"].replace(
                        f"| {code} | adopted | required | {rule['recommendation']} | {rule['check']} |",
                        f"| {code} | n/a | required | O componente está fora do recorte. | Inspecione a superfície. |")
        return documents

    def textual_documents(self, channels, version=standards.VERSION, components=()):
        documents = self.confirmed_documents(channels, version, components)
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

    def test_integrity_conflicts_use_shared_messages_and_keep_findings_by_channel(self):
        channels = ["gui", "console"]
        documents = self.textual_documents(channels)
        self.assertIn("conflitos de integridade", documents["messages.md"])
        self.publish(documents)
        checks = self.all_checks("gui") + self.all_checks("console")
        for check in checks:
            if check["rule_id"] == "messages.failure":
                if check["channel"] == "gui":
                    check.update(state="nonconforming", evidence="A recusa revelou dados de outro registro.")
                else:
                    check.update(evidence="Código indisponível. Escolha outro código e salve novamente.")
        report = standards.audit(self.root, {"scope": "Inclusões concorrentes no mesmo catálogo",
            "channels": channels, "checks": checks}, save=False)
        self.assertEqual(report["blocking_count"], 1)
        self.assertEqual([(item["channel"], item["rule_id"]) for item in report["findings"]],
                         [("gui", "messages.failure")])

    def test_duplicate_name_audit_separates_disclosure_from_error_target(self):
        self.publish(self.textual_documents(["gui"]))
        checks = self.all_checks("gui")
        issues = {
            "messages.failure": "A mensagem revelou a existência de um registro restrito.",
            "messages.presentation": "O erro de nome duplicado foi associado ao campo de descrição.",
        }
        for check in checks:
            if check["rule_id"] in issues:
                check.update(state="nonconforming", evidence=issues[check["rule_id"]])
        report = standards.audit(self.root, {
            "scope": "Recusa de nome duplicado", "channels": ["gui"], "checks": checks,
        }, save=False)
        self.assertEqual(report["blocking_count"], 2)
        self.assertEqual({item["rule_id"]: item["evidence"] for item in report["findings"]}, issues)

    def test_v16_drafts_clarity_and_keeps_it_required_in_project_decisions(self):
        rule = "messages.clarity"
        self.assertNotIn(f"| {rule} |", standards.draft(["gui"], version=15)["messages.md"])
        self.assertIn(f"| {rule} | pending | required |", standards.draft(["gui"])["messages.md"])
        documents = self.textual_documents(["gui"])
        messages = documents["messages.md"]
        invalid = (
            messages.replace(f"{rule} | adopted | required", f"{rule} | adopted | recommended"),
            messages.replace(f"{rule} | adopted | required", f"{rule} | n/a | required"),
            messages + f"\n| {rule} | gui | SURF-CADASTRO | recommended | Usar termo local | Abrir cadastro | Decisão 1 |\n",
        )
        for content in invalid:
            with self.subTest(content=content.splitlines()[-1]):
                with self.assertRaisesRegex(ValueError, r"messages\.clarity é obrigatória"):
                    self.publish({**documents, "messages.md": content})
                self.assertEqual(self.files(), {})

    def test_clarity_audit_checks_the_text_on_each_surface(self):
        self.publish(self.textual_documents(["gui"]))
        rule = "messages.clarity"
        affected, verified = "SURF-CADASTRO", "SURF-EXPORTACAO"
        checks = [dict(check, surface=surface) for surface in (affected, verified)
                  for check in self.all_checks("gui") if check["rule_id"] != rule]
        good_text = "Informe por quantos dias os novos relatórios ficam disponíveis para download."
        checks.append(self.check("gui", rule, evidence=good_text, surface=verified))
        payload = {"scope": "Ajuda do prazo", "channels": ["gui"], "surfaces": {"gui": [affected, verified]}}
        good = self.check("gui", rule, evidence=good_text, surface=affected)
        unclear = self.check("gui", rule, "nonconforming", "Retenção parametrizada.", surface=affected)
        for affected_check, expected in (([], "unverified"), ([unclear], "nonconforming"), ([good], None)):
            with self.subTest(expected=expected):
                audit = standards.audit(self.root, {**payload, "checks": [*checks, *affected_check]}, save=False)
                self.assertEqual(audit["blocking_count"], int(expected is not None))
                self.assertIn(good_text, audit["audit_report"])
                if expected is not None:
                    finding, = audit["findings"]
                    self.assertEqual((finding["rule_id"], finding["state"]), (rule, expected))
                    self.assertIn(affected, finding["location"])

    def test_required_clarity_covers_legacy_channels_and_older_foundations(self):
        rule = "messages.clarity"
        payload = {"scope": "Correção de ajuda", "channels": ["gui"], "require_clarity": True}
        legacy = standards.audit(self.root, {**payload, "checks": []}, save=False)
        self.assertEqual(legacy["blocking_count"], 1)
        self.assertEqual(legacy["findings"][0]["rule_id"], rule)
        self.assertIn("Canais sem fundação adotada: gui.", legacy["audit_report"])

        self.curated.mkdir(parents=True)
        for name, contents in self.textual_documents(["gui"], version=15).items():
            (self.curated / name).write_text(contents, encoding="utf-8")
        snapshot = self.files()
        old_checks = self.all_checks("gui", version=15)
        regular = standards.audit(self.root, {**payload, "require_clarity": False, "checks": old_checks}, save=False)
        self.assertEqual(regular["blocking_count"], 0)
        self.assertNotIn(rule, regular["audit_report"])

        missing = standards.audit(self.root, {**payload, "checks": old_checks}, save=False)
        self.assertEqual(missing["blocking_count"], 1)
        self.assertEqual(missing["findings"][0]["state"], "unverified")
        self.assertIn("ausência de decisão aplicável na fundação", missing["audit_report"])
        confirmed = standards.audit(self.root, {**payload, "checks": [*old_checks, self.check("gui", rule)]}, save=False)
        self.assertEqual(confirmed["blocking_count"], 0)
        self.assertIn(f"gui/-/{rule} — conforming", confirmed["audit_report"])
        with self.assertRaisesRegex(ValueError, "se aplica aos textos alterados"):
            standards.audit(self.root, {**payload, "checks": [*old_checks, self.check("gui", rule, "n/a")]}, save=False)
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
        component_rules = {rule["id"] for rule in standards.catalog(standards.VERSION)["rules"] if rule.get("component")}
        self.assertEqual(set(gui_issues), {
            f"Decisão obrigatória pendente: {code}." for code in (
                "foundation.regional-preferences", "foundation.data-formatting", "messages.localization",
                "messages.mixed-text", "messages.presentation", "messages.clarity", "gui.appearance", "gui.writing-direction",
                "gui.typography", "gui.shortcuts", "gui.field-states", "gui.field-presentation",
                "gui.regional-selectors", "gui.text-input", "gui.button-types", "gui.loading",
                *BASIC_COMPONENT_RULES, *component_rules,
            )
        })
        console_plan = self.write_plan("| console | EXISTING | Consulta |\n")
        console_issues = standards.gate(self.root, console_plan)["issues"]
        self.assertEqual(len(console_issues), 6)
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
                                        "| gui.text-input |", "| gui.button-types |", "| gui.loading |",
                                        "| gui.component-usage |", "| gui.component-impact |"))]
        basic_prefixes = tuple(f"| {rule} |" for rule in BASIC_COMPONENT_RULES)
        component_prefixes = tuple(f"| {rule['id']} |" for rule in standards.catalog(standards.VERSION)["rules"]
                                   if rule.get("component") and rule["id"] != "gui.text-input")
        excluded = self.confirmed_documents(channels)["gui.md"]
        component_rows = [line for line in excluded.splitlines() if line.startswith(basic_prefixes + component_prefixes)]
        message_row = next(line for line in draft["messages.md"].splitlines() if line.startswith("| messages.presentation |"))
        clarity_row = next(line for line in draft["messages.md"].splitlines() if line.startswith("| messages.clarity |"))
        draft_gui = prior["gui.md"].replace("## Variações aprovadas",
            "\n".join(gui_rows + component_rows) + "\n\n## Variações aprovadas")
        draft_messages = prior["messages.md"].replace("## Variações aprovadas", "\n".join([message_row, clarity_row])
                                                       + "\n\n## Variações aprovadas")
        foundation = prior["foundation.md"].replace("| Versão do catálogo | 4 |", f"| Versão do catálogo | {standards.VERSION} |")
        updated = self.publish({"foundation.md": foundation, "gui.md": draft_gui, "messages.md": draft_messages}, old["revision"])
        self.assertEqual(updated["variations"], old["variations"])
        for name, code in (("gui.md", "gui.typography"), ("gui.md", "gui.field-states"), ("messages.md", "messages.mixed-text")):
            self.assertEqual(updated["decisions"][name][code], old["decisions"][name][code])
        self.assertEqual(set(standards.gate(self.root, plan)["issues"]), {
            f"Decisão obrigatória pendente: {code}." for code in (
                "gui.field-presentation", "gui.regional-selectors", "gui.text-input", "gui.button-types", "gui.loading",
                "messages.presentation", "messages.clarity",
            )
        })
        console_plan = self.write_plan("| console | NEW | Consulta |\n")
        self.assertEqual(standards.gate(self.root, console_plan)["issues"], [
            "Decisão obrigatória pendente: messages.presentation.", "Decisão obrigatória pendente: messages.clarity.",
        ])
        messages = draft_messages.replace(message_row,
            "| messages.presentation | adopted | required | Forme a frase inteira com os dados da consulta. | Confira o total em stdout. |")
        messages = messages.replace(clarity_row, clarity_row.replace("| pending |", "| adopted |"))
        updated = self.publish({"messages.md": messages}, updated["revision"])
        self.assertFalse(standards.gate(self.root, console_plan)["blocked"])

        approved_gui = draft_gui.replace("gui.field-presentation | pending", "gui.field-presentation | adopted")
        approved_gui = approved_gui.replace("gui.text-input | pending", "gui.text-input | adopted")
        approved_gui = approved_gui.replace("gui.button-types | pending", "gui.button-types | adopted")
        approved_gui = approved_gui.replace("gui.loading | pending", "gui.loading | adopted")
        approved_gui = approved_gui.replace(gui_rows[1],
            "| gui.regional-selectors | n/a | required | Idioma e região são fixos no cadastro. | Confira a política regional do projeto. |")
        component = self.confirmed_documents(channels, components=("text-field",))
        link = "| [Campo de texto](components/text-field.md) |"
        self.assertIn(link, component["gui.md"])
        approved_gui = approved_gui.replace("## Variações aprovadas", "## Contratos de componentes\n\n"
                                           f"| Contrato |\n|---|\n{link}\n\n## Variações aprovadas")
        self.publish({"gui.md": approved_gui, "components/text-field.md": component["components/text-field.md"]},
                     updated["revision"])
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
        self.publish(self.textual_documents(["gui", "emails"], components=("text-field",)))
        checks = self.all_checks("gui") + self.all_checks("emails")
        checks.append(self.check("gui", "gui.text-input", capability="contrato"))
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
        docs = self.textual_documents(["gui", "console"], components=("data-table",))
        omitted = BASIC_COMPONENT_RULES - {"gui.data-table"}
        for rule in omitted:
            docs["gui.md"] = docs["gui.md"].replace(f"| {rule} | adopted | required |",
                f"| {rule} | n/a | required | O componente está fora do escopo desta interface. ")
        self.publish(docs)
        plan = self.write_plan("| gui | NEW | Tabela interativa |\n")
        self.assertFalse(standards.gate(self.root, plan)["blocked"])

        checks = [check for check in self.all_checks("gui") if check["rule_id"] not in omitted]
        checks.extend(self.all_checks("console"))
        checks.append(self.check("gui", "gui.data-table", capability="contrato"))
        for check in checks:
            if check["rule_id"] == "gui.data-table":
                check.update(state="nonconforming", evidence="O comando anuncia a consulta e marca apenas a página.")
        report = standards.audit(self.root, {"scope": "Marcação em uma tabela paginada", "channels": ["gui", "console"],
            "checks": checks}, save=False)
        self.assertEqual(report["blocking_count"], 1)
        self.assertEqual([(finding["channel"], finding["rule_id"]) for finding in report["findings"]],
                         [("gui", "gui.data-table")])

    def test_v9_extends_only_appearance(self):
        prior_catalog = standards.catalog(8)
        current_catalog = standards.catalog(9)
        prior_rules = {rule["id"]: rule for rule in prior_catalog["rules"]}
        current_rules = {rule["id"]: rule for rule in current_catalog["rules"]}
        self.assertEqual(current_catalog["components"], prior_catalog["components"])
        self.assertEqual(current_rules.keys(), prior_rules.keys())
        self.assertEqual([code for code in current_rules if current_rules[code] != prior_rules[code]], ["gui.appearance"])
        self.assertIn("falha de armazenamento", standards.draft(["gui"], version=9)["gui.md"])

    def test_upgrade_publishes_filter_contract_and_preserves_existing_components(self):
        prior_catalog = standards.catalog(9)
        current_catalog = standards.catalog(10)
        self.assertEqual(current_catalog["components"], {**prior_catalog["components"], "filter": "Busca e filtros"})
        self.assertEqual(current_catalog["rules"][:-1], prior_catalog["rules"])
        self.assertEqual(current_catalog["rules"][-1]["id"], "gui.filter")

        old_documents = self.textual_documents(["gui"], version=9, components=("data-table",))
        for name, contents in old_documents.items():
            path = self.curated / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(contents, encoding="utf-8")
        prior = standards.validate(self.root)
        self.assertEqual(prior["catalog_version"], 9)

        documents = self.textual_documents(["gui"], components=("data-table", "filter"))
        component = "components/filter.md"
        self.assertIn("[Busca e filtros](components/filter.md)", documents["gui.md"])
        for modality in ("Busca simples", "Busca textual com sintaxe", "Filtro estruturado"):
            self.assertIn(f"### {modality}", documents[component])
        documents[component] += ("| gui.filter | rascunho-invalido | unverified | Preserve os resultados anteriores. | "
                                 "Deixe um intervalo incompleto. | Falta execução. |\n")
        update = {name: documents[name] for name in ("foundation.md", "messages.md", "gui.md", component)}
        published = self.publish(update, prior["revision"])
        self.assertEqual(published["catalog_version"], standards.VERSION)
        path = (standards.BASE / component).as_posix()
        self.assertEqual(set(published["artifact_paths"]) - set(prior["artifact_paths"]), {path})
        decisions = published["decisions"]["gui.md"]
        unchanged = {code: decision for code, decision in prior["decisions"]["gui.md"].items()
                     if code != "gui.responsive"}
        self.assertEqual({code: decisions[code] for code in unchanged}, unchanged)
        self.assertEqual((self.curated / "components/data-table.md").read_text(encoding="utf-8"),
                         old_documents["components/data-table.md"])

        checks = self.all_checks("gui") + [self.check("gui", "gui.data-table", capability="contrato"),
                                          self.check("gui", "gui.filter", capability="contrato")]
        report = standards.audit(self.root, {"scope": "Busca na grade", "channels": ["gui"], "checks": checks}, save=False)
        self.assertEqual(report["blocking_count"], 1)
        self.assertEqual({(item["rule_id"], item["capability"], item["state"]) for item in report["findings"]},
                         {("gui.filter", "rascunho-invalido", "unverified")})

    def test_v10_draft_only_enables_filter_for_the_gui_of_the_current_catalog(self):
        self.assertNotIn("components/filter.md", standards.draft(["gui"]))
        for channels, version in ((["gui"], 9), (["console"], 10)):
            with self.subTest(channels=channels, version=version):
                with self.assertRaisesRegex(ValueError, "componentes únicos do catálogo"):
                    standards.draft(channels, version=version, components=("filter",))

    def test_v11_routes_language_selection_and_keeps_loading_in_gui(self):
        prior = standards.catalog(10)
        current = standards.catalog(11)
        self.assertEqual(current["components"], {**prior["components"], "language-selection": "Seleção de idioma"})
        self.assertEqual(current["rules"][:-2], prior["rules"])
        self.assertEqual([rule["id"] for rule in current["rules"][-2:]], ["gui.language-selection", "gui.loading"])

        console = standards.draft(["console"])
        self.assertNotIn("gui.loading", "".join(console.values()))
        self.assertNotIn("gui.language-selection", "".join(console.values()))
        with self.assertRaisesRegex(ValueError, "componentes únicos do catálogo"):
            standards.draft(["gui"], version=10, components=("language-selection",))

        document = "components/language-selection.md"
        draft = standards.draft(["gui"], components=("language-selection",))
        self.assertIn(f"[Seleção de idioma]({document})", draft["gui.md"])
        self.assertIn("tooltip obrigatório", draft["gui.md"])
        self.assertIn("`gui.language-selection`", draft[document])

        documents = self.textual_documents(["gui"], components=("language-selection",))
        with self.assertRaisesRegex(ValueError, "Documento aplicável ausente"):
            self.publish({name: contents for name, contents in documents.items() if name != document})
        result = self.publish(documents)
        self.assertIn((standards.BASE / document).as_posix(), result["artifact_paths"])
        self.assertEqual(result["decisions"]["gui.md"]["gui.loading"]["state"], "adopted")
        self.assertNotIn("components/loading.md", "\n".join(result["artifact_paths"]))

    def test_v11_audits_loading_and_language_selection_as_independent_rules(self):
        self.publish(self.textual_documents(["gui"], components=("language-selection",)))
        checks = self.all_checks("gui")
        for check in checks:
            if check["rule_id"] == "gui.loading":
                check.update(state="nonconforming", evidence="O botão desabilitado perdeu a dica e mudou de largura.")
        checks.append(self.check("gui", "gui.language-selection", capability="contrato"))
        report = standards.audit(self.root, {"scope": "Barra superior", "channels": ["gui"], "checks": checks}, save=False)
        self.assertEqual(report["blocking_count"], 1)
        self.assertEqual([(finding["rule_id"], finding["state"]) for finding in report["findings"]],
                         [("gui.loading", "nonconforming")])

    def test_v12_routes_message_dialogs_only_for_gui(self):
        prior = standards.catalog(11)
        current = standards.catalog(12)
        self.assertEqual(current["components"], {**prior["components"], "message-dialogs": "Diálogos de mensagem"})
        self.assertEqual(current["rules"][:-1], prior["rules"])
        self.assertEqual(current["rules"][-1]["id"], "gui.message-dialogs")

        document = "components/message-dialogs.md"
        self.assertNotIn(document, standards.draft(["gui"]))
        self.assertNotIn("gui.message-dialogs", "".join(standards.draft(["console"]).values()))
        for channels, version in ((["gui"], 11), (["console"], 12)):
            with self.subTest(channels=channels, version=version):
                with self.assertRaisesRegex(ValueError, "componentes únicos do catálogo"):
                    standards.draft(channels, version=version, components=("message-dialogs",))

        draft = standards.draft(["gui"], components=("message-dialogs",))
        self.assertIn(f"[Diálogos de mensagem]({document})", draft["gui.md"])
        self.assertIn("| gui.message-dialogs | pending | required |", draft["gui.md"])
        self.assertIn("`gui.message-dialogs`", draft[document])
        self.assertIn("### Foco, atalhos e fila", draft[document])

    def test_v12_publishes_and_audits_message_dialog_capabilities(self):
        rule = "gui.message-dialogs"
        document = "components/message-dialogs.md"
        documents = self.textual_documents(["gui"], components=("message-dialogs",))
        documents[document] = documents[document].replace("| contrato |", "| retorno-de-foco |") + (
            "| gui.message-dialogs | cancelamento-seguro | confirmed | Escape cancela. | "
            "Pressione Escape na confirmação de exclusão. | Demonstração registrada. |\n")
        without_component = {name: content for name, content in documents.items() if name != document}
        with self.assertRaisesRegex(ValueError, "Documento aplicável ausente: components/message-dialogs\\.md"):
            self.publish(without_component)

        result = self.publish(documents)
        path = (standards.BASE / document).as_posix()
        self.assertIn(path, result["artifact_paths"])
        self.assertEqual([item["capability"] for item in result["component_capabilities"][path]],
                         ["retorno-de-foco", "cancelamento-seguro"])
        checks = [*self.all_checks("gui"), self.check("gui", rule, capability="retorno-de-foco"),
                  self.check("gui", rule, "nonconforming", "Escape disparou a exclusão.",
                             capability="cancelamento-seguro")]
        payload = {"scope": "Diálogo de exclusão", "channels": ["gui"], "checks": checks}
        report = standards.audit(self.root, payload, save=False)
        self.assertEqual(report["blocking_count"], 1)
        self.assertEqual([(item["rule_id"], item["capability"], item["state"]) for item in report["findings"]],
                         [(rule, "cancelamento-seguro", "nonconforming")])

    def test_v13_routes_toast_messages_only_for_gui(self):
        prior = standards.catalog(12)
        current = standards.catalog(13)
        self.assertEqual(current["components"], {**prior["components"], "toast-messages": "Mensagens toast"})
        self.assertEqual(current["rules"][:-1], prior["rules"])
        self.assertEqual(current["rules"][-1]["id"], "gui.toast-messages")

        document = "components/toast-messages.md"
        self.assertNotIn(document, standards.draft(["gui"]))
        self.assertNotIn("gui.toast-messages", "".join(standards.draft(["notifications"]).values()))
        for channels, version in ((["gui"], 12), (["notifications"], 13)):
            with self.subTest(channels=channels, version=version):
                with self.assertRaisesRegex(ValueError, "componentes únicos do catálogo"):
                    standards.draft(channels, version=version, components=("toast-messages",))

        draft = standards.draft(["gui"], components=("toast-messages",))
        self.assertIn(f"[Mensagens toast]({document})", draft["gui.md"])
        self.assertIn("| gui.toast-messages | pending | required |", draft["gui.md"])
        self.assertIn("`gui.toast-messages`", draft[document])
        self.assertIn("### Duração, fila e fechamento", draft[document])

    def test_v13_requires_toast_contract_and_audits_lifecycle_separately_from_success(self):
        rule = "gui.toast-messages"
        document = "components/toast-messages.md"
        documents = self.textual_documents(["gui"], components=("toast-messages",))
        documents[document] = documents[document].replace("| contrato |", "| sucesso-confirmado |") + (
            "| gui.toast-messages | permanencia-minima | confirmed | Conte três segundos após a entrada. | "
            "Interaja durante a permanência mínima. | Demonstração registrada. |\n")
        without_component = {name: content for name, content in documents.items() if name != document}
        with self.assertRaisesRegex(ValueError, "Documento aplicável ausente: components/toast-messages\\.md"):
            self.publish(without_component)

        result = self.publish(documents)
        path = (standards.BASE / document).as_posix()
        self.assertIn(path, result["artifact_paths"])
        self.assertEqual([item["capability"] for item in result["component_capabilities"][path]],
                         ["sucesso-confirmado", "permanencia-minima"])
        checks = [*self.all_checks("gui"),
                  self.check("gui", rule, evidence="O toast apareceu após o salvamento confirmado.",
                             capability="sucesso-confirmado"),
                  self.check("gui", rule, "nonconforming", "O toast fechou um segundo após a entrada.",
                             capability="permanencia-minima")]
        report = standards.audit(self.root, {"scope": "Feedback de salvamento", "channels": ["gui"], "checks": checks},
                                 save=False)
        self.assertEqual(report["blocking_count"], 1)
        self.assertEqual([(item["rule_id"], item["capability"], item["state"]) for item in report["findings"]],
                         [(rule, "permanencia-minima", "nonconforming")])

    def test_v14_drafts_project_layout_catalog_only_when_selected_for_gui(self):
        prior = standards.catalog(13)
        current = standards.catalog(14)
        self.assertEqual(current["components"], {**prior["components"], "layouts": "Catálogo de layouts"})
        self.assertEqual(current["rules"][:-1], prior["rules"])
        self.assertEqual(current["rules"][-1]["id"], "gui.layout-composition")

        document = "components/layouts.md"
        self.assertNotIn(document, standards.draft(["gui"]))
        self.assertNotIn("gui.layout-composition", "".join(standards.draft(["console"]).values()))
        for channels, version in ((["gui"], 13), (["console"], 14)):
            with self.subTest(channels=channels, version=version):
                with self.assertRaisesRegex(ValueError, "componentes únicos do catálogo"):
                    standards.draft(channels, version=version, components=("layouts",))

        draft = standards.draft(["gui"], components=("layouts",))
        self.assertIn(f"[Catálogo de layouts]({document})", draft["gui.md"])
        self.assertIn("| gui.layout-composition | pending | required |", draft["gui.md"])
        self.assertIn("## Índice de layouts", draft[document])
        self.assertIn("## Fichas de layout", draft[document])

    def test_v14_can_share_layouts_without_changing_navigation_decisions(self):
        initial = self.publish(self.textual_documents(["gui"]))
        self.assertEqual(initial["decisions"]["gui.md"]["gui.layout-composition"]["state"], "n/a")
        document = "components/layouts.md"
        path = (standards.BASE / document).as_posix()
        self.assertNotIn(path, initial["artifact_paths"])

        documents = self.textual_documents(["gui"], components=("layouts",))
        documents[document] = documents[document].replace(
            "## Fichas de layout",
            "| [Triagem em painéis](#triagem-em-paineis) | Revisar solicitações | SURF-WEB | planned | Plano aprovado |\n\n"
            "## Fichas de layout").replace("### identificador-do-layout", "### triagem-em-paineis")
        documents[document] = documents[document].replace("| contrato |", "| ordem-de-leitura |") + (
            "| gui.layout-composition | painel-opcional | planned | Recolha a região vazia. | "
            "Abra a listagem sem seleção. | Roteiro de validação. |\n")
        with self.assertRaisesRegex(ValueError, r"Documento aplicável ausente: components/layouts\.md"):
            self.publish({"gui.md": documents["gui.md"]}, initial["revision"])

        result = self.publish({"gui.md": documents["gui.md"], document: documents[document]}, initial["revision"])
        self.assertIn(path, result["artifact_paths"])
        self.assertEqual((self.root / path).read_text(encoding="utf-8"), documents[document])
        for code in ("gui.page-layout", "gui.responsive"):
            self.assertEqual(result["decisions"]["gui.md"][code], initial["decisions"]["gui.md"][code])
        self.assertEqual([item["capability"] for item in result["component_capabilities"][path]],
                         ["ordem-de-leitura", "painel-opcional"])
        checks = [*self.all_checks("gui"), self.check("gui", "gui.layout-composition", capability="ordem-de-leitura")]
        audit = standards.audit(self.root, {"scope": "Listagem operacional", "channels": ["gui"], "checks": checks},
                                save=False)
        self.assertEqual(audit["blocking_count"], 1)
        self.assertEqual([(item["rule_id"], item["capability"], item["state"]) for item in audit["findings"]],
                         [("gui.layout-composition", "painel-opcional", "unverified")])

    def test_v15_drafts_base_window_only_when_selected_for_gui(self):
        rule = "gui.base-window"
        document = "components/base-window.md"
        prior = standards.catalog(14)
        current = standards.catalog(15)
        self.assertEqual(current["components"], {**prior["components"], "base-window": "Janela Base"})
        self.assertEqual(current["rules"][:-1], prior["rules"])
        self.assertEqual(current["rules"][-1]["id"], rule)

        self.assertNotIn(document, standards.draft(["gui"], components=("layouts",)))
        self.assertNotIn(rule, "".join(standards.draft(["console"]).values()))
        for channels, version in ((["gui"], 14), (["console"], 15)):
            with self.subTest(channels=channels, version=version):
                with self.assertRaisesRegex(ValueError, "componentes únicos do catálogo"):
                    standards.draft(channels, version=version, components=("base-window",))

        draft = standards.draft(["gui"], components=("layouts", "base-window"))
        self.assertIn(f"[Janela Base]({document})", draft["gui.md"])
        self.assertIn(f"| {rule} | pending | required |", draft["gui.md"])
        self.assertIn("[Catálogo de layouts](components/layouts.md)", draft["gui.md"])
        self.assertIn(f"`{rule}`", draft[document])
        self.assertIn("### Fechamento e proteção do trabalho", draft[document])

    def test_v15_publishes_base_window_with_an_existing_layout_and_audits_protection(self):
        rule = "gui.base-window"
        document = "components/base-window.md"
        layout = "components/layouts.md"
        documents = self.textual_documents(["gui"], components=("layouts",))
        initial = self.publish(documents)
        path = (standards.BASE / document).as_posix()
        self.assertEqual(initial["decisions"]["gui.md"][rule]["state"], "n/a")
        self.assertNotIn(path, initial["artifact_paths"])

        adopted = self.textual_documents(["gui"], components=("layouts", "base-window"))
        adopted[document] = adopted[document].replace("| contrato |", "| foco-ao-alternar |") + (
            "| gui.base-window | descarte-revalidado | confirmed | Revalide a revisão antes de descartar. | "
            "Edite novamente durante a confirmação. | Roteiro executado. |\n")
        with self.assertRaisesRegex(ValueError, r"Documento aplicável ausente: components/base-window\.md"):
            self.publish({"gui.md": adopted["gui.md"]}, initial["revision"])

        result = self.publish({"gui.md": adopted["gui.md"], document: adopted[document]}, initial["revision"])
        self.assertEqual(set(result["artifact_paths"]) - set(initial["artifact_paths"]), {path})
        self.assertEqual((self.curated / layout).read_text(encoding="utf-8"), documents[layout])
        self.assertEqual(result["decisions"]["gui.md"]["gui.layout-composition"],
                         initial["decisions"]["gui.md"]["gui.layout-composition"])
        self.assertEqual([item["capability"] for item in result["component_capabilities"][path]],
                         ["foco-ao-alternar", "descarte-revalidado"])
        checks = [*self.all_checks("gui"), self.check("gui", "gui.layout-composition", capability="contrato"),
                  self.check("gui", rule, capability="foco-ao-alternar"),
                  self.check("gui", rule, "nonconforming", "A confirmação anterior descartou uma edição posterior.",
                             capability="descarte-revalidado")]
        audit = standards.audit(self.root, {"scope": "Alternância e fechamento", "channels": ["gui"], "checks": checks},
                                save=False)
        self.assertEqual(audit["blocking_count"], 1)
        self.assertEqual([(item["rule_id"], item["capability"], item["state"]) for item in audit["findings"]],
                         [(rule, "descarte-revalidado", "nonconforming")])

    def test_v17_drafts_listing_screen_only_when_selected_for_gui(self):
        rule = "gui.listing-screen"
        document = "components/listing-screen.md"
        prior = standards.catalog(16)
        current = standards.catalog(17)
        self.assertEqual(current["components"], {**prior["components"], "listing-screen": "Tela de listagem"})
        self.assertEqual(current["rules"][:-1], prior["rules"])
        self.assertEqual(current["rules"][-1]["id"], rule)

        default_gui = standards.draft(["gui"])
        self.assertNotIn(document, default_gui)
        self.assertNotIn(f"]({document})", default_gui["gui.md"])
        self.assertNotIn(rule, "".join(standards.draft(["console"]).values()))
        for channels, version in ((["gui"], 16), (["console"], 17)):
            with self.subTest(channels=channels, version=version):
                with self.assertRaisesRegex(ValueError, "componentes únicos do catálogo"):
                    standards.draft(channels, version=version, components=("listing-screen",))

        draft = standards.draft(["gui"], components=("listing-screen",))
        self.assertIn(f"[Tela de listagem]({document})", draft["gui.md"])
        self.assertIn(f"| {rule} | pending | required |", draft["gui.md"])
        self.assertIn(f"`{rule}`", draft[document])
        self.assertIn("## Comandos, confirmação e resultado", draft[document])
        self.assertIn("## Capacidades", draft[document])
        self.assertNotIn("components/base-window.md", draft)
        self.assertNotIn("components/layouts.md", draft)

    def test_v17_publishes_listing_screen_with_layout_and_audits_replaced_targets(self):
        rule = "gui.listing-screen"
        document = "components/listing-screen.md"
        layout = "components/layouts.md"
        existing = self.textual_documents(["gui"], components=("layouts",))
        initial = self.publish(existing)
        self.assertEqual(initial["decisions"]["gui.md"][rule]["state"], "n/a")
        path = (standards.BASE / document).as_posix()
        self.assertNotIn(path, initial["artifact_paths"])

        adopted = self.textual_documents(["gui"], components=("layouts", "listing-screen"))
        adopted[document] = adopted[document].replace("| contrato |", "| alcance-da-marcacao |") + (
            "| gui.listing-screen | alvos-revalidados | confirmed | Vincule a confirmação aos IDs e ao contexto. | "
            "Troque um alvo durante a confirmação mantendo a contagem. | Roteiro executado. |\n")
        with self.assertRaisesRegex(ValueError, r"Documento aplicável ausente: components/listing-screen\.md"):
            self.publish({"gui.md": adopted["gui.md"]}, initial["revision"])

        result = self.publish({"gui.md": adopted["gui.md"], document: adopted[document]}, initial["revision"])
        self.assertEqual(set(result["artifact_paths"]) - set(initial["artifact_paths"]), {path})
        self.assertEqual((self.curated / layout).read_text(encoding="utf-8"), existing[layout])
        self.assertEqual(result["decisions"]["gui.md"]["gui.base-window"]["state"], "n/a")
        self.assertEqual([item["capability"] for item in result["component_capabilities"][path]],
                         ["alcance-da-marcacao", "alvos-revalidados"])
        checks = [*self.all_checks("gui"), self.check("gui", "gui.layout-composition", capability="contrato"),
                  self.check("gui", rule, capability="alcance-da-marcacao"),
                  self.check("gui", rule, "nonconforming", "A troca de um alvo manteve a contagem e a ação prosseguiu.",
                             capability="alvos-revalidados")]
        audit = standards.audit(self.root, {"scope": "Seleção e confirmação", "channels": ["gui"], "checks": checks},
                                save=False)
        self.assertEqual(audit["blocking_count"], 1)
        self.assertEqual([(item["rule_id"], item["capability"], item["state"]) for item in audit["findings"]],
                         [(rule, "alvos-revalidados", "nonconforming")])

    def test_v18_drafts_double_click_priority_for_listing_screen_only(self):
        rule_id = "gui.listing-screen"
        prior = standards.catalog(17)
        current = standards.catalog(18)
        self.assertEqual(current["components"], prior["components"])
        self.assertEqual([rule for rule in current["rules"] if rule["id"] != rule_id],
                         [rule for rule in prior["rules"] if rule["id"] != rule_id])
        recommendation = next(rule["recommendation"] for rule in current["rules"] if rule["id"] == rule_id)
        self.assertRegex(recommendation, r"[Dd]uplo clique.*Alterar.*Consultar")

        components = ("listing-screen", "picker")
        prior_draft = standards.draft(["gui"], version=17, components=components)
        current_draft = standards.draft(["gui"], version=18, components=components)
        prior_row = next(line for line in prior_draft["gui.md"].splitlines() if line.startswith(f"| {rule_id} |"))
        current_row = next(line for line in current_draft["gui.md"].splitlines() if line.startswith(f"| {rule_id} |"))
        self.assertNotIn("duplo clique", prior_row.lower())
        self.assertIn(recommendation, current_row)
        self.assertEqual(current_draft["components/picker.md"], prior_draft["components/picker.md"])

    def test_v19_drafts_registration_screen_only_when_selected_for_gui(self):
        rule = "gui.registration-screen"
        document = "components/registration-screen.md"
        prior = standards.catalog(18)
        current = standards.catalog(19)
        self.assertEqual(current["components"], {**prior["components"], "registration-screen": "Tela de Cadastro"})
        self.assertEqual(current["rules"][:-1], prior["rules"])
        self.assertEqual(current["rules"][-1]["id"], rule)

        default_gui = standards.draft(["gui"], version=19)
        self.assertNotIn(document, default_gui)
        self.assertNotIn(f"]({document})", default_gui["gui.md"])
        self.assertNotIn(rule, "".join(standards.draft(["console"], version=19).values()))
        for channels, version in ((["gui"], 18), (["console"], 19)):
            with self.subTest(channels=channels, version=version):
                with self.assertRaisesRegex(ValueError, "componentes únicos do catálogo"):
                    standards.draft(channels, version=version, components=("registration-screen",))

        draft = standards.draft(["gui"], version=19, components=("registration-screen",))
        self.assertIn(f"[Tela de Cadastro]({document})", draft["gui.md"])
        self.assertIn(f"| {rule} | pending | required |", draft["gui.md"])
        self.assertIn(f"`{rule}`", draft[document])
        self.assertIn("## Capacidades", draft[document])
        self.assertEqual(set(draft) - set(default_gui), {document})

    def test_v19_publishes_registration_screen_with_existing_listing_and_audits_read_mode(self):
        rule = "gui.registration-screen"
        document = "components/registration-screen.md"
        listing_rule = "gui.listing-screen"
        listing = "components/listing-screen.md"
        existing = self.textual_documents(["gui"], version=18, components=("listing-screen",))
        existing[listing] = existing[listing].replace("| contrato |", "| ativacao-da-linha |")
        for name, contents in existing.items():
            path = self.curated / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(contents, encoding="utf-8")
        initial = standards.validate(self.root)
        self.assertEqual(initial["catalog_version"], 18)
        listing_decision = initial["decisions"]["gui.md"][listing_rule]
        self.assertRegex(listing_decision["decision"], r"[Dd]uplo clique.*Alterar.*Consultar")
        snapshot = self.files()

        adopted = self.textual_documents(["gui"], components=("listing-screen", "registration-screen"))
        adopted[document] = adopted[document].replace("| contrato |", "| preservacao-do-rascunho |") + (
            "| gui.registration-screen | consulta-sem-submissao | confirmed | "
            "Bloqueie a submissão no modo Consultar. | Tente gravar pelo atalho. | Roteiro executado. |\n")
        update = {name: adopted[name] for name in ("foundation.md", "gui.md")}
        with self.assertRaisesRegex(ValueError, r"Documento aplicável ausente: components/registration-screen\.md"):
            self.publish(update, initial["revision"])
        self.assertEqual(self.files(), snapshot)

        result = self.publish({**update, document: adopted[document]}, initial["revision"])
        self.assertEqual(result["catalog_version"], standards.VERSION)
        registration_path = (standards.BASE / document).as_posix()
        listing_path = (standards.BASE / listing).as_posix()
        self.assertEqual(set(result["artifact_paths"]) - set(initial["artifact_paths"]), {registration_path})
        self.assertEqual((self.root / listing_path).read_bytes(), snapshot[listing_path])
        self.assertEqual(result["decisions"]["gui.md"][listing_rule], listing_decision)
        self.assertEqual(result["component_capabilities"][listing_path], initial["component_capabilities"][listing_path])

        checks = [
            *self.all_checks("gui"),
            self.check("gui", listing_rule, capability="ativacao-da-linha"),
            self.check("gui", rule, capability="preservacao-do-rascunho"),
            self.check("gui", rule, "nonconforming", "O atalho gravou o registro no modo Consultar.",
                       capability="consulta-sem-submissao"),
        ]
        audit = standards.audit(self.root, {"scope": "Tela de Cadastro", "channels": ["gui"], "checks": checks},
                                save=False)
        self.assertEqual(audit["blocking_count"], 1)
        finding, = audit["findings"]
        self.assertEqual((finding["rule_id"], finding["capability"], finding["state"]),
                         (rule, "consulta-sem-submissao", "nonconforming"))

    def test_v20_drafts_registration_management_only_when_selected_for_gui(self):
        component = "registration-management"
        rule = "gui.registration-management"
        document = "components/registration-management.md"
        prior = standards.catalog(19)
        current = standards.catalog(20)
        self.assertEqual(current["components"], {**prior["components"], component: "Gestão de Cadastros"})
        self.assertEqual(current["rules"][:-1], prior["rules"])
        self.assertEqual(current["rules"][-1]["id"], rule)

        default_gui = standards.draft(["gui"], version=20)
        self.assertNotIn(document, default_gui)
        self.assertNotIn(f"]({document})", default_gui["gui.md"])
        self.assertNotIn(rule, "".join(standards.draft(["console"], version=20).values()))
        for channels, version in ((["gui"], 19), (["console"], 20)):
            with self.subTest(channels=channels, version=version):
                with self.assertRaisesRegex(ValueError, "componentes únicos do catálogo"):
                    standards.draft(channels, version=version, components=(component,))

        draft = standards.draft(["gui"], version=20, components=(component,))
        self.assertEqual(set(draft) - set(default_gui), {document})
        self.assertIn(f"[Gestão de Cadastros]({document})", draft["gui.md"])
        self.assertIn(f"| {rule} | pending | required |", draft["gui.md"])
        self.assertIn(f"`{rule}`", draft[document])
        self.assertIn("## Saída e retorno à listagem", draft[document])
        self.assertIn("## Capacidades", draft[document])

    def test_v20_publishes_registration_management_and_audits_failed_list_refresh(self):
        rule = "gui.registration-management"
        document = "components/registration-management.md"
        screens = ("listing-screen", "registration-screen")
        existing = self.textual_documents(["gui"], version=19, components=screens)
        for name, contents in existing.items():
            path = self.curated / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(contents, encoding="utf-8")
        initial = standards.validate(self.root)
        self.assertEqual(initial["status"], "valid")
        self.assertEqual(initial["catalog_version"], 19)
        snapshot = self.files()

        adopted = self.textual_documents(["gui"], components=(*screens, "registration-management"))
        adopted[document] = adopted[document].replace("| contrato |", "| duplicacao-com-novas-identidades |") + (
            "| gui.registration-management | retorno-apos-gravacao | confirmed | "
            "Repita apenas a consulta se a lista falhar após a gravação confirmada. | "
            "Simule falha na atualização da lista. | Roteiro executado. |\n")
        update = {name: adopted[name] for name in ("foundation.md", "gui.md")}
        with self.assertRaisesRegex(ValueError, r"Documento aplicável ausente: components/registration-management\.md"):
            self.publish(update, initial["revision"])
        self.assertEqual(self.files(), snapshot)

        result = self.publish({**update, document: adopted[document]}, initial["revision"])
        self.assertEqual(result["catalog_version"], standards.VERSION)
        self.assertEqual(set(result["artifact_paths"]) - set(initial["artifact_paths"]),
                         {(standards.BASE / document).as_posix()})
        for component in screens:
            with self.subTest(component=component):
                path = (standards.BASE / "components" / f"{component}.md").as_posix()
                self.assertEqual((self.root / path).read_bytes(), snapshot[path])
                self.assertEqual(result["component_capabilities"][path], initial["component_capabilities"][path])
                code = f"gui.{component}"
                self.assertEqual(result["decisions"]["gui.md"][code], initial["decisions"]["gui.md"][code])

        checks = [
            *self.all_checks("gui"),
            *(self.check("gui", f"gui.{component}", capability="contrato") for component in screens),
            self.check("gui", rule, capability="duplicacao-com-novas-identidades"),
            self.check("gui", rule, "nonconforming", "A atualização da lista falhou e a pessoa repetiu a gravação.",
                       capability="retorno-apos-gravacao"),
        ]
        audit = standards.audit(self.root, {"scope": "Gestão de Cadastros", "channels": ["gui"], "checks": checks},
                                save=False)
        self.assertEqual(audit["blocking_count"], 1)
        self.assertEqual([(finding["rule_id"], finding["capability"], finding["state"]) for finding in audit["findings"]],
                         [(rule, "retorno-apos-gravacao", "nonconforming")])

    def test_v21_drafts_responsive_policy_in_gui_without_new_artifacts(self):
        rule = "gui.responsive"
        previous = standards.catalog(20)
        current = standards.catalog(21)
        previous_rules = {item["id"]: item for item in previous["rules"]}
        current_rules = {item["id"]: item for item in current["rules"]}
        self.assertEqual(current["components"], previous["components"])
        self.assertEqual(current_rules.keys(), previous_rules.keys())
        self.assertEqual({code for code in current_rules if current_rules[code] != previous_rules[code]}, {rule})

        old_gui = standards.draft(["gui"], version=20)
        draft = standards.draft(["gui"], version=21)
        self.assertEqual(set(draft), set(old_gui))
        gui = draft["gui.md"]
        decision_row = next(line for line in gui.splitlines() if line.startswith(f"| {rule} |"))
        self.assertIn(" | required | ", decision_row)
        self.assertIn(current_rules[rule]["recommendation"], decision_row)
        self.assertIn("teclado virtual", decision_row.lower())

        heading = "## Responsividade e adaptação"
        self.assertIn(heading, gui)
        matrix = gui.partition(f"\n{heading}\n")[2].partition("\n## ")[0].lower()
        self.assertIn("| superfície |", matrix)
        for requirement in ("teclado virtual", "telas", "diálogos", "prompts"):
            self.assertIn(requirement, matrix)
        console = "\n".join(standards.draft(["console"], version=21).values())
        self.assertNotIn(rule, console)
        self.assertNotIn(heading, console)

    def test_v21_publishes_responsive_policy_and_audits_virtual_keyboard_on_the_affected_surface(self):
        rule = "gui.responsive"
        components = ("form", "message-dialogs")
        existing = self.textual_documents(["gui"], version=20, components=components)
        for name, contents in existing.items():
            path = self.curated / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(contents, encoding="utf-8")
        initial = standards.validate(self.root)
        self.assertEqual(initial["status"], "valid")
        self.assertEqual(initial["catalog_version"], 20)
        snapshot = self.files()

        updated = self.textual_documents(["gui"], components=components)
        result = self.publish({name: updated[name] for name in ("foundation.md", "gui.md")}, initial["revision"])
        self.assertEqual(result["catalog_version"], standards.VERSION)
        self.assertEqual(standards.validate(self.root), result)
        self.assertEqual(set(result["artifact_paths"]), set(initial["artifact_paths"]))
        self.assertEqual(result["component_capabilities"], initial["component_capabilities"])
        for path in initial["component_capabilities"]:
            self.assertEqual((self.root / path).read_bytes(), snapshot[path])

        decision = result["decisions"]["gui.md"][rule]
        self.assertIn("teclado virtual", decision["decision"].lower())
        surface = "SURF-CADASTRO-MOVEL"
        evidence = "Com o teclado virtual aberto, o segundo campo do diálogo ficou encoberto mesmo após rolar."
        checks = [dict(check, surface=surface) for check in self.all_checks("gui") if check["rule_id"] != rule]
        checks.extend(self.check("gui", code, capability="contrato", surface=surface)
                      for code in ("gui.form", "gui.form-control", "gui.message-dialogs"))
        checks.append(self.check("gui", rule, "nonconforming", evidence, surface=surface))
        audit = standards.audit(self.root, {"scope": "Preenchimento no celular", "channels": ["gui"],
                                            "surfaces": {"gui": [surface]}, "checks": checks}, save=False)
        self.assertEqual(audit["blocking_count"], 1)
        finding, = audit["findings"]
        self.assertEqual((finding["rule_id"], finding["state"], finding["evidence"]),
                         (rule, "nonconforming", evidence))
        self.assertIn(surface, finding["location"])
        self.assertEqual(finding["recommendation"], decision["verification"])

    def test_v22_drafts_structured_data_matrix_for_gui_and_console(self):
        rule = "foundation.data-formatting"
        prior = standards.catalog(21)
        current = standards.catalog(22)
        prior_rules = {item["id"]: item for item in prior["rules"]}
        current_rules = {item["id"]: item for item in current["rules"]}
        self.assertEqual(current["components"], prior["components"])
        self.assertEqual(current_rules.keys(), prior_rules.keys())
        self.assertEqual({code for code in current_rules if current_rules[code] != prior_rules[code]}, {rule})

        heading = "## Validação e formatação de dados estruturados"
        expected_columns = ["Tipo e canal", "Entradas aceitas", "Normalização", "Valor canônico",
                            "Validação estrutural", "Apresentação", "Casos e evidências"]
        for channel in ("gui", "console"):
            with self.subTest(channel=channel):
                draft = standards.draft([channel], version=22)
                self.assertEqual(set(draft), set(standards.draft([channel], version=21)))
                foundation = draft["foundation.md"]
                self.assertIn("## Formatação e entrada de dados", foundation)
                self.assertIn(heading, foundation)
                matrix = foundation.partition(f"\n{heading}\n")[2].partition("\n## ")[0]
                header = next(line for line in matrix.splitlines() if line.startswith("|"))
                self.assertEqual([cell.strip() for cell in header.strip("|").split("|")], expected_columns)
                decision = next(line for line in foundation.splitlines() if line.startswith(f"| {rule} |"))
                self.assertIn(" | required | ", decision)
                self.assertIn(current_rules[rule]["recommendation"], decision)
                self.assertNotIn(heading, draft[f"{channel}.md"])

    def test_v22_publishes_structured_data_policy_and_audits_truncated_identifier(self):
        rule = "foundation.data-formatting"
        channels = ["gui", "console"]
        existing = self.textual_documents(channels, version=21)
        for name, contents in existing.items():
            path = self.curated / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(contents, encoding="utf-8")
        initial = standards.validate(self.root)
        self.assertEqual(initial["status"], "valid")
        self.assertEqual(initial["catalog_version"], 21)
        snapshot = self.files()

        current = self.textual_documents(channels)
        updated = current["foundation.md"]
        heading = "\n## Validação e formatação de dados estruturados\n"
        before, _, matrix = updated.partition(heading)
        separator = "|---|---|---|---|---|---|---|\n"
        row = ("| Código de peça / gui | `001-A` ou `001A` | Remover o hífen previsto | `001A` | "
               "Três dígitos e uma letra | `001-A` | Rejeitar `001-AA` e preservar o rascunho. |\n")
        self.assertIn(separator, matrix)
        updated = before + heading + matrix.replace(separator, separator + row, 1)
        result = self.publish({"foundation.md": updated, "gui.md": current["gui.md"]}, initial["revision"])
        self.assertEqual(result["catalog_version"], standards.VERSION)
        self.assertEqual(standards.validate(self.root), result)
        self.assertEqual(set(result["artifact_paths"]), set(initial["artifact_paths"]))
        self.assertIn(row, (self.curated / "foundation.md").read_text(encoding="utf-8"))
        published = self.files()
        for path in initial["artifact_paths"]:
            if Path(path).name not in {"foundation.md", "gui.md"}:
                self.assertEqual(published[path], snapshot[path], path)
        for code, prior in initial["decisions"]["gui.md"].items():
            self.assertEqual(result["decisions"]["gui.md"][code], prior)
        decision = result["decisions"]["foundation.md"][rule]
        self.assertNotEqual(decision, initial["decisions"]["foundation.md"][rule])

        evidence = "A interface truncou `001-AA` e transmitiu `001A` como identificador válido."
        checks = [check for check in self.all_checks("gui") if check["rule_id"] != rule]
        checks.extend(self.all_checks("console"))
        checks.append(self.check("gui", rule, "nonconforming", evidence))
        report = standards.audit(self.root, {"scope": "Entrada de código de peça", "channels": channels,
                                             "checks": checks}, save=False)
        self.assertEqual(report["blocking_count"], 1)
        finding, = report["findings"]
        self.assertEqual((finding["channel"], finding["rule_id"], finding["state"], finding["evidence"]),
                         ("gui", rule, "nonconforming", evidence))
        self.assertEqual(finding["recommendation"], decision["verification"])

    def test_v23_embeds_one_usage_guide_in_every_gui_contract_without_extra_files(self):
        previous, current = standards.catalog(22), standards.catalog(23)
        self.assertEqual(current["components"], previous["components"])
        self.assertEqual(current["rules"][:-2], previous["rules"])
        self.assertEqual([item["id"] for item in current["rules"][-2:]],
                         ["gui.component-usage", "gui.component-impact"])
        selected = tuple(current["components"])
        old = standards.draft(["gui"], version=22, components=selected)
        draft = standards.draft(["gui"], version=23, components=selected)
        self.assertEqual(set(draft), set(old))
        heading = "## Manual de uso"
        for name, content in draft.items():
            with self.subTest(document=name):
                self.assertNotIn("{{component_usage}}", content + old[name])
                self.assertNotIn(heading, old[name])
                if name == "components/layouts.md":
                    self.assertEqual(content.count("#### Integração e exemplos"), 1)
                    self.assertNotIn(heading, content)
                elif name == "gui.md" or name.startswith("components/"):
                    self.assertEqual(content.count(heading), 1)
                    self.assertIn("#### API pública", content)
                    self.assertIn("#### Exemplos e variantes", content)
                    self.assertIn("#### Acessibilidade e evidências", content)
                    if name.startswith("components/"):
                        self.assertLess(content.index(heading), content.index("## Capacidades"))
                else:
                    self.assertNotIn(heading, content)
        simple = standards.draft(["gui"], version=23)
        self.assertIn(heading, simple["gui.md"])
        self.assertFalse(any(name.startswith("components/") for name in simple))
        other = standards.draft(["console", "reports", "emails", "notifications"], version=23)
        self.assertNotIn(heading, "".join(other.values()))
        self.assertNotIn("gui.component-", "".join(other.values()))

    def test_v23_upgrade_retains_component_evidence_and_requires_both_gui_decisions(self):
        table = "components/data-table.md"
        existing = self.textual_documents(["gui"], version=22, components=("data-table",))
        existing[table] = existing[table].replace("Demonstração registrada.", "Teste de seleção por teclado.")
        for name, content in existing.items():
            path = self.curated / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        initial = standards.validate(self.root)
        self.assertEqual(initial["catalog_version"], 22)
        snapshot = self.files()
        current = self.textual_documents(["gui"], components=("data-table",))
        with self.assertRaisesRegex(ValueError, "gui.component-impact, gui.component-usage"):
            self.publish({"foundation.md": current["foundation.md"]}, initial["revision"])
        self.assertEqual(self.files(), snapshot)
        guide = current[table].split("## Manual de uso", 1)[1].split("## Capacidades", 1)[0]
        guide = guide.replace("[Nome público do componente]", "Tabela")
        updated = existing[table].replace("## Capacidades", "## Manual de uso" + guide + "## Capacidades")
        result = self.publish({"foundation.md": current["foundation.md"], "gui.md": current["gui.md"],
                               table: updated}, initial["revision"])
        self.assertEqual(standards.validate(self.root), result)
        self.assertEqual(result["catalog_version"], standards.VERSION)
        self.assertEqual(result["artifact_paths"], initial["artifact_paths"])
        self.assertEqual(result["component_capabilities"], initial["component_capabilities"])
        self.assertIn("### Tabela", (self.curated / table).read_text(encoding="utf-8"))

    def test_v23_distinguishes_stale_example_and_unverified_indirect_consumer(self):
        documents = self.textual_documents(["gui"], components=("data-table",))
        documents["gui.md"] += ("\n| gui.component-impact | gui | SURF-SELETOR | required | "
                                "Preserve a seleção única. | Verifique a tabela no seletor. | Contrato aprovado |\n")
        self.publish(documents)
        snapshot = self.files()
        checks = []
        for surface in ("SURF-LISTA", "SURF-SELETOR"):
            for check in self.all_checks("gui"):
                if surface == "SURF-SELETOR" and check["rule_id"] == "gui.component-impact":
                    continue
                if surface == "SURF-LISTA" and check["rule_id"] == "gui.component-usage":
                    check.update(state="nonconforming", evidence="O exemplo usa uma opção removida.")
                checks.append(dict(check, surface=surface))
            checks.append(self.check("gui", "gui.data-table", capability="contrato", surface=surface))
        report = standards.audit(self.root, {"scope": "Mudança da seleção na tabela", "channels": ["gui"],
            "surfaces": {"gui": ["SURF-LISTA", "SURF-SELETOR"]}, "checks": checks}, save=False)
        self.assertEqual(report["blocking_count"], 1)
        self.assertEqual([(item["rule_id"], item["state"], item["blocking"]) for item in report["findings"]],
                         [("gui.component-usage", "nonconforming", False),
                          ("gui.component-impact", "unverified", True)])
        self.assertIn("SURF-SELETOR", report["findings"][1]["location"])
        self.assertEqual(self.files(), snapshot)

    def test_v8_draft_routes_only_selected_gui_components(self):
        draft = standards.draft(["gui"], components=("data-table", "form"))
        self.assertEqual(set(draft), {"foundation.md", "messages.md", "iconography.md", "gui.md",
                                      "components/data-table.md", "components/form.md"})
        self.assertIn("[Tabela de dados](components/data-table.md)", draft["gui.md"])
        self.assertIn("`gui.form`, `gui.form-control`", draft["components/form.md"])
        self.assertIn("gui.form | pending | required", draft["gui.md"])
        for channels, components in ((["console"], ("form",)), (["gui"], ("form", "form")),
                                     (["gui"], ("unknown",)), (["gui"], ("../gui",))):
            with self.subTest(channels=channels, components=components):
                with self.assertRaisesRegex(ValueError, "componentes únicos do catálogo"):
                    standards.draft(channels, components=components)
        self.assertEqual(self.files(), {})

    def test_component_publication_includes_paths_capabilities_and_revision(self):
        documents = self.textual_documents(["gui"], components=("data-table",))
        name = "components/data-table.md"
        documents["gui.md"] = documents["gui.md"].replace("gui.data-table | adopted", "gui.data-table | adjusted")
        published = self.publish(documents)
        path = (standards.BASE / name).as_posix()
        self.assertIn(path, published["artifact_paths"])
        self.assertEqual((self.root / path).read_text(encoding="utf-8"), documents[name])
        self.assertEqual(published["component_capabilities"], {path: [{
            "rule_id": "gui.data-table", "capability": "contrato", "state": "confirmed",
            "decision": "Adote o contrato do catálogo.", "verification": "Execute o cenário da superfície.",
            "evidence": "Demonstração registrada.",
        }]})
        amended = documents[name].replace("Demonstração registrada.", "Execução com a consulta inteira registrada.")
        updated = self.publish({name: amended}, published["revision"])
        self.assertNotEqual(updated["revision"], published["revision"])
        self.assertEqual((self.curated / "gui.md").read_text(encoding="utf-8"), documents["gui.md"])
        with self.assertRaisesRegex(ValueError, "fundação foi alterada"):
            self.publish({name: documents[name]}, published["revision"])
        (self.root / path).unlink()
        self.assertIn(f"Documento aplicável ausente: {name}", standards.validate(self.root)["reason"])

    def test_component_contract_requires_matching_index_and_complete_capability_rows(self):
        documents = self.textual_documents(["gui"], components=("form",))
        name = "components/form.md"
        gui, form = documents["gui.md"], documents[name]
        row = "| [Formulário e controle de formulário](components/form.md) |\n"
        capability = next(line for line in form.splitlines(keepends=True) if line.startswith("| gui.form |"))
        invalid = (
            ({"gui.md": gui.replace(row, "")}, "Vincule os contratos"),
            ({"gui.md": gui.replace(row, row + row)}, "Vínculo de componente inválido"),
            ({"gui.md": gui.replace("(components/form.md)", "(../components/form.md)")}, "Vínculo de componente inválido"),
            ({"gui.md": gui.replace("gui.form | adopted", "gui.form | pending")
              .replace("gui.form-control | adopted", "gui.form-control | n/a")}, "Vínculo de componente inválido"),
            ({name: form.replace(capability, "")}, "Registre as capacidades aplicáveis de gui.form"),
            ({name: form.replace(capability, capability.replace("confirmed", "n/a"))}, "Registre as capacidades aplicáveis de gui.form"),
            ({name: form.replace(capability, capability.replace(" | Demonstração registrada. |", " |"))},
             "tabela de capacidades exige seis colunas"),
            ({name: form.replace(capability, capability + capability)}, "Capacidade inválida ou duplicada"),
            ({name: form.replace(capability, capability.replace("confirmed", "adopted"))}, "Capacidade inválida"),
            ({"components/other.md": form}, "documentos canônicos"),
        )
        for changes, reason in invalid:
            with self.subTest(changes=tuple(changes), reason=reason):
                with self.assertRaisesRegex(ValueError, reason):
                    self.publish({**documents, **changes})
                self.assertEqual(self.files(), {})

    def test_v8_audit_identifies_capabilities_and_preserves_their_distinct_results(self):
        documents = self.textual_documents(["gui"], components=("data-table",))
        name = "components/data-table.md"
        documents[name] = documents[name].replace("| contrato |", "| largura-da-marcacao |") + (
            "| gui.data-table | marcacao-global | confirmed | Marque toda a consulta. | Examine outra página. | Teste do catálogo. |\n"
            "| gui.data-table | ordem-manual | planned | Permita mover itens. | Simule o arraste. | Decisão registrada. |\n"
            "| gui.data-table | modo-informativo | n/a | Apenas tabela interativa. | Inspecione a tela. | Escopo aprovado. |\n")
        self.publish(documents)
        snapshot = self.files()
        generic = self.all_checks("gui")
        checks = [*generic,
                  self.check("gui", "gui.data-table", capability="largura-da-marcacao"),
                  self.check("gui", "gui.data-table", "nonconforming", "O comando marcou só a página.",
                             capability="marcacao-global")]
        payload = {"scope": "Tabela da consulta", "channels": ["gui"], "checks": checks}
        report = standards.audit(self.root, payload, save=False)
        self.assertEqual(report["blocking_count"], 2)
        self.assertEqual([(item["capability"], item["state"], item["recommendation"]) for item in report["findings"]],
                         [("marcacao-global", "nonconforming", "Examine outra página."),
                          ("ordem-manual", "unverified", "Simule o arraste.")])
        self.assertIn("gui/-/gui.data-table/largura-da-marcacao", report["audit_report"])
        self.assertNotIn("modo-informativo", report["audit_report"])
        for invalid in (self.check("gui", "gui.data-table"), checks[-1],
                        self.check("gui", "gui.data-table", capability="modo-informativo")):
            with self.subTest(check=invalid):
                with self.assertRaisesRegex(ValueError, "Verificação inválida ou duplicada"):
                    standards.audit(self.root, {**payload, "checks": [*checks, invalid]}, save=False)
        self.assertEqual(self.files(), snapshot)

    def test_component_publication_respects_nested_curation(self):
        documents = self.textual_documents(["gui"], components=("data-table",))
        directory = self.curated / "components"
        directory.mkdir(parents=True)
        (directory / "AGENTS.md").write_text(
            "Esta pasta está sob curadoria do especialista Outro (`outro-especialista`).\n", encoding="utf-8")
        snapshot = self.files()
        with self.assertRaisesRegex(ValueError, "Curadoria atribuída a outro especialista"):
            self.publish(documents)
        self.assertEqual(self.files(), snapshot)


if __name__ == "__main__":
    unittest.main()
