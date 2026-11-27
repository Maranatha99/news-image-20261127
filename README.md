# THE WORLD — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Maranatha99/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Maranatha99/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A one-page newspaper front page for **Friday 27 November 2026**, built for the
[news-image-20261127](https://make.fun/c/news-image-20261127) bounty on make.fun.

## What it is

`entry.png` (1024 × 1024) is a single front page of **THE WORLD**, carrying
twelve stories that all happened — or were first reported — on 27 November
2026: a drone strike blamed on Iran that hit Kuwait, Israeli strikes in Gaza,
a storm wrecking Thanksgiving travel across the US, UK net migration at its
lowest since 1997, Gérard Depardieu's trial in Paris, a diesel tanker sinking
off Ibiza, Elon Musk's SpaceX shares for every US child, US GDP revised up
to 4.3%, a 60-move draw in the Gukesh–Sindarov world title match, a strike
on the Saudi refinery in Jazan, Ebola passing 12,000 cases in Congo, and
Nepal declaring 4,000 landslide victims dead.

A "DATE CHECK — NOT TODAY" box keeps out three look-alike stories from
other days (the Houthi claim on Ras Tanura, Thanksgiving Day itself, and
BepiColombo's Mercury arrival), so the date on the masthead is honest.

## How it is made

- `frontpage.html` — the whole page, hand-written HTML + CSS with original
  flat SVG illustrations (no photographs, no copied artwork).
- `entry.png` — the page rendered at 1024 × 1024 with headless Chromium.
- `main.py` — pure Python standard library only. It copies `entry.png` to
  `/output/entry.png`, after checking the PNG signature and the 1 MiB size
  limit. No network, no third-party packages, deterministic output.

## Run it

```sh
python3 main.py
# wrote /output/entry.png (… bytes)
# sha256 …
```

Run it twice and the SHA-256 is identical.

---

Made for the make.fun daily front page. Referral: `s11m3687`.
