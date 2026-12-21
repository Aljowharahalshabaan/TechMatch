# Team remains eligible for replacement at hour 24

GitHub issue #1 carries the bug label. This is a deliberately prepared coursework defect, reproduced locally on Python 3.12.16 at revision 9b325f5.

## Reproduce
Run `python -B verify.py` from that revision. TC4 calls `team_status(2, 24)`. Alternatively, register Orbit as in the README, remove one of three members, advance 24 hours and attempt a replacement.

## Expected and actual results
Expected "cancelled" and rejection of the replacement. Actual "waiting" and acceptance of the replacement. TC4 failed 100 out of 100 times. The unit case, original deadline check and interactive timeout check failed. Seven of ten methods passed. TC3 correctly returned "waiting" at 23 hours.

## Cause
rules.py line 25 in team_status used `return "waiting" if hours_since_drop <= 24 else "cancelled"`. Equality wrongly included the deadline in the waiting period.

## Correction
Revision 91356a0 changes only that comparison to `hours_since_drop < 24`. All four boundary cases and ten methods passed. See evidence/before.txt, evidence/after.txt and evidence/fix.diff. These results concern local revisions. Pull request #2 closed issue #1.

