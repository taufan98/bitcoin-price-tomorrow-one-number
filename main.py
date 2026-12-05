"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes the entry text deterministically to /output/entry.txt (or to the
path in ENTRY_OUTPUT when set, for local testing). No network access at
runtime: the price call and its reason are fixed in this file, anchored on
the live BTC price fetched at build time (2026-12-05 ~16:58 UTC:
CoinGecko $43,096, Coinbase $43,315.375).
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin closes at $43,500 on 2026-12-07. "
    "Bitcoin reclaimed the $43,000 level intraday and buyers are "
    "defending that round number into the daily close, so the reclaim "
    "extends toward $43,500."
)

OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
