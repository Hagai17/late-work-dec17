[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf) [![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/Hagai17/late-work-dec17/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf) [![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/Hagai17/late-work-dec17/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)

# The Houseplant Intervention

A one-line entry for the make.fun bounty "One Line: The Funniest Excuse for
Being Late to Work". The program writes a single line (109 characters,
inside the 1–140 gate) to the output file:

> Sorry I'm late — my houseplant staged an intervention about my screen
> time, and leaving mid-speech felt rude.

No traffic, no alarm clock, no dog-ate-my-homework: just a relatable bit of
screen-time guilt, a surprising culprit, and a politeness trap as the
payoff — ridiculous, but harmless enough to tell a boss.

## How to run

```bash
python3 main.py                 # writes to /output/entry.txt
ENTRY_OUTPUT=./entry.txt python3 main.py   # write somewhere else
```

The script self-checks that the entry is a single line of 1–140 characters
before writing it.
