"""Tests for build_board.py. Run: python3 -m unittest skills/decision-memo-builder/scripts/test_build_board.py"""

import copy
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import build_board as bb  # noqa: E402

EXAMPLES = HERE.parent / "examples"
EXAMPLE = json.loads((EXAMPLES / "build-or-buy.json").read_text(encoding="utf-8"))


class BoardTests(unittest.TestCase):
    def setUp(self):
        self.data = copy.deepcopy(EXAMPLE)

    def test_example_is_valid(self):
        self.assertEqual(bb.check(self.data), [])

    def test_example_page_is_up_to_date(self):
        page = (EXAMPLES / "build-or-buy.html").read_text(encoding="utf-8")
        self.assertEqual(page, bb.render(self.data))

    def test_missing_score_and_bad_weight_are_reported(self):
        del self.data["options"][0]["scores"]["speed"]
        self.data["criteria"][1]["weight"] = 11
        problems = "\n".join(bb.check(self.data))
        self.assertIn("option 'build': score for 'speed'", problems)
        self.assertIn("criterion 'control': weight", problems)

    def test_one_option_is_not_a_decision(self):
        self.data["options"] = self.data["options"][:1]
        self.assertIn("use 2 to 4 options, not 1", bb.check(self.data))

    def test_duplicate_ids_are_reported(self):
        self.data["options"][1]["id"] = "build"
        self.assertIn("every item in options needs its own id", bb.check(self.data))

    def test_text_cannot_break_out_of_the_script_tag(self):
        self.data["title"] = "</script><script>alert(1)</script>"
        self.assertNotIn("</script><script>alert", bb.render(self.data))


if __name__ == "__main__":
    unittest.main()
