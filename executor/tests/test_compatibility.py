"""Casos de validação compartilhados pelas duas implementações do executor."""

import json
import unittest
from pathlib import Path

from bigheads import BigHeadsExecutor, ExecutionRequest, ExecutorConfig, OutputValidationError


class CompatibilityTests(unittest.TestCase):
    def test_published_discovery(self):
        root = Path(__file__).resolve().parents[2]
        cases = json.loads((root / "compatibility-tests/discovery.json").read_text(encoding="utf-8"))
        executor = BigHeadsExecutor(ExecutorConfig(catalog_paths=(root / "catalog",)))
        call = executor.prepare(ExecutionRequest(
            specialist_id=cases["specialist_id"], work_id=cases["work_id"],
            working_directory=root, inputs=cases["inputs"],
        ))
        self.assertEqual(call.specialist_version, cases["specialist_version"])
        for case in cases["cases"]:
            with self.subTest(case=case["id"]):
                try:
                    actual = call.validate(case["raw_response"])["result"]["status"]
                except OutputValidationError:
                    actual = "OutputValidationError"
                self.assertEqual(actual, case["expected"])
