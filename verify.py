"""Run the workbook cases and full suite. Exit nonzero on failure."""
import sys
import timeit
import unittest
from test_rules import LIMIT_CASES, SPECIAL_CASES
from rules import can_register, team_status


if __name__ == "__main__":
    print("Python", sys.version.split()[0])
    number = 0
    passed = 0
    for function, cases in [(can_register, LIMIT_CASES), (team_status, SPECIAL_CASES)]:
        for *args, expected in cases:
            number += 1
            actual = function(*args)
            count = sum(function(*args) == expected for _ in range(100))
            ok = actual == expected and count == 100
            passed += ok
            print(f"TC{number} {function.__name__}{tuple(args)} expected={expected} "
                  f"actual={actual} {count}/100 {'PASS' if ok else 'FAIL'}")
    print(f"Boundary cases: {passed}/{number}")
    elapsed = timeit.timeit(lambda: team_status(2, 24), number=1000)
    print(f"1000 status checks: {elapsed:.6f} seconds")
    suite = unittest.defaultTestLoader.discover(".")
    result = unittest.TextTestRunner(stream=sys.stdout, verbosity=2).run(suite)
    sys.exit(0 if result.wasSuccessful() and passed == number == 4 and elapsed < 1 else 1)
