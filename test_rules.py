import unittest
from rules import can_register, team_status

LIMIT_CASES = [
    ((5, False, 72), True),   # TC1
    ((6, False, 72), False),  # TC2
]
SPECIAL_CASES = [
    ((2, 23), "waiting"),    # TC3
    ((2, 24), "cancelled"),  # TC4
]


class HackathonTests(unittest.TestCase):
    def test_tc1(self):
        args, expected = LIMIT_CASES[0]
        self.assertIs(can_register(*args), expected)

    def test_tc2(self):
        args, expected = LIMIT_CASES[1]
        self.assertIs(can_register(*args), expected)

    def test_tc3(self):
        args, expected = SPECIAL_CASES[0]
        self.assertEqual(team_status(*args), expected)

    def test_tc4(self):
        args, expected = SPECIAL_CASES[1]
        self.assertEqual(team_status(*args), expected)


if __name__ == "__main__":
    unittest.main(verbosity=2)
