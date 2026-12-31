"""Check argument handling before any office file is opened."""
from pathlib import Path
import subprocess
import sys
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/harold-byd-ppt/scripts/check_ppt.py"


class DiagramArguments(unittest.TestCase):
    def test_duplicate_page_is_rejected(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "missing.pptx", "missing.xlsx",
             "--diagrams", "1:2", "1:1"],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("每页只可指定一次", result.stderr)
