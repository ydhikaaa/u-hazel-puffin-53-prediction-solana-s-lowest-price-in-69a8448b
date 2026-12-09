"""Solana lowest-price call for the next 24 hours (Hazel-puffin).

The entry is one line: a single predicted lowest SOL price in USD,
plus a few words on why. The program writes that line to
/output/entry.txt, deterministically: the call was researched at build
time and is fixed here, so the two grading runs produce byte-identical
output. No clock, no randomness, no network, no files read.

The call (researched 2026-12-09, ~10:45 WIB):
- SOL ~$59.95 (Binance $59.96, Coinbase $59.92), 24h range $58.54-$61.14.
- The $58.50 zone was tapped three days running: Dec 7 low $58.94,
  Dec 8 low $58.68, today low $58.54.
- The last clean low below it is Dec 6 at $56.49.
- SOL is down ~17% in a week and ~31% in a month: sellers in control.
So the call is a flush that retests the exact Dec 6 low — one exact
number, a bold -6% dip, backed by a concrete level and three tests.
"""

import os

ENTRY = "$56.49 \u2014 SOL retests the Dec 6 low after $58.50 was tapped three days running; down 17% in a week, sellers in control."


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read the file back: the grading runs must see exactly this line,
    # so a partial or mistyped write fails loudly here, not in the gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt does not match the call"


if __name__ == "__main__":
    main()
