"""Golden-file contract regression tests for skills and pre-LLM scrubber."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import scrub_secrets  # noqa: E402
import validate_skills  # noqa: E402


class SkillContractGoldenTests(unittest.TestCase):
    """Ensure every skill maintains its output and guardrail contracts."""

    @classmethod
    def setUpClass(cls) -> None:
        contracts_path = REPO_ROOT / "tests" / "golden" / "skill_contracts.json"
        cls.golden = json.loads(contracts_path.read_text(encoding="utf-8"))
        cls.skill_dirs = sorted(p for p in (REPO_ROOT / "skills").iterdir() if p.is_dir())

    def test_golden_coverage_matches_all_skills(self) -> None:
        disk_names = [d.name for d in self.skill_dirs]
        golden_names = sorted(self.golden["skills"].keys())
        self.assertEqual(disk_names, golden_names)

    def test_all_skills_pass_validator_and_contract_invariants(self) -> None:
        for skill_dir in self.skill_dirs:
            skill_md = skill_dir / "SKILL.md"
            report = validate_skills.validate_skill_file(skill_md, REPO_ROOT)
            self.assertEqual(report["errors"], [], f"{skill_dir.name}: {report['errors']}")

            text = skill_md.read_text(encoding="utf-8")
            contract = self.golden["skills"][skill_dir.name]
            self.assertTrue(contract["synthetic_input"].strip())
            self.assertIn("Input Complete?:", contract["expected_verdict_markers"])

            for phrase in contract["required_phrases"]:
                self.assertIn(
                    phrase,
                    text,
                    f"{skill_dir.name} missing required guardrail phrase: {phrase!r}",
                )

    def test_exit_137_requires_both_container_and_node_evidence(self) -> None:
        triage = (REPO_ROOT / "skills" / "k8s-pod-crash-triage" / "SKILL.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("limits.memory", triage)
        self.assertIn("MemoryPressure", triage)
        self.assertIn("Last State", triage)
        self.assertIn("Not yet disclosed", triage)


class ScrubberRegressionTests(unittest.TestCase):
    """Verify pre-LLM scrubber catches prefixes, env dumps, headers, and base64."""

    def test_catches_vendor_tokens_headers_env_dumps_and_base64(self) -> None:
        sample = "\n".join(
            [
                "+ export AWS_SECRET_ACCESS_KEY=wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY",
                "DB_PASSWORD='my-super-secret-password-99'",
                "X-Api-Key: live_secret_value_12345678",
                "Set-Cookie: session_id=abc123def456ghi789; HttpOnly",
                "GCP_KEY_B64=ewogICJ0eXBlIjogInNlcnZpY2VfYWNjb3VudCIsICJwcm9qZWN0IjogImRlbW8iCn0=",
                "RAW_BLOB=QmFzZTY0RW5jb2RlZFNlY3JldFBheWxvYWRGb3JUZXN0aW5nMTIz==",
                "Authorization: Bearer abcdef1234567890abcdef",
            ]
        )
        cleaned, counts = scrub_secrets.scrub_text(sample)
        self.assertNotIn("EXAMPLEKEY", cleaned)
        self.assertNotIn("my-super-secret-password-99", cleaned)
        self.assertNotIn("live_secret_value_12345678", cleaned)
        self.assertNotIn("abc123def456ghi789", cleaned)
        self.assertNotIn("ewog", cleaned)
        self.assertNotIn("QmFzZTY0", cleaned)
        self.assertNotIn("abcdef1234567890abcdef", cleaned)
        self.assertGreaterEqual(counts.get("Env Secret Assignment", 0), 2)
        self.assertGreaterEqual(counts.get("Sensitive HTTP Header", 0), 2)
        self.assertGreaterEqual(counts.get("Base64 Encoded Secret Blob", 0), 2)

    def test_avoids_false_positives_on_git_shas_digests_and_placeholders(self) -> None:
        benign = "\n".join(
            [
                "uses: aquasecurity/trivy-action@ed142fd0673e97e23eac54620cfb913e5ce36c25",
                "FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76",
                "API_KEY=${{ secrets.MY_KEY }}",
                "DB_PASSWORD=<PLACEHOLDER>",
                "APP_DEBUG=true",
            ]
        )
        cleaned, counts = scrub_secrets.scrub_text(benign)
        self.assertEqual(counts, {})
        self.assertEqual(cleaned, benign)


if __name__ == "__main__":
    unittest.main()
