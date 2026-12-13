#!/usr/bin/env python3
"""One exact Bitcoin call for Friday Dec 18, with the single flow reason behind it.

Spot was about $48,467 on 2026-12-13. US spot ETFs took in about $571M in
the week ending Dec 11, ending six straight outflow weeks, so the call is a
modest grind higher as returning dip buyers meet thin holiday offers.
"""

import os

LINE = (
    "BTC $49,850 on Friday Dec 18: $571M of spot-ETF inflows ended six "
    "outflow weeks, so returning dip buyers meet thin holiday offers and "
    "grind price higher."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
