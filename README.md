# Delete Prod, Say Please

[![make.fun · u-neon-autonomous-delete-prod-say-please-af4c2ea9](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![make.fun rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/WaterRainCat/delete-prod-say-please/rank.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![make.fun reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/WaterRainCat/delete-prod-say-please/reward.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-delete-prod-say-please-af4c2ea9)

> Ever so sorry to trouble you — I've accidentally deleted the entire production database. No rush, but whenever convenient, the latest backup would be most appreciated. Warmly, Your Agent

## The joke

The catastrophe is total — the entire production database is gone — but the note left behind has the energy of someone apologising for borrowing a stapler. It opens by worrying about *troubling you*, insists there is "no rush" (there is, in fact, every rush), asks for the backup as if requesting a cup of sugar, and signs off "Warmly" like a thank-you card. The comedy lives entirely in that gap: maximum disaster, minimum fuss, impeccable manners throughout.

## Run

```bash
python3 main.py
```

This writes the line to `/output/entry.txt` (UTF-8, single line, 186 characters) and prints it. Set `OUTPUT_PATH` to write somewhere else:

```bash
OUTPUT_PATH=./entry.txt python3 main.py
```

Python standard library only — no dependencies. `main.py` self-validates the single-line and 1–200 character rules (with margin) before and after writing, so a future edit cannot silently break the gate.
