import tempfile
import unittest
from pathlib import Path

import yaml

from scripts.validate_citation import (
    EXPECTED_PUBLIC_SITE,
    EXPECTED_REPOSITORY,
    EXPECTED_VERSION,
    validate_citation,
)


VALID_CITATION = """cff-version: 1.2.0
message: "If you use IdeaMortem, please cite it as below."
type: dataset
title: "IdeaMortem: 创业点子的死法档案与科技树"
abstract: "A public archive for citation-validator tests."
authors:
  - name: "ResistanceYX"
repository-code: "https://github.com/ResistanceYX/idea-mortem"
url: "https://resistanceyx.github.io/idea-mortem/"
license: "CC-BY-SA-4.0"
version: "v0.2.0"
date-released: "2026-12-04"
keywords:
  - startup-failure
  - knowledge-base
"""


class CitationValidatorTests(unittest.TestCase):
    def make_root(self, content: str | None = VALID_CITATION) -> Path:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        if content is not None:
            (root / "CITATION.cff").write_text(content, encoding="utf-8")
        return root

    def test_valid_citation_matches_current_release_contract(self) -> None:
        root = self.make_root()

        self.assertEqual(validate_citation(root), [])
        data = yaml.safe_load((root / "CITATION.cff").read_text(encoding="utf-8"))
        self.assertEqual(data["version"], EXPECTED_VERSION)
        self.assertEqual(data["repository-code"], EXPECTED_REPOSITORY)
        self.assertEqual(data["url"], EXPECTED_PUBLIC_SITE)

    def test_unquoted_yaml_date_is_accepted_as_iso_date(self) -> None:
        root = self.make_root(VALID_CITATION.replace('date-released: "2026-12-04"', "date-released: 2026-12-04"))

        self.assertEqual(validate_citation(root), [])

    def test_placeholder_and_impossible_dates_are_rejected(self) -> None:
        for value in ("YYYY-MM-DD", "2026-02-30", "2026-12-04T10:00:00Z"):
            with self.subTest(value=value):
                root = self.make_root(VALID_CITATION.replace('"2026-12-04"', f'"{value}"'))
                errors = validate_citation(root)
                self.assertTrue(any("date-released" in error for error in errors))

    def test_release_version_and_public_urls_cannot_drift(self) -> None:
        content = (
            VALID_CITATION.replace(f'version: "{EXPECTED_VERSION}"', 'version: "v0.2.1"')
            .replace(EXPECTED_REPOSITORY, "https://example.com/wrong-repo")
            .replace(EXPECTED_PUBLIC_SITE, "https://example.com/wrong-site")
        )
        root = self.make_root(content)

        errors = validate_citation(root)
        self.assertTrue(any("Release" in error for error in errors))
        self.assertTrue(any("repository-code" in error for error in errors))
        self.assertTrue(any("url" in error for error in errors))

    def test_missing_file_and_malformed_yaml_are_actionable_errors(self) -> None:
        self.assertIn("缺少根目录", validate_citation(self.make_root(None))[0])
        malformed = self.make_root("authors: [\n")
        self.assertIn("无法按 UTF-8 YAML 解析", validate_citation(malformed)[0])


if __name__ == "__main__":
    unittest.main()
