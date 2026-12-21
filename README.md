# TechMatch
Software Development RP05, Scenario A • Technical Gifted High School, Tuwaiq Academy

## About
TechMatch helps hackathon students find available teammates by skill, register one eligible team per student and recover from a departure before the 24-hour deadline.

## How to use it
1. Start Python 3.10 or newer in this folder with `python roster.py`. Enter `72` for the hours until the event. No extra packages are required.

2. Add profiles and search for a free designer. Use short IDs and single-word skills. Commands and IDs ignore case.

   ```text
   add a design
   add b programming
   add c data
   add d design
   find design
   register orbit a b c
   list
   ```

3. Try a departure and a rescue. Orbit should return to active with b, c and d. Enter `quit` to exit.

   ```text
   leave orbit a
   advance 23
   find design
   replace orbit d
   advance 1
   list
   quit
   ```

To see cancellation, restart and use `advance 24` immediately after the departure. A late replacement is rejected. Run `python -B verify.py` from this folder to check all four cases, the timing target and the full suite. See [test evidence](evidence/after.txt) and [the correction](evidence/fix.diff).

### Rules and scope
An event lasts one in-memory session. The organizer advances a simulated clock by the specified number of hours. Closing the program clears profiles and teams. Use fictitious IDs for class demonstrations.

Registration requires 3 to 5 distinct available students, a designer (skill `design`) and more than 48 hours remaining. The designer requirement is a TechMatch design choice based on the workbook input. A student can have multiple skills. Membership cannot overlap. Team names remain reserved during the session.

Falling below three starts a single 24-hour period. Replacements are allowed during this period even after general registration closes. Further departures do not reset it. Restoring three members before expiry ends the countdown. Cancellation releases everyone. The designer check applies at initial registration.

## How to add a change
1. Create an issue and branch from current main using your name. Make focused commits on your own branch.

2. Run `python -B verify.py`, push your branch and fill in the pull request template. Start a bug correction commit with `Fix:` and use `Closes #` with the actual issue number in its pull request.

3. Ask a teammate to review, address their feedback and wait for approval. A teammate merges the change. Never approve or merge your own pull request. See [review instructions](docs/WORKFLOW.md).

## Team
Aljowharah Alshabaan is the Product Owner and leads requirements, user stories and documentation.

Tala Alharbi is the Software Developer and leads module design, corrections and release preparation.

Gand Alharbi is the QA Tester and QA Engineer and leads defect reporting, boundary tests and retesting.

These roles assign responsibilities. One account published this project. No separate teammate contributions, reviews or approvals were performed. See the [publication record](docs/WORKFLOW.md).

