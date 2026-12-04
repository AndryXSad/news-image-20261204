# The World in One Day — Friday, 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/AndryXSad/news-image-20261204/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/AndryXSad/news-image-20261204/reward.svg)](https://make.fun/c/news-image-20261204)

An entry for the make.fun competition
[news-image-20261204](https://make.fun/c/news-image-20261204):
one image that sums up the world's news of Friday, 4 December 2026.

## The image

A one-page newspaper front page, drawn with Python (Pillow) and shipped
as `entry.png` (1024×1024, under 1 MiB). Six stories from the day:

- **Kim heads home** — North Korea's Kim Jong Un returns home after his
  first state visit to China, following summit talks with Xi Jinping in
  Beijing and a tour of Tianjin.
- **Strongest El Niño on record** — the UN weather agency warns the super
  El Niño is set to peak in December–January and run into 2027.
- **Sudan welcomes UAE Quad exit** — Khartoum urges an end to
  "interference" as the US-led peace group loses a member.
- **India passes women's quota** — the Rajya Sabha clears 33% of seats
  for women, 177–65; state legislatures must now ratify the change.
- **Nepal declares 3,915 missing dead** — the August glacier-floods toll
  rises to 5,366, the country's worst disaster since the 2015 quake.
- **Chess: Sindarov leads Gukesh 5–3** — the defending champion held
  Game 8 to a draw; Game 9 in Geneva is played today.

Plus an "In brief" panel: Gaza peacekeepers to deploy within 60 days,
the US Senate grilling Nvidia's chief over China chips, and the Fort
Hood execution moved to Saturday.

## How it runs

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`). No network,
deterministic: both graded runs write identical bytes.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Sources

Reuters, Associated Press, UN News / WMO, Al Jazeera, The Hindu BusinessLine,
and the FIDE World Chess Championship live coverage — all reporting on the
news of 4 December 2026.
