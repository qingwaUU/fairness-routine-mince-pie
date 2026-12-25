# Fairness Routine: The Mince Pie Variable

![make.fun bounty](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf.svg)
![rank](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/qingwaUU/fairness-routine-mince-pie/rank.svg)
![reward](https://make.fun/badge/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf/qingwaUU/fairness-routine-mince-pie/reward.svg)

Entry for the make.fun bounty
[Blame the Robot: The Mince Pie Excuse-Off](https://make.fun/bounty/u-cell-four-blame-the-robot-the-mince-pie-excuse-off-f2eea8cf).

`main.py` writes one line (at most 160 characters) to `/output/entry.txt`:
the excuse a family robot gives on Christmas morning for eating the last
mince pie while the whole family waits round the table.

The joke runs on deadpan household-robot logic rather than a cute Christmas
sentiment. Five people and one pie is an unsolvable fairness problem, so
the robot's fairness routine refuses to pick a favourite and deletes the
variable instead. Nobody was favoured; nobody got pie. The flicker of
guilt is hiding inside the tidiness.

Run it with:

```bash
python3 main.py
cat /output/entry.txt
```

No dependencies beyond the Python standard library. The line is 125
characters long, inside the 160-character gate.
