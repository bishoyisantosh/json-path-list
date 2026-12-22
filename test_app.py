"""Regression checks for the included fictional sample."""
import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent
EXPECTED = '"/lab/0" 1\n"/lab/1" 2'


class AppTests(unittest.TestCase):
    def test_demo(self):
        result = subprocess.run([sys.executable, str(ROOT / "app.py"), "--demo"],
                                capture_output=True, text=True, check=True)
        self.assertEqual(result.stdout.strip(), EXPECTED)

    def test_sample(self):
        result = subprocess.run([sys.executable, str(ROOT / "app.py")],
                                input=(ROOT / "sample.txt").read_text(), text=True,
                                capture_output=True, check=True)
        self.assertEqual(result.stdout.strip(), EXPECTED)

    def test_empty_input(self):
        result = subprocess.run([sys.executable, str(ROOT / "app.py")], input="",
                                text=True, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Invalid input", result.stderr)


if __name__ == "__main__":
    unittest.main()
