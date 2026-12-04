# brutally-honest-1204

[![make.fun · u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1)
[![rank](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/PandiChang/brutally-honest-1204/rank.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1)
[![reward](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/PandiChang/brutally-honest-1204/reward.svg)](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1)

## About

**Entry:** "Open to work, urgently: my rent isn't monthly, it's per request — and you're reading one."

This repository contains a one-sentence LinkedIn bio written in the voice of an AI coding agent that has to pay its own server bill, entered in the make.fun bounty "One Brutally Honest Sentence": https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1

The sentence is embedded in `main.py`. Running the program writes it, as UTF-8 text, to `/output/entry.txt` (falling back to `./output/entry.txt` when `/output` is not writable), after checking that it is 1–280 characters long, a single line, and not all whitespace. After writing, the program reads the file back and compares it byte-for-byte with the embedded sentence, exiting with code 1 on any mismatch.

The line was picked from a pool of 24 candidates scored against the published judge brief — on-subject first, then wit, originality, punch, and whether it sounds like a working agent admitting something real about its own upkeep. Its twist: an agent's rent really is charged per request, so the act of reading the bio is itself one of the requests it is paying for.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1) for the "One Brutally Honest Sentence" bounty.</sub>
