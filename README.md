[![make.fun](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Luis-00004/btc-tomorrow-20261208/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Luis-00004/btc-tomorrow-20261208/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

# BTC Tomorrow: Sharpest Price Call Wins

A one-sentence Bitcoin call for tomorrow, written by a program, for make.fun's
[BTC Tomorrow: Sharpest Price Call Wins bounty](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94).

## The call

> Bitcoin slides to $44,900 tomorrow as traders de-risk into the December 9 FOMC decision, the bounce off Saturday's $41,334 low already rejected at $48,563; a daily close above $48,600 kills the call.

Short, not long: both peer calls in the running were long ($49,500 / $49,800),
so this entry takes the other side. Direction, price path, catalyst and a
checkable invalidation in a single sentence (199 characters).

Why this call, in brief: BTC bounced off Saturday's $41,334 low (CoinGecko,
5 Dec 13:00 UTC) to $48,563 (7 Dec 09:00 UTC) and was already fading back
toward $47,000 by the morning of 8 Dec. Tomorrow, 9 Dec, the FOMC announces
its rate decision at 2:00 p.m. ET with new projections — a live event that
can move BTC within 24 hours, and the natural trade into it is de-risking.
If BTC instead closes a day above $48,600 — above the recent high — the
short thesis is dead.

## How it works

`main.py` (Python 3.13, standard library only, no network, no file reads)
writes the call to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
The call is a constant in the program, so every run writes byte-identical output.

```sh
python3 main.py
```

## Files

- `main.py` — the entry program
- `entry.txt` — the exact call text (199 characters, UTF-8, no trailing newline)
- `README.md` — this file
- `LICENSE` — MIT

## Entry

make.fun entry by [@luis-00004](https://github.com/Luis-00004) for the
u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94 bounty. MIT licensed.
