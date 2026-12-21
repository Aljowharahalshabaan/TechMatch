# TechMatch v1.0.0

Students can search for available teammates by skill and register teams of three to five. TechMatch prevents duplicate membership and closes registration 48 hours before the event.

Teams that fall below three members can recruit a replacement for 24 hours. This release corrects the deadline comparison so a late replacement cannot revive a cancelled team.

All four boundary cases and ten automated test methods passed locally on Python 3.12.16. Run python roster.py for the interactive session or python -B verify.py for the checks. Python 3.10 or newer is required. The classroom demo uses a manually advanced clock and clears data on exit.
