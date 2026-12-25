"""Testa as leituras independentes do catálogo real e de pacotes temporários."""

import stat
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from bigheads.catalog import SpecialistCatalog
from bigheads.errors import (
    CatalogError,
    ConfigurationError,
    SpecialistNotFoundError,
    WorkNotFoundError,
)


CATALOG = Path(__file__).resolve().parents[2] / "catalog"
MANIFEST = """\
[specialist]
id = "{slug}"
name = "Revisor"
short_description = "Revisa documentos."
version = 2

[[works]]
id = "review"
category = "documentation"
description = "Revisão de um documento."
startup_prompt = "Revise o documento."

[[works.outcomes]]
id = "approved"
description = "Aprovado."

[[works.outputs]]
id = "report_path"
description = "Local do relatório."
"""


def make_package(directory: Path) -> Path:
    directory.mkdir(parents=True)
    manifest = MANIFEST.format(slug=directory.name)
    (directory / "specialist.toml").write_text(manifest, encoding="utf-8")
    (directory / "specialist.md").write_bytes("# Instruções\r\n".encode())
    for filename in ("input-schema.review.json", "output-schema.json"):
        (directory / filename).write_text('{"type":"object","properties":{}}', encoding="utf-8")
    return directory


class CatalogTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent)
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_published_packages(self):
        catalog = SpecialistCatalog([CATALOG])
        expected = sorted(path.parent.name for path in CATALOG.rglob("specialist.toml"))
        self.assertTrue(expected)
        specialists = catalog.list_specialists()
        self.assertEqual([s.id for s in specialists], expected)
        for specialist in specialists:
            with self.subTest(specialist=specialist.id):
                self.assertTrue(specialist.works)
                files = specialist.directory.glob("input-schema.*.json")
                schemas = {p.name.removeprefix("input-schema.").removesuffix(".json") for p in files}
                self.assertEqual(set(specialist.works), schemas)

    def test_direct_package_without_profile_or_configured_roots(self):
        directory = make_package(self.root / "revisor")
        catalog = SpecialistCatalog(())
        self.assertEqual(catalog.list_specialists(), ())
        specialist = catalog.load_directory(str(directory))
        self.assertEqual(specialist.id, "revisor")
        self.assertEqual(specialist.name, "Revisor")
        self.assertEqual(specialist.description, "Revisa documentos.")
        self.assertEqual(specialist.version, 2)
        self.assertEqual(specialist.directory, directory.resolve())
        self.assertEqual(specialist.profile_path, directory / "profile.png")
        self.assertEqual(specialist.instructions, "# Instruções\r\n")
        work = specialist.get_work("review")
        self.assertEqual(work.id, "review")
        self.assertEqual(work.category, "documentation")
        self.assertEqual(work.description, "Revisão de um documento.")
        self.assertEqual(work.startup_prompt, "Revise o documento.")
        self.assertEqual(work.outcomes, {"approved": "Aprovado."})
        self.assertEqual(work.outputs, {"report_path": "Local do relatório."})
        for key in ("unknown", None):
            with self.subTest(key=key), self.assertRaises(WorkNotFoundError):
                specialist.get_work(key)

    def test_roots_groups_and_dynamic_discovery(self):
        first, second = self.root / "a", self.root / "b"
        group = second / "GRUPO"
        make_package(first / "z")
        (first / "README.md").touch()
        make_package(group / "a")
        make_package(second / "arquivos" / "exemplos" / "fora")
        catalog = SpecialistCatalog([first, str(second), group, group / ".."])
        self.assertEqual([s.id for s in catalog.list_specialists()], ["a", "z"])
        directory = make_package(first / "b")
        (directory / "profile.png").touch()
        manifest = MANIFEST.format(slug="b").split("[[works.outputs]]")[0]
        (directory / "specialist.toml").write_text(manifest, encoding="utf-8-sig")
        self.assertEqual(catalog.get_specialist("b").get_work("review").outputs, {})
        self.assertEqual([s.id for s in catalog.list_specialists()], ["a", "b", "z"])

    def test_schema_and_work_changes_do_not_leak_to_other_reads(self):
        make_package(self.root / "revisor")
        catalog = SpecialistCatalog([self.root])
        one = catalog.get_specialist("revisor")
        one.output_schema["properties"]["temp"] = {}
        one.get_work("review").input_schema["properties"]["temp"] = {}
        two = catalog.list_specialists()[0]
        self.assertEqual(two.output_schema["properties"], {})
        self.assertEqual(two.get_work("review").input_schema["properties"], {})

    def test_duplicate_id_never_resolved_by_search_order(self):
        a = make_package(self.root / "catalog-a" / "revisor")
        b = make_package(self.root / "catalog-b" / "GRUPO" / "revisor")
        catalog = SpecialistCatalog([a.parent, b.parent.parent])
        with self.assertRaises(CatalogError):
            catalog.list_specialists()
        with self.assertRaises(CatalogError):
            catalog.get_specialist("revisor")
        self.assertEqual(catalog.load_directory(b).directory, b)

    def test_configuration_invalid_paths_and_lookup(self):
        for value in (None, [None], [""], ["a\x00b"]):
            with self.subTest(value=value), self.assertRaises(ConfigurationError):
                SpecialistCatalog(value)
        file = self.root / "file"
        file.touch()
        for path in (file, self.root / "missing"):
            with self.subTest(path=path), self.assertRaises(CatalogError):
                SpecialistCatalog(path).list_specialists()
            with self.subTest(path=path), self.assertRaises(CatalogError):
                SpecialistCatalog(()).load_directory(path)
        for key in (None, "", "..", "../revisor", "missing"):
            with self.subTest(key=key), self.assertRaises(SpecialistNotFoundError):
                SpecialistCatalog(str(self.root)).get_specialist(key)

    def test_manifest_and_content_errors(self):
        directory = make_package(self.root / "revisor")
        catalog = SpecialistCatalog([self.root])
        manifest = MANIFEST.format(slug="revisor")
        for invalid in (
            "[",
            manifest.replace("revisor", "other"),
            manifest.replace("review", "../outside"),
            manifest.replace("Revisor", " "),
            manifest.replace("version = 2", "version = true"),
            manifest.split("[[works.outcomes]]")[0],
            manifest + '[[works]]\nid="review"\n',
            manifest + '[[works.outputs]]\nid="report_path"\n',
        ):
            (directory / "specialist.toml").write_text(invalid, encoding="utf-8")
            with self.subTest(invalid=invalid), self.assertRaises(CatalogError):
                catalog.get_specialist("revisor")
        (directory / "specialist.toml").write_text(manifest, encoding="utf-8")
        for file, data in (
            ("specialist.md", b"\n"),
            ("specialist.md", b"\xff"),
            ("output-schema.json", b"[]"),
            ("input-schema.review.json", b'{"type":"unknown"}'),
            ("output-schema.json", b'{"type":"object","type":"number"}'),
        ):
            path = directory / file
            original = path.read_bytes()
            path.write_bytes(data)
            with self.subTest(file=file, data=data), self.assertRaises(CatalogError):
                catalog.get_specialist("revisor")
            path.write_bytes(original)
        (directory / "input-schema.review.json").unlink()
        with self.assertRaises(CatalogError):
            catalog.get_specialist("revisor")

    def test_reject_hard_link_to_instructions(self):
        directory = make_package(self.root / "revisor")
        (self.root / "alias.md").hardlink_to(directory / "specialist.md")
        with self.assertRaises(CatalogError):
            SpecialistCatalog([self.root]).get_specialist("revisor")

    def test_reject_linked_catalog_directories_even_without_symlink_privileges(self):
        for mode, attributes in ((stat.S_IFLNK, 0), (stat.S_IFDIR, stat.FILE_ATTRIBUTE_REPARSE_POINT)):
            linked = SimpleNamespace(st_mode=mode, st_file_attributes=attributes)
            with self.subTest(mode=mode), patch.object(Path, "lstat", return_value=linked):
                with self.assertRaises(CatalogError):
                    SpecialistCatalog([self.root]).list_specialists()
