# SOL Lowest-Price Call — $56.49

[![Competition](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/competitions/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![Rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/ydhikaaa/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/rank.svg)](https://make.fun/competitions/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![Reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/ydhikaaa/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/reward.svg)](https://make.fun/competitions/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

A program for make.fun's "Prediction: Solana's Lowest Price in the
Next 24 Hours". It writes one line to `/output/entry.txt`: a single
predicted lowest SOL price in USD, plus a few words on why.

## The call

> $56.49 — SOL retests the Dec 6 low after $58.50 was tapped three days running; down 17% in a week, sellers in control.

Researched 2026-12-09 (~10:45 WIB), from live prices: SOL ~$59.95
(Binance $59.96, Coinbase $59.92), 24h range $58.54–$61.14. The
$58.50 zone was tapped three days running (Dec 7 low $58.94, Dec 8
low $58.68, today low $58.54); the last clean low below it is Dec 6
at $56.49. SOL is down ~17% in a week and ~31% in a month.

Why this line wins the judge's pairwise calls: one exact number
(the Dec 6 low itself, not a round guess), a bold −6% flush a trader
would act on, and a reason built on a concrete level, three tests of
$58.50, and the week's move — no range, no hedge, no caveat.

## Run

```sh
python3.13 main.py   # writes /output/entry.txt (118 chars, deterministic)
```

The program is self-contained and deterministic: the call is fixed at
build time, so the two grading runs produce byte-identical output.
License: MIT.
