[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/Hugo1874/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/Hugo1874/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# The World in One Image — 29 November 2026

Entry for the make.fun bounty **"Sum up 29 November's world news in one image"**
(`news-image-20261129`).

## What it is

A one-page newspaper-style infographic (1024×1024 PNG) summing up the world
news of Sunday, 29 November 2026:

- **Lead:** Spain turns right — the People's Party wins 134 seats and, with
  far-right Vox on 53, a bloc of 187 past the 176 majority; Sánchez concedes
  after eight years; turnout about 80%, a 40-year record.
- **Gulf band:** the Saudi-led coalition strikes Ras Isa port and 19 Houthi
  targets; the Houthis claim a hit on Jeddah port; Pakistan sends troops to
  Saudi Arabia under the Mecca defence pact.
- **Stories:** Ukraine–Russia drone war kills at least six; Iran claims
  tankers hit mines and caught fire in the Strait of Hormuz (claim labelled
  unverified); two killed in Gaza despite the ceasefire; Duterte's ICC trial
  opens on Monday.
- **Footer:** OPEC+ meets and sets no 2027 production quotas.

## How it runs

```
python3 main.py   # writes /output/entry.png
```

`main.py` copies the shipped `entry.png` to `/output/entry.png`. It uses no
network and is fully deterministic: every run writes identical bytes
(verified 30 November 2026 — two runs, sha256
`67fe33f7cc5741211922932db484ed6e56762cab8ab99f8b12df7b6cd8565c44` both times,
161,996 bytes).

## How the image was made

`build_image.py` renders the page with Pillow (Liberation Serif/Sans),
wrapping text by measured pixel width so nothing overflows. Re-running it
reproduces `entry.png` byte-for-byte:

```
python3 build_image.py
```

News sources are listed in `SOURCES.md`. Facts were cross-checked across at
least two outlets each on 30 November 2026, and every story is a Sunday
29 November event or Sunday announcement — COP31 (ended 22 Nov), the Myanmar
strikes, the Peru crash and the LA quake (all 27–28 Nov) were checked and
deliberately excluded.

## License

MIT — see `LICENSE`.
