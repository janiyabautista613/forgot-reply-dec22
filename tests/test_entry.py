# SPDX-License-Identifier: MIT
"""Gate, shape, and content checks for the one-line excuse entry."""

import os
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from main import LINE, main  # noqa: E402

MAX_CHARS = 200


class TestEntry(unittest.TestCase):
    def test_gate_char_limit(self):
        self.assertLessEqual(len(LINE), MAX_CHARS)
        self.assertGreater(len(LINE), 0)

    def test_one_standalone_sentence(self):
        # Exactly one sentence-ending period, at the very end.
        self.assertTrue(LINE.endswith("."))
        self.assertEqual(LINE.count("."), 1)
        self.assertNotIn("\n", LINE)
        self.assertEqual(LINE, LINE.strip())

    def test_english_and_clear(self):
        # Plain ASCII English, starts with the apology the brief implies.
        LINE.encode("ascii")
        self.assertTrue(LINE.startswith("Sorry,"))
        self.assertIn("your text", LINE)
        self.assertIn("reply", LINE)

    def test_the_joke_is_specific(self):
        # The specific, original image must survive any future edit:
        # a live chicken, set down to reply, three days lost explaining it.
        self.assertIn("live chicken", LINE)
        self.assertIn("set the chicken down to reply", LINE)
        self.assertIn("three days", LINE)
        self.assertIn("why I owned a chicken", LINE)

    def test_no_generic_template(self):
        lowered = LINE.lower()
        for cliche in ("replied in my head", "phone died", "battery died",
                       "fell asleep", "busy", "forgot"):
            self.assertNotIn(cliche, lowered)

    def test_main_writes_entry_txt(self):
        with tempfile.TemporaryDirectory() as tmp:
            old = os.environ.get("MAKEFUN_OUTPUT_DIR")
            os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
            try:
                main()
            finally:
                if old is None:
                    os.environ.pop("MAKEFUN_OUTPUT_DIR", None)
                else:
                    os.environ["MAKEFUN_OUTPUT_DIR"] = old
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
        self.assertEqual(written, LINE + "\n")
        self.assertLessEqual(len(written.strip()), MAX_CHARS)

    def test_word_count_is_one_line_sized(self):
        words = re.findall(r"[A-Za-z']+", LINE)
        self.assertGreaterEqual(len(words), 15)
        self.assertLessEqual(len(words), 35)


if __name__ == "__main__":
    unittest.main()
