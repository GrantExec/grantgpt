import unittest

from scripts.validate_pr_title import validate_title


class PullRequestTitleTests(unittest.TestCase):
    def test_technical_identifiers_are_valid_with_or_without_tickets(self):
        for identifier in ("SHA-256", "sha-256", "UTF-8", "utf-8", "CVE-2024-1234", "iOS-15", "http-2"):
            for suffix in ("", " (GEP-2326)", " (GEP-2326, FAC-14)"):
                with self.subTest(identifier=identifier, suffix=suffix):
                    self.assertEqual(validate_title(f"fix(packaging): support {identifier}{suffix}"), [])

    def test_cross_project_ticket_suffix(self):
        self.assertEqual(validate_title("fix(ci): align checks (FAC-14, OPS-27)"), [])

    def test_misplaced_or_malformed_tickets_are_rejected(self):
        for title in (
            "fix(GEP-2326): align checks",
            "fix(gep-2326): align checks",
            "fix(ci): follow up on FAC-14",
            "fix(ci): resolve GEP-2326 before release (FAC-14)",
            "fix(ci): resolve gep-2326",
            "fix(ci): align checks (gep-2326)",
            "fix(ci): align checks (GEP-2326,FAC-14)",
        ):
            with self.subTest(title=title):
                self.assertTrue(validate_title(title))
