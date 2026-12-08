import importlib.util
import pathlib
import unittest

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "knowledge_indexer.py"
SPEC = importlib.util.spec_from_file_location("knowledge_indexer", MODULE_PATH)
kms = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(kms)


class RepositoryRegistryTests(unittest.TestCase):
    def test_parses_normative_inline_repository_inventory(self):
        fixture = """schema_version: "1.0.0"
count: 2
repositories:
  - {name: canonical-repo, id: ATC-REPO-001, canonical: true, exempt: false}
  - {name: migrated-repo, id: ATC-REPO-002, canonical: false, status: archived, migrated_to: 'canonical-repo/components/x', exempt: false}
"""
        rows = kms.parse_repository_registry(fixture)
        self.assertEqual([row["name"] for row in rows], ["canonical-repo", "migrated-repo"])
        self.assertTrue(rows[0]["canonical"])
        self.assertFalse(rows[1]["canonical"])
        self.assertEqual(rows[1]["migrated_to"], "canonical-repo/components/x")

    def test_rejects_duplicate_repository_names(self):
        fixture = """repositories:
  - {name: same, canonical: true}
  - {name: same, canonical: false}
"""
        with self.assertRaisesRegex(RuntimeError, "Duplicate repository names"):
            kms.parse_repository_registry(fixture)

    def test_rejects_missing_canonical_flag(self):
        fixture = """repositories:
  - {name: missing-flag}
"""
        with self.assertRaisesRegex(RuntimeError, "Invalid repository registry row"):
            kms.parse_repository_registry(fixture)

    def test_source_selection_includes_docs_and_build_manifests(self):
        self.assertTrue(kms.selected_source_path("docs/architecture/overview.md"))
        self.assertTrue(kms.selected_source_path("Cargo.toml"))
        self.assertTrue(kms.selected_source_path("src/README.md"))
        self.assertTrue(kms.selected_source_path(".atc/evidence/evidence.yaml", ".atc/evidence/evidence.yaml"))
        self.assertFalse(kms.selected_source_path("target/debug/binary"))

    def test_stable_slug_is_repeatable_and_safe(self):
        value = "aurora-ai/docs/ARCHITECTURE.md@0123456789abcdef"
        self.assertEqual(kms.stable_slug(value), kms.stable_slug(value))
        self.assertRegex(kms.stable_slug(value), r"^[A-Z0-9-]+$")


if __name__ == "__main__":
    unittest.main()
