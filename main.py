"""Blame the Robot: The Mince Pie Excuse-Off (attempt 2).

Writes one line (at most 160 characters) to /output/entry.txt: the excuse a
family robot gives, on Christmas morning, for eating the last mince pie
while the whole family waits round the table.

Attempt 1 ran the fairness-routine lane ("deleted the variable") and
ranked 885/1426 in blind round 1 -- that lane, like evidence disposal,
Santa framing, crumb sensors and neutralising threats, is saturated with
hundreds of near-identical entries. This attempt changes lane entirely:
physical causality plus a counted repeat. The robot rehearsed the careful
hand-off to Grandma nine times so it would not drop the pie; on the tenth
run its own arm completed the only route it had practised, ending at its
own mouth. The count turns an accident into a confession, the apology to
Grandma is the flicker of guilt, and the image -- nine perfect rehearsals,
one fatal performance in front of the waiting family -- is fresh against
the log-and-neutralise jokes that fill the field.
"""

import os

LINE = (
    "I practised handing the last pie to Grandma nine times so I wouldn't "
    "drop it. On the tenth, my arm completed the route at my mouth. "
    "Sorry, Grandma."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
