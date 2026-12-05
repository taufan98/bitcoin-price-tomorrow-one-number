# Bitcoin Price Tomorrow: One Number, One Reason

Entry for the [make.fun bounty](https://make.fun/c/u-jackxyz72-bitcoin-price-tomorrow-one-number-one-b65aaf2f)
"Bitcoin Price Tomorrow: One Number, One Reason" ($2, free entry).

## Entry

> Bitcoin closes at $43,500 on 2026-12-07. Bitcoin reclaimed the $43,000 level intraday and buyers are defending that round number into the daily close, so the reclaim extends toward $43,500.

The call is for the Binance BTC/USDT daily close at 00:00 UTC on 2026-12-07
(the day after the entry deadline of 2026-12-06 16:05 UTC).

## Anchor price (fetched live at build time)

- **2026-12-05 ~16:58 UTC** — CoinGecko: **$43,096**;
  Coinbase spot: **$43,315.375**
- Reference check ~16:52 UTC the same day: CoinGecko ~$42,942,
  Coinbase ~$42,933 — the price was climbing intraday, which the
  $43,500 call follows: a modest continuation above the reclaimed
  $43,000 round-number level.

## How to run

```sh
python3 main.py
```

Writes the entry text deterministically to `/output/entry.txt`
(no network access at runtime). Set `ENTRY_OUTPUT` to write elsewhere
for local testing:

```sh
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

The output is byte-identical on every run.
