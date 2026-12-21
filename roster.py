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


def run(input_fn=input, show=print):
    """Run one hackathon session with a shared event clock."""
    start = float(input_fn("Hours until the hackathon starts: "))
    if not valid_hours(start):
        raise ValueError("Invalid start time")
    r = Registry({})
    show("Commands: add ID SKILL... | find SKILL | register TEAM ID... | list")
    show("leave TEAM ID | replace TEAM ID | advance HOURS | quit")
    while True:
        words = input_fn("TechMatch> ").lower().split()
        if not words:
            continue
        cmd, *args = words
        try:
            if cmd == "quit":
                return
            if cmd == "add" and len(args) >= 2 and args[0] not in r.profiles:
                r.profiles[args[0]] = set(args[1:])
                show("Profile added")
            elif cmd == "find" and len(args) == 1:
                show(", ".join(r.find(args[0])) or "No available students")
            elif cmd == "register" and args:
                ok = r.register(args[0], args[1:], start - r._time)
                show("Registered" if ok else "Registration rejected")
            elif cmd == "advance" and len(args) == 1:
                r.advance(r._time + float(args[0]))
                show(f"Elapsed hours: {r._time:g}")
            elif cmd == "leave" and len(args) == 2:
                r.leave(*args)
                show(r.status(args[0]))
            elif cmd == "replace" and len(args) == 2:
                show(r.status(args[0]) if r.replace(*args) else "Replacement rejected")
            elif cmd == "list":
                for name, members in r._teams.items():
                    show(f"{name} {r.status(name)}: {', '.join(sorted(members))}")
                if not r._teams:
                    show("No teams yet")
            else:
                show("Check command, arguments or duplicate ID")
        except (KeyError, ValueError, OverflowError):
            show("Check team, student or time")


if __name__ == "__main__":
    try:
        run()
    except (EOFError, KeyboardInterrupt):
        print("Session ended")
    except ValueError:
        print("Enter a finite, nonnegative number of hours.")
