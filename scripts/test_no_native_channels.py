from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from scripts import check_no_native_channels


class NativeChannelTombstoneTests(unittest.TestCase):
    def scan(self, text: str) -> list[str]:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "org.yaml"
            path.write_text(text, encoding="utf-8")
            return check_no_native_channels.scan(path)

    def test_rejects_enabled_disabled_empty_and_null_fields(self) -> None:
        for value in ("[]", "null", "[{type: telegram}]", "[{type: discord, enabled: false}]"):
            with self.subTest(value=value):
                self.assertTrue(self.scan(f"workspaces:\n  - name: PM\n    channels: {value}\n"))

    def test_rejects_nested_field_without_disclosing_values(self) -> None:
        findings = self.scan(
            "workspaces:\n  - name: PM\n    children:\n"
            "      - name: Child\n        channels: [{token: must-not-appear}]\n"
        )
        self.assertTrue(findings)
        self.assertNotIn("must-not-appear", "\n".join(findings))

    def test_preserves_category_routing_channels_business_key(self) -> None:
        self.assertEqual(self.scan("defaults:\n  category_routing:\n    channels: [DevOps]\n"), [])

    def test_fails_closed_on_invalid_yaml(self) -> None:
        findings = self.scan("workspaces: [\n")
        self.assertTrue(any("yaml_parse_error" in finding for finding in findings))


if __name__ == "__main__":
    unittest.main()
