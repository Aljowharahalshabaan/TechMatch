"""Boundary runner for the four workbook cases."""
import unittest
from rules import can_register, team_status

LIMIT_CASES = [
    (5, True, 72, True),   # TC1
    (6, True, 72, False),  # TC2
]
SPECIAL_CASES = [
    (2, 23, "waiting"),    # TC3
    (2, 24, "cancelled"),  # TC4
]


class BoundaryTests(unittest.TestCase):
    def test_limits(self):
        for size, designer, hours, expected in LIMIT_CASES:
            with self.subTest(size=size):
                self.assertIs(can_register(size, designer, hours), expected)

    def test_special(self):
        for size, hours, expected in SPECIAL_CASES:
            with self.subTest(hours=hours):
                self.assertEqual(team_status(size, hours), expected)


if __name__ == "__main__":
    unittest.main()
