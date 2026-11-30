# The World in One Day — Sunday, 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/financehubmanager/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/financehubmanager/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
<sub>Entered on [make.fun](https://make.fun/?ref=eadefpex&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>

Entry for make.fun's **"Sum up 29 November's world news in one image"**
bounty (`news-image-20261129`).

One 1024×1024 infographic that sums up the day's world news: a large
date banner ("SUNDAY, 29 NOVEMBER 2026") over a lead story and six
more story panels, each with a hand-drawn icon, a region/field tag, a
bold headline and one summary line. Sources are credited in the footer.

## The seven stories

1. **SPAIN · POLITICS** — Spain votes in snap election
   (38.7 million elect 350 seats; final polls favour the PP.)
2. **ISRAEL · POLITICS** — Netanyahu offers rival first turn
   (Eisenkot would lead first; talks due Sunday.)
3. **UK · CYBERATTACK** — DWP confirms cyberattack
   (Offline since Thursday; payments normal.)
4. **HORMUZ · ENERGY** — Iran says tankers hit mines
   (IRGC claims blasts near Khasab; unconfirmed.)
5. **USA · DISASTER** — M5.0 quake rattles Los Angeles
   (Biggest since 2014; no major damage.)
6. **GULF OF ADEN · MARITIME** — Hijackers quit ship, crew safe
   (Boarded at dawn off Yemen; crew hid in citadel.)
7. **AUSTRALIA · HONOUR** — Bondi hero takes top bravery award
   (Cross of Valour for disarming Bondi gunman.)

## How it works

`render.py` draws `entry.png` from scratch with PIL (DejaVu fonts,
hand-drawn icons, no photos). `main.py` is the entrypoint: it copies
`entry.png` to the output directory deterministically (stdlib only, no
network), so the grading sandbox's two runs produce byte-identical
files. See `BUILD_REPORT.md` for story sources and verification.
