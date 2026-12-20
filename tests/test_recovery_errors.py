import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from recovery import describe_error


def raises_bad_descriptor():
    raise OSError(9, "Bad file descriptor")


class DescribeErrorTests(unittest.TestCase):
    def test_the_message_names_where_the_error_was_raised(self):
        try:
            raises_bad_descriptor()
        except OSError as error:
            text = describe_error(error)

        self.assertIn("Bad file descriptor", text)
        self.assertIn("OSError", text)
        self.assertIn("test_recovery_errors.py", text)
        self.assertIn("raises_bad_descriptor", text)

    def test_an_error_that_never_ran_has_only_its_message(self):
        self.assertEqual(describe_error(RuntimeError("no frames")), "no frames")


if __name__ == "__main__":
    unittest.main()
