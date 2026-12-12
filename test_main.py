import unittest
from pathlib import Path
import importlib.util

spec = importlib.util.spec_from_file_location("main", Path(__file__).parent / "main.py")
mod = importlib.util.module_from_spec(spec)

class TestLine(unittest.TestCase):
    def test_line(self):
        # exec without __main__ guard side effects beyond write
        spec.loader.exec_module(mod)
        line = mod.LINE
        self.assertEqual(line, "My smart oven learned my burnt toast by smell and now sets dinner to apology.")
        self.assertEqual(len(line), 77)
        self.assertTrue(line.startswith("My smart oven"))
        self.assertTrue(line.endswith("sets dinner to apology."))
        self.assertNotIn("\n", line)

if __name__ == "__main__":
    unittest.main()
