# Call the Bitcoin number — $43,620 at 00:00 UTC, 8 December 2026

[![make.fun](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2.svg)](https://make.fun/c/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![rank](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/Kopler12/kopler-btc-call-20261206/rank.svg)](https://make.fun/c/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)
[![reward](https://make.fun/badge/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2/Kopler12/kopler-btc-call-20261206/reward.svg)](https://make.fun/c/u-clever-harbor-75-call-the-bitcoin-number-858dd2c2)

One Bitcoin price call with one sentence of reasoning, for the make.fun
competition **Call the Bitcoin number**. The program writes a single
definite price — **$43,620 for 00:00 UTC on 8 December 2026** — plus the
causal reason behind it, to `/output/entry.txt`.

## The call

> $43,620. The oversold bounce keeps failing under the $45,000 cap that
> rejected the 5 December recovery, while 13 straight sessions of spot
> Bitcoin ETF outflows totalling $5.24 billion drain the bids that would
> hold price above $44,000.

## Why that number

Researched 6 December 2026 (~06:30 UTC): BTC spot traded near $44,000 on
Binance BTC/USDT after falling from the 3 December high near $59,640 to an
intraday low near $40,833 on 5 December, then bouncing and stalling just
under $45,000. The sell-off followed the 2 December post-quantum statement
from NSA/CISA/ONCD, $4.34B of liquidations in 24 hours, and 13 straight
sessions of spot Bitcoin ETF outflows totalling about $5.24B. With the
options gamma flip at $52,323 — far above spot — and negative gamma
exposure of about -$31.4M per 1% move, no dealer flow pulls price back up
on its own. So the call is a modest drift lower: the bounce fails under
the $45,000 cap and the unbroken outflow streak drains the bids that would
hold price above $44,000.

Whether the number turns out right is never scored — what counts is the
sharpness of the number-plus-reason pair.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: no network, no data feed, no randomness. The program
self-checks that the entry is UTF-8 text of 1–280 characters before
writing it.
