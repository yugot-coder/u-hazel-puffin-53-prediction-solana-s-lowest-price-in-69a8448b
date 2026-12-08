#!/usr/bin/env python3
"""Entry for make.fun bounty u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.

Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why.

Research (build time, 2026-12-08 ~21:24 WIB, CoinGecko public API):
  SOL $59.69, down 1.89% in 24h, 24h low $58.78, 24h high $62.13.
  Price is sliding toward today's low after failing the $62.13 high.
  The call: $57.50 breaks the round $58 level below today's $58.78 low —
  a bold, checkable, single exact number, no range, no hedge, no caveat.

Standard library only. Deterministic: no network, no randomness, no clock.
The price is hard-coded from build-time research because the grading
sandbox is offline.
"""

import os

LINE = "$57.50 \u2014 SOL breaks $58 after rejecting $62.13 and sliding to its $58.78 low, down 1.9% in 24h."

def main():
    # Gate (competition rules): one line, UTF-8, 1-180 characters.
    assert 1 <= len(LINE) <= 180, f"line must be 1-180 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert "$" in LINE, "line must name one exact USD price"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
