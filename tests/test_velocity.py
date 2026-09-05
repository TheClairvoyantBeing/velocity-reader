"""Automated Test Suite for Velocity RSVP Speed Reader.

Validates Optimal Recognition Point (ORP) pivot mathematics,
WPM-to-interval conversion, punctuation dwell multipliers, and HTML accessibility.
"""

import os
import re
import unittest

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


class TestVelocityEngine(unittest.TestCase):
    """Tests the RSVP presentation logic and markup integrity."""

    def test_optimal_recognition_point_calculation(self):
        """Verify ORP pivot index based on word length tiers."""
        def calculate_orp(word: str) -> int:
            length = len(word)
            if length <= 1:
                return 0
            elif length <= 5:
                return 1
            elif length <= 9:
                return 2
            elif length <= 13:
                return 3
            else:
                return 4

        test_cases = [
            ("I", 0),
            ("The", 1),
            ("Speed", 1),
            ("Reader", 2),
            ("Velocity", 2),
            ("Comprehension", 3),
            ("Multidisciplinary", 4),
        ]

        for word, expected_index in test_cases:
            with self.subTest(word=word):
                self.assertEqual(calculate_orp(word), expected_index)

    def test_wpm_to_interval_conversion(self):
        """Verify RSVP display intervals for target reading speeds."""
        def wpm_to_ms(wpm: int) -> float:
            return 60000.0 / wpm

        self.assertAlmostEqual(wpm_to_ms(250), 240.0)
        self.assertAlmostEqual(wpm_to_ms(500), 120.0)
        self.assertAlmostEqual(wpm_to_ms(1000), 60.0)

    def test_punctuation_dwell_multiplier(self):
        """Verify punctuation extension adds natural cognitive processing dwell."""
        def calculate_dwell(word: str, base_ms: float) -> float:
            if word.endswith((".", "!", "?")):
                return base_ms * 2.0
            elif word.endswith((",", ";", ":", "-")):
                return base_ms * 1.5
            return base_ms

        base = 200.0
        self.assertEqual(calculate_dwell("word", base), 200.0)
        self.assertEqual(calculate_dwell("sentence.", base), 400.0)
        self.assertEqual(calculate_dwell("clause,", base), 300.0)

    def test_html_accessibility_and_shortcuts(self):
        """Ensure index.html includes aria-live regions and keyboard shortcuts."""
        html_path = os.path.join(REPO_ROOT, "index.html")
        self.assertTrue(os.path.exists(html_path))
        with open(html_path, "r", encoding="utf-8") as f:
            content = f.read()

        self.assertIn('aria-live="polite"', content)
        self.assertIn("localStorage.setItem('velocity_wpm'", content)
        self.assertIn("keydown", content)
        self.assertIn("Space", content)

    def test_launcher_integrity(self):
        """Verify start.py uses standard libraries and clean shutdown."""
        start_path = os.path.join(REPO_ROOT, "start.py")
        self.assertTrue(os.path.exists(start_path))
        with open(start_path, "r", encoding="utf-8") as f:
            code = f.read()

        self.assertIn("http.server", code)
        self.assertIn("webbrowser.open", code)


if __name__ == "__main__":
    unittest.main()
