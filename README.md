# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/w04227518-sudo/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/w04227518-sudo/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A dense newspaper front page summing up the world's news of **Friday 27 November 2026** (UTC): 43 verified stories across 9 regions, with three lead stories (the failed EU budget summit, the US disabling a ship leaving Iran, and New Zealand's hung parliament), a UTC timeline, a numbers strip, 12 story cards, 28 more briefs, a world map, and a DATE CHECK box listing older news held back on purpose.

Every story was checked against a dated source as having occurred or first been reported on 27 November 2026 in UTC; anything unverifiable or dated to another day was dropped.

## Files

- `draw.py` — deterministic PIL program (stdlib + Pillow only, no network) that draws `entry.png` (1024×1024, under 1 MiB). Run it twice: both runs write byte-identical output.
- `entry.png` — the rendered front page.
- `main.ts` — the entrypoint: copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`.

## Run

```sh
python3 draw.py
MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Sources

See `../verification.md` for every story with its dated source and URL, region counts, DATE CHECK exclusions, and dropped items.
