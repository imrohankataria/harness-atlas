from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "validate_catalog", ROOT / "scripts" / "validate_catalog.py"
)
assert SPEC and SPEC.loader
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class CatalogValidationTests(unittest.TestCase):
    def example_card(self) -> dict:
        return json.loads(
            (ROOT / "examples" / "harness-card.example.json").read_text(
                encoding="utf-8"
            )
        )

    def test_example_card_is_valid(self) -> None:
        card = self.example_card()
        errors = VALIDATOR.validate_card(
            card, ROOT / "data" / "harnesses" / "example-harness.json"
        )
        self.assertEqual(errors, [])

    def test_filename_must_match_slug(self) -> None:
        card = self.example_card()
        errors = VALIDATOR.validate_card(
            card, ROOT / "data" / "harnesses" / "different-name.json"
        )
        self.assertTrue(any("filename must match slug" in error for error in errors))

    def test_unknown_claim_status_fails(self) -> None:
        card = self.example_card()
        card["claims"][0]["status"] = "probably"
        errors = VALIDATOR.validate_card(
            card, ROOT / "data" / "harnesses" / "example-harness.json"
        )
        self.assertTrue(any("invalid evidence status" in error for error in errors))

    def test_empty_catalog_is_valid_during_scaffold(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(VALIDATOR.validate_catalog(Path(directory)), [])


if __name__ == "__main__":
    unittest.main()

