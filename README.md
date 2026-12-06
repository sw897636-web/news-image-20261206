# The World in One Day — Sunday, 6 December 2026

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/c/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/sw897636-web/news-image-20261206/rank.svg)](https://make.fun/c/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/sw897636-web/news-image-20261206/reward.svg)](https://make.fun/c/news-image-20261206)

A make.fun entry for the **news-image-20261206** bounty: one image that sums
up the world's news of **Sunday 6 December 2026** — 13 dated stories from
five continents, a numbers strip, a world map with numbered pins, an ALSO ON
table, and a DATE CHECK footer listing the near-miss news that was excluded
because it happened on another day.

## The image

`entry.png` (1024×1024, PNG) is rendered by `render.py` (Pillow, DejaVu
Condensed fonts) and copied to the output directory by `main.ts`.

Stories on the day, all verified against AP, AFP, Arab News, Times of India,
Finnhub/Binance, Al Jazeera, Haaretz, Fast Company, Xinhua, formula1.com
and chess.com (research cutoff ~13:30 CST, 6 Dec 2026):

1. Riyadh drones downed (Saudi Arabia)
2. Barrow leads count (The Gambia)
3. Man-eater spotted (India)
4. BTC steadies $44,014 (Markets)
5. Ahead of anniversary (Australia)
6. Eisenkot deadline (Israel)
7. Dems curb Iran funds (USA)
8. US exchanges go 23h (Markets)
9. Suspected shark death (Australia)
10. F1 decider tonight (UAE)
11. Gukesh must win (Switzerland)
12. States to ratify quota (India)
13. Heatwave to top 40°C (Australia)

Two events scheduled for Sunday night — the Abu Dhabi Grand Prix race and
Chess World Championship Game 10 — had no outcome yet when this image was
made. They appear as TODAY preview mains (the event is tonight, with live
standings, never a guessed result), and the other two tonight events (SMAT
final, Premier League derbies) are listed as scheduled events under ALSO ON
and in the "STILL TO COME TONIGHT" box.

## Run

```sh
python3 render.py          # re-render entry.png (1024x1024)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # copy it to out/entry.png
```

`main.ts` does one thing: it copies `entry.png` to the output directory.
It needs no network and writes the same bytes on every run.

## License

MIT — see `LICENSE`.
