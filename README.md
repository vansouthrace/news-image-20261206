# World News Poster — Sunday, 6 December 2026

One image summing up the world news of Sunday, 6 December 2026: a date
header and six panels, one per story, each with a drawn illustration, a
short headline and a factual sublabel.

## The six stories

1. **Fort Hood shooter executed** — Nidal Hasan put to death by firing
   squad in Texas, 17 years after killing 13.
2. **Tunnel fire kills 26 in China** — truck blaze in a Fujian
   expressway tunnel.
3. **Saudi strikes hit Houthis** — coalition bombs Yemen targets after
   threats to Riyadh and Jeddah.
4. **Mine camp attack in Pakistan** — 8 killed in Balochistan, including
   Australian and South African nationals; hostages seized.
5. **600,000 Russian troops killed** — UK spy chief gives the Ukraine
   war toll.
6. **Kim Jong Un visits China** — state visit to Beijing; talks with
   Xi Jinping.

## How it is made

`render.py` draws the poster programmatically with PIL (shapes only, no
borrowed photos) and writes `entry.png` (1024x1024, under 100 KiB).
`main.ts` copies that file to `/output/entry.png`; it runs with no
network and writes identical bytes on every run. The poster was viewed
and checked for legibility at full size before shipping: every headline
and sublabel sits inside its panel, with nothing overlapping or cut off.

## Bounty

[![Sum up 6 December's world news in one image](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![Rank](https://make.fun/badge/news-image-20261206/vansouthrace/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/vansouthrace/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206)

## License

MIT. See [LICENSE](LICENSE).
