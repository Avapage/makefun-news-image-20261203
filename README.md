[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Avapage/makefun-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Avapage/makefun-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World in One Image — Thursday 3 December 2026

A newspaper front page that sums up one day of world news in a single
1024×1024 image: a lead story and fourteen further stories across regions
and fields, each checked against reporting dated 3 December 2026.

- **Boom shakes Riyadh** — smoke rises over a tower in the capital's
  Olaya district after a blast heard across the city; the cause is
  still unclear and officials have said nothing yet (Reuters).
- **24 killed as strikes hit Kyiv** — Russian attacks damage Germany's
  embassy and kill 24 across Ukraine, officials say (BBC).
- **224 feared dead at sea** — a migrant boat from Senegal capsizes
  off Nouadhibou, Mauritania; 171 of 395 aboard survive, officials say
  (BBC).
- **Epstein bill heads to Trump** — the US Senate passes a bill to
  compel release of more Epstein documents; now goes to the
  president to sign.
- **Gukesh stops the slide** — Game 7 of the World Chess Championship
  ends in a draw with Sindarov, who keeps a two-point lead.

Also noted in the footer: Xi welcomes Kim in Beijing, India passes
delimitation bills, the UK bans smart glasses in Parliament, Trump
seeks a $1.5tn defence budget, the Supreme Court weighs rifle bans,
NASA grows fruit in space-like chambers, Man City beat Leeds 2-0,
Salesforce slides 10%, the White House press-secretary post has sat
empty a record 46+ days, and a gunman kills two children and an
officer in New Jersey. 3 December is also the International Day of
Persons with Disabilities.

## How it works

`entry.png` is the finished front page, drawn by `build_image.py`
(Pillow, flat vector-style panels, DejaVu type) at 2× and downsampled
for crisp text. The graded program is `main.py` — Python standard
library only, no network — which copies `entry.png` byte for byte to
the output directory and verifies the copy by SHA-256, so two runs
write identical bytes.

## Run

```
python3 build_image.py   # draw entry.png (build tool, Pillow)
python3 main.py          # graded program: writes /output/entry.png
```

## Bounty

[Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203)
— $100 shared by the 50 best-ranked entries.

---

Referral: [make.fun](https://make.fun/?ref=khyfqhy8) — join with code `khyfqhy8`.
