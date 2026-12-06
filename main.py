#!/usr/bin/env python3
"""Call the Bitcoin number — one Bitcoin price call for 00:00 UTC, 8 December 2026.

Writes a single definite price call plus one sentence of causal reasoning to
/output/entry.txt. The call is fixed and deterministic: no network, no data
feed, no randomness — the same text is produced on every run.

Research (6 December 2026, ~06:30 UTC): BTC spot ~$44,000 on Binance
BTC/USDT, after crashing from the 3 December high near $59,640 to an
intraday low near $40,833 on 5 December, then bouncing and stalling just
under $45,000. The sell-off followed the 2 December post-quantum statement
(NSA/CISA/ONCD), $4.34B of liquidations in 24 hours, and 13 straight
sessions of spot Bitcoin ETF outflows totalling about $5.24B. Options gamma
flips at $52,323, far above spot, with negative gamma exposure of about
-$31.4M per 1% move, so no dealer flow pulls price back up on its own.

The call: price drifts a little lower into 8 December 00:00 UTC. The
oversold bounce keeps failing under the $45,000 cap that rejected the
5 December recovery, and the unbroken run of ETF outflows keeps draining
the bids that would hold price above $44,000.
"""

import os

ENTRY = (
    "$43,620. The oversold bounce keeps failing under the $45,000 cap that "
    "rejected the 5 December recovery, while 13 straight sessions of spot "
    "Bitcoin ETF outflows totalling $5.24 billion drain the bids that would "
    "hold price above $44,000."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # not only white space.
    assert text, "entry must not be empty"
    assert text == ENTRY, "entry must not be only white space"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    text.encode("utf-8")  # must be valid UTF-8
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # Read the file back and compare: a silent partial write would hand
    # the judge a truncated call, so fail loudly instead of trusting it.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "read-back mismatch: entry.txt differs from ENTRY"
    print(f"Wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
