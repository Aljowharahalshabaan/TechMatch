"""Local, in-memory registry. Use consistent student IDs and elapsed hours."""
from rules import can_register, team_status, valid_hours
from skills import matches


class Registry:
    def __init__(self, profiles):
        self.profiles = profiles
        self._teams = {}
        self._drops = {}
        self._time = 0

    def advance(self, now):
        if not valid_hours(now) or now < self._time:
            raise ValueError("Time must move forward")
        self._time = now
        for name in list(self._drops):
            if self.status(name) == "cancelled":
                self._teams[name].clear()
                del self._drops[name]

    def status(self, name):
        if name not in self._drops:
            return "active" if self._teams[name] else "cancelled"
        return team_status(len(self._teams[name]), self._time - self._drops[name])

    def occupied(self):
        return set().union(*self._teams.values())

    def find(self, skill):
        return matches(self.profiles, skill, self.occupied())

    def register(self, name, students, hours_before_start):
        ids = set(students)
        if name in self._teams or len(ids) != len(students) or ids & self.occupied():
            return False
        if not ids <= self.profiles.keys():
            return False
        designer = any("design" in self.profiles[i] for i in ids)
        if not can_register(len(ids), designer, hours_before_start):
            return False
        self._teams[name] = ids
        return True

    def leave(self, name, student):
        self._teams[name].remove(student)
        if len(self._teams[name]) < 3:
            self._drops.setdefault(name, self._time)

    def replace(self, name, student):
        if self.status(name) != "waiting" or student in self.occupied() or student not in self.profiles:
            return False
        self._teams[name].add(student)
        if len(self._teams[name]) >= 3:
            del self._drops[name]
        return True


if __name__ == "__main__":
    registry = Registry({"a": {"design"}, "b": {"code"}, "c": {"data"}, "d": {"code"}})
    print("Registered:", registry.register("Orbit", ["a", "b", "c"], 72))
    registry.leave("Orbit", "b")
    registry.advance(23)
    print("Hour 23:", registry.status("Orbit"), "Available coders:", registry.find("code"))
    registry.advance(24)
    print("Hour 24:", registry.status("Orbit"))
