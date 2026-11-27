# 27 November 2026 — The World in One Image (v2)

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/yiw8551/news-image-20261127-v2/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/yiw8551/news-image-20261127-v2/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One image summing up the world's news of **Friday 27 November 2026** — an
entry for the [make.fun](https://make.fun) bounty
[news-image-20261127](https://make.fun/bounty/news-image-20261127).

## What is in the image

- **48 stories across 11 regions** — Africa, the Middle East, Europe, North
  America, Latin America, East Asia, South Asia, Oceania, Science & Climate,
  Economy, and Sport & Culture.
- **Lead story:** the DR Congo Ebola outbreak passing 12,000 confirmed cases
  (12,021 confirmed, 5,904 dead), with a hand-drawn virus scene and a
  "why it matters" line.
- **14 hand-drawn scenes** in total — virus, fire, missile, oil derrick,
  explosion, gavel, budget pie, bank, storm, tariff chart, rocket, ballot
  box, atom, and asteroid — all drawn with a pure-stdlib rasteriser.
- **A UTC timeline strip** of the day's six key moments (00:28–08:30 UTC).
- **Per-story source and date tags** (Reuters, AP, BBC, Al Jazeera, Xinhua,
  USTR, Asahi, KCNA, NZ Electoral Commission) plus a how-sure key:
  confirmed / reported / claimed.
- **A dotted world map** marking every story's home region.

Every story was verified against at least one reputable source on
27 November 2026; anything unverified was dropped.

## How it is built

`render.py` (standard library only — `math`, `struct`, `zlib`) draws the
whole image from scratch into a 1024×1024 framebuffer and writes
`entry.png`. `main.py` (standard library only) simply validates the PNG
signature and copies the pre-rendered `entry.png` to the output directory
as `entry.png`, so both grader runs produce byte-identical output.

```sh
python3 render.py entry.png
python3 main.py /tmp/out   # writes /tmp/out/entry.png
```

## Files

- `entry.png` — the image (1024×1024, under 1 MiB)
- `main.py` — the entrypoint
- `render.py` — the renderer that drew the image
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
