# OpenHands demo: fix a failing test (Team 26)

A tiny Python project with one planted bug. `is_leap_year` only checks
`year % 4 == 0`, so it wrongly says 1900 and 2100 are leap years.
3 of the 8 tests fail. OpenHands should find and fix it.

## Before recording

1. Make this folder a git repo so you can show the diff at the end:
   ```
   git init && git add . && git commit -m "Starting point with bug"
   ```
2. Check the tests fail: `pip install -r requirements.txt && python -m pytest -q`
   → `3 failed, 5 passed`
3. Start OpenHands (Agent Canvas) in **per-conversation Docker mode**
   (`OH_CONVERSATION_RUNTIME=docker`) and mount/open this folder as the project.
4. Do one full practice run so you know what it will do. Then reset with
   `git checkout .` before recording.

To reset after any run: `git checkout .`

## The prompt to give the agent

> The tests in this repo are failing. Run them, find the bug, fix it, and
> run the tests again to confirm they all pass. Don't change the tests.

## Narration script (about 2.5 minutes)

**[0:00, sandbox, ~20 s]** "We're running OpenHands with a separate Docker
sandbox for each conversation." *(Optional: ask the agent to run `whoami` or
`ls /` to show it's inside a container, not our laptop.)*

**[0:20, the setup, ~20 s]** "Here's a small Python project with a leap-year
function. It has a bug, and three of our eight tests fail." *(Show the
`pytest` output.)*

**[0:40, give the task, ~10 s]** "We give it the task in plain English." *(Paste
the prompt.)*

**[0:50, plan and act, ~40 s, speed up]** "First it plans the work, then it runs
the tests itself and reads the failures: 1900 and 2100 are coming back as
leap years."

**[1:30, fix, ~30 s, speed up]** "It reads `calendar_utils.py`, sees the function
only checks divisibility by 4, and edits it to add the century rule:
divisible by 100 isn't a leap year unless it's also divisible by 400."

**[2:00, observe, ~20 s]** "Then it reruns the tests to check its own work.
All eight pass. That's the act–observe loop from our earlier slide."

**[2:20, review, ~15 s]** "Finally, we review the change, a one-line diff." *(Run
`git diff`.)* "The agent did the work, and a human approves it."

## Expected fix

```python
return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
```

The agent may phrase it differently. Any version that passes all 8 tests
without changing them is correct.
