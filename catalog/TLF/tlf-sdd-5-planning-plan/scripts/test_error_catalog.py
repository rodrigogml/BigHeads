"""Valide pelo executor os artefatos declarados pelo Planning Plan, com o Codex simulado."""

import runpy
import unittest
from pathlib import Path
from unittest.mock import Mock, patch


PACKAGE = Path(__file__).resolve().parents[1]
run = runpy.run_path(str(PACKAGE.parents[2] / "scripts" / "call-specialist.py"))["run"]
FEATURE = "registrar-pedidos"
PLANNING = "docs-tlf/planning"
PLAN = {"path": f"{PLANNING}/{FEATURE}/plan.md", "status": "updated"}
CONTRACT = {"path": f"{PLANNING}/{FEATURE}/contracts/pedidos.md", "status": "created"}
SURFACES = {"path": f"{PLANNING}/interaction-surfaces.md", "status": "unchanged"}
CATALOG = f"{PLANNING}/error-catalog.md"


class ErrorCatalogTest(unittest.TestCase):
    def call(self, artifacts):
        outputs = {
            "plan_path": PLAN["path"], "feature_short_name": FEATURE, "artifacts": artifacts,
            "constitution_status": "PASS", "interface_design_applicability": "REQUIRED",
            "curation_file_created": False,
        }
        response = {
            "result": {"status": "completed", "outcome": "plan_ready", "outputs": outputs},
            "summary": "Plano conferido.",
        }
        request = {
            "specialist_id": PACKAGE.name, "work_id": "planning-plan",
            "inputs": {"project_root": ".", "feature_short_name": FEATURE},
        }
        with patch.dict(run.__globals__, execute_codex=Mock(return_value=response)):
            return run(request, {}, {})["result"]["outputs"]["artifacts"]

    def test_contract_without_shared_error_catalog(self):
        artifacts = [PLAN, CONTRACT, SURFACES]
        self.assertEqual(self.call(artifacts), artifacts)

    def test_shared_error_catalog_alongside_surfaces_and_feature_contract(self):
        for status in ("created", "updated", "unchanged"):
            with self.subTest(status=status):
                artifacts = [PLAN, CONTRACT, SURFACES, {"path": CATALOG, "status": status}]
                self.assertEqual(self.call(artifacts), artifacts)

    def test_invalid_error_catalog_paths(self):
        for path in (
            "docs-tlf/error-catalog.md", "docs-tlf/interaction-standards/error-catalog.md",
            f"{PLANNING}/{FEATURE}/error-catalog.md", f"{PLANNING}/../error-catalog.md",
            f"{PLANNING}/error-catalogXmd", f"{CATALOG}.bak", f"{CATALOG}\n",
        ):
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, "Saída inválida"):
                self.call([PLAN, CONTRACT, SURFACES, {"path": path, "status": "created"}])

    def test_error_catalog_requires_valid_artifact_status(self):
        for artifact in ({"path": CATALOG}, {"path": CATALOG, "status": "deleted"}):
            with self.subTest(artifact=artifact), self.assertRaisesRegex(ValueError, "Saída inválida"):
                self.call([PLAN, CONTRACT, SURFACES, artifact])


if __name__ == "__main__":
    unittest.main()
