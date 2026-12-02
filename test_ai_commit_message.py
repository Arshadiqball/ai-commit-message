import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import ai_commit_message as m
class T(unittest.TestCase):
    def test_subject(self):
        text = "diff --git a/app.py b/app.py\n+++ b/app.py\n+value = 1\n+value = 2\n"
        self.assertEqual(m.message(text)["subject"], "Update app.py")
    def test_empty(self):
        with self.assertRaises(ValueError):
            m.message("+++ b/app.py\n-old = 1\n")
    def test_body(self):
        text = "+++ b/app.py\n+one\n"
        self.assertIn("1 added", m.message(text)["body"])
