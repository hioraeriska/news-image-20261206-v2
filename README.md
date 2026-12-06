# The World in One Day — Sunday 6 December 2026

[![Competition](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/c/news-image-20261206)
[![Rank](https://make.fun/badge/news-image-20261206/hioraeriska/news-image-20261206-v2/rank.svg)](https://make.fun/c/news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/hioraeriska/news-image-20261206-v2/reward.svg)](https://make.fun/c/news-image-20261206)

A single 1024×1024 newspaper front page that sums up the world news of
Sunday 6 December 2026 in one image. Cream broadsheet, dark masthead, a
huge white serif date, three illustrated hero stories, a labelled stat
strip, a six-point UTC timeline, seven more stories in pictures, a
numbered world map, eight briefs, and a DATE CHECK footer.

## The 18 stories (all verified from the web on 6 Dec 2026, all sourced)

Heroes: (1) First military execution in 65 years — Nidal Hasan executed by
firing squad at Fort Hood, Texas (Reuters / AP). (2) Siege at the gold
mine — Reko Diq copper-gold mine stormed, 8 killed, hostages taken,
including 2 Australians (AP / Pakistan govt). (3) 26 die in tunnel fire —
a truck tyre fire traps drivers in the Jikeng tunnel, Fujian (Xinhua / AP).

In pictures: F-16 down off Oman, pilot rescued by a drone boat
(CENTCOM / WSJ); Gambia results, Barrow ahead (The Gauge); F1 finale in
Abu Dhabi, Hadjar on pole (Sky Sports); mehndi joins UNESCO's heritage
list (UNESCO); Papua riots kill 62+ (The Gauge); Waltz takes the podium
as press secretary (Truth Social); Gaza tents swamped (Mins News).

Briefs: Saudi intercepts Houthi drones over Riyadh; Eisenkot deadline to
form an Israeli government; al-Sharaa: Syria awaits a new Israeli
government; Hezbollah protests block Beirut roads, day 5; Zelensky: 4
killed in a Russian assault; Machado convoy attacked in Venezuela;
Ireland qualify for the 2027 Women's World Cup; OpenAI + Anthropic flag
flaws in internet crypto, NSA told.

Timeline (UTC, all 6 Dec): 00:14 Barrow wins Banjul; 03:00 Barrow leads
49%; 03:56 Houthi missile downed over Riyadh; 13:00 F1 finale; 17:00
College Playoff field set; midnight Eisenkot deadline. The footer lists
what was left out because it is not 6 December: Chelsea 3–0 Liverpool
(5 Dec), US jobs −6,000 (5 Dec), Indiana 31–21 UCLA (5 Dec). Nothing in
the paper is marked CLAIM — every story is sourced.

## How it is built

`draw.py` (Python 3, Pillow) composes the front page from four generated
scene illustrations (assets, flat editorial newspaper style, no text) and
three small scenes drawn in code, then writes `assets/entry.png`
(1024×1024, under 1 MiB). `main.py` (stdlib only) copies
`assets/entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` and validates it is
a real PNG under 1 MiB. The program runs with no network. Deterministic:
both programs produce byte-identical output on repeat runs.

## Run

```
python3 draw.py        # renders assets/entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.png
```
