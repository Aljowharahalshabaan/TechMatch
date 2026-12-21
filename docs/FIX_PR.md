# Cancel undersized teams at the 24-hour deadline

## Change and reason
Change the waiting comparison in rules.py from <= 24 to < 24. At exactly 24 hours, registration must be cancelled if fewer than three remain. The correction commit touches one line.

## Related issue
Closes #<actual bug issue number>

## Verification
Run python -B verify.py. With two members TC3 stays waiting at hour 23. TC4 changes from waiting to cancelled at hour 24. The full suite went from 7/10 to 10/10. See the saved logs and one-line diff in evidence. Attach these files directly if the documentation branch has not merged.

## Review
- [ ] Check the one-line diff and rerun the suite.
- [ ] Request a teammate's approval.
- [ ] Have a different member merge into main.
