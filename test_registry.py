import unittest
from roster import Registry
from rules import can_register, team_status


class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.r = Registry({i: {"design" if i in "ad" else "code"} for i in "abcdef"})
        self.assertTrue(self.r.register("X", "abc", 72))

    def test_registration(self):
        for args in [(2, True, 72), (3, False, 72), (3, True, 48), (3, True, 47),
                     (3, True, float("inf")), ("3", True, 72)]:
            self.assertFalse(can_register(*args))
        self.assertTrue(can_register(3, True, 48.01))

    def test_unique(self):
        self.assertFalse(self.r.register("Y", "ade", 72))
        self.assertFalse(self.r.register("Y", "dde", 72))
        self.assertEqual(self.r.find("design"), ["d"])

    def test_recovery(self):
        self.r.leave("X", "a")
        self.r.advance(23.99)
        self.assertTrue(self.r.replace("X", "d"))
        self.r.advance(24)
        self.assertEqual(self.r.status("X"), "active")

    def test_original_deadline(self):
        self.r.leave("X", "a")
        self.r.advance(20)
        self.r.leave("X", "b")
        self.r.advance(24)
        self.assertFalse(self.r.replace("X", "d"))
        self.assertEqual(self.r.occupied(), set())

    def test_contract(self):
        for args in [(6, 1), (True, 1), (2, -1), (2, float("nan"))]:
            with self.assertRaises(ValueError):
                team_status(*args)
        self.assertEqual(team_status(3, 24), "active")
