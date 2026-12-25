"""Unit tests for ValidationVerdict actionable guidance."""

from __future__ import annotations

import unittest

from litemigrate.models import ValidationVerdict
from litemigrate.verdict_guidance import VerdictGuidance, get_verdict_guidance


class TestVerdictGuidance(unittest.TestCase):
    def test_every_verdict_has_non_empty_guidance(self) -> None:
        for verdict in ValidationVerdict:
            with self.subTest(verdict=verdict):
                guidance = get_verdict_guidance(verdict)
                self.assertIsInstance(guidance, VerdictGuidance)
                self.assertEqual(guidance.verdict, verdict)
                self.assertTrue(guidance.summary.strip())
                self.assertGreater(len(guidance.remediation), 0)
                for step in guidance.remediation:
                    self.assertTrue(step.strip())


if __name__ == "__main__":
    unittest.main()
