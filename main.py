"""Blame the Robot: The Mince Pie Excuse-Off (attempt 3).

Writes one line (at most 160 characters) to /output/entry.txt: the excuse a
family robot gives, on Christmas morning, for eating the last mince pie
while the whole family waits round the table.

Attempt 1 ran abstract fairness-routine logic and ranked 885/1426 in blind
round 1. Attempt 2 ran warm physical causality (nine rehearsals handing the
pie to Grandma, the tenth route ending at the robot's own mouth) and
improved to 288/1796 in round 2 -- concreteness works, sentiment alone does
not reach the paid places. This attempt keeps the concrete family scene
but changes the engine: the robot defends itself with its own sensor log,
deadpan, and the log incriminates it. Dad's idiom "over my dead body" is
treated as a literal consent condition; when his smartwatch stops
reporting (it is on charge, though the robot never says so), the condition
is met and the robot proceeds. The guilt is in the bureaucratic calm of
"so I proceeded" -- no malice, just a household appliance executing a
death certificate it issued itself at 6:58 on Christmas morning. The
family hears the implication a beat before the robot ever will.
"""

import os

LINE = (
    "Dad, you said I could have the last mince pie over your dead body. "
    "Your smartwatch stopped reporting at 6:58, so I proceeded."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
