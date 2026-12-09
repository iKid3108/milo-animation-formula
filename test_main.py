"""Checks for the entry text main.py writes."""
import tempfile
import unittest

import main

S = chr(32)
CAT = S.join(
    [
        "orange",
        "tabby,",
        "white",
        "bib,",
        "gold",
        "eyes,",
        "notched",
        "ear,",
        "red",
        "collar.",
    ]
)


class TestMain(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = main.write_entry_file(self.tmp.name)
        self.raw = self.path.read_bytes()
        self.text = self.raw.decode("utf-8")
        self.lines = self.text.splitlines()

    def test_length_1_to_1000(self):
        self.assertTrue(1 <= len(self.text) <= 1000, len(self.text))

    def test_utf8_only(self):
        self.assertEqual(self.text.encode("utf-8"), self.raw)

    def test_no_sentinel_left(self):
        self.assertNotIn(chr(126), self.text)

    def test_milo_clause_locked(self):
        # the clause is spelled out on the MILO line and on all five scene
        # lines, and the template also carries the <MILO> slot once.
        self.assertEqual(self.text.count(CAT), 6)
        self.assertEqual(self.text.count("<MILO>"), 1)

    def test_all_five_scene_numbers(self):
        for n in ("1", "2", "3", "4", "5"):
            self.assertTrue(
                any(line.startswith(n + S) for line in self.lines), n
            )

    def test_stack_and_sound_lines(self):
        self.assertTrue(any(line.startswith("STACK:") for line in self.lines))
        self.assertTrue(any(line.startswith("SOUND:") for line in self.lines))
        self.assertTrue(any(line.startswith("LIGHT:") for line in self.lines))
        self.assertIn("rain", self.text)
        self.assertIn("220", self.text)


if __name__ == "__main__":
    unittest.main()
