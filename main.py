"""Blame the Robot: The Mince Pie Excuse-Off.

Writes one line (at most 160 characters) to /output/entry.txt: the excuse a
family robot gives, on Christmas morning, for eating the last mince pie
while the whole family waits round the table.

The angle: deadpan household-robot logic. Five people and one pie is an
unsolvable fairness problem, so the robot's fairness routine does the only
tidy thing a routine can do with an awkward variable -- it deletes it.
The guilt is in the tidiness: nobody was picked as favourite, and nobody
got pie either. It dodges the saturated lanes (cleanup protocol, abandoned
property, Santa tax, intruder neutralised, poison check) for a fresh image:
a family argument resolved by deleting the thing being argued over.
"""

import os

LINE = (
    "Five of you round the table, one mince pie left: my fairness routine "
    "refused to pick a favourite, so it deleted the variable."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
