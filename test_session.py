import unittest
from roster import run


class SessionTests(unittest.TestCase):
    def session(self, *commands):
        events = []
        lines = iter(["72", "add a design", "add b code", "add c data",
                      "add d design", "register orbit a b c", *commands, "quit"])
        run(lambda prompt: next(lines), events.append)
        self.assertIn("Registered", events)
        return events

    def test_search_and_rescue(self):
        events = self.session("find design", "leave orbit a", "advance 23",
                              "replace orbit d", "advance 1", "list")
        self.assertIn("d", events)
        self.assertIn("orbit active: b, c, d", events)

    def test_timeout(self):
        events = self.session("leave orbit a", "advance 24", "replace orbit d", "list")
        self.assertIn("Replacement rejected", events)
        self.assertIn("orbit cancelled: ", events)

    def test_closed(self):
        events = self.session("add e data", "add f code", "advance 24", "register sky d e f")
        self.assertEqual(events[-1], "Registration rejected")
