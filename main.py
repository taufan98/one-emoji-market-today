#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry
(u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7).

Writes exactly one emoji, U+1FA78 BLOOD DROP, to /output/entry.txt.
No words, no caption, no explanation — just the emoji, as the kit
requires ("one line of text holding exactly one emoji and nothing
else — no words, no other characters").

Market context (2026-12-05, ~16:59 UTC, CoinGecko):
  BTC $42,908, down 15.5% in 24h; ETH $1,299.03, down 16.6% in 24h
  (Coinbase spot at the same minute: BTC $43,308.99, ETH $1,309.28).
  A violent single-day crash — a bloodbath, not a slow bleed.

Candidate emoji weighed against the judge brief:
  1. 🩸 Blood Drop — "bloodbath", the word traders actually use for a
     -15% day. Sharp, deadpan, legible at a glance, specific to today.
  2. 🫠 Melting Face — portfolio melting as you watch; meme-funny and
     very "today", but softer than the bloodbath read.
  3. 🪦 Headstone — "RIP, market's dead"; punchy, but the joke is
     generic and leans on shock value, which the brief discounts.
  4. 💥 Collision — the market blew up; true, but any crash day could
     wear it — not picked for today specifically.
  5. 📉 Chart Decreasing — the most literal read, but also the most
     generic: any red day. Almost certainly a house anchor text too,
     and an entry byte-identical to a house text never enters the
     playoff, so the obvious pick is a bad pick.

Pick: 🩸. It is the funniest, sharpest single-glyph read on a day when
both BTC and ETH fell more than 15% — it says "bloodbath" with no
words at all, and it could only be the pick for a day like this one.

Deterministic: no network, no randomness, no clock — the same bytes
every run.
"""

import os
from pathlib import Path

EMOJI = "\U0001FA78"  # 🩸 Blood Drop


def main() -> None:
    # Exactly one emoji, no trailing newline, so the file is
    # byte-for-byte the single emoji (4 bytes UTF-8).
    assert len(EMOJI) == 1, "entry must be exactly one emoji"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EMOJI, encoding="utf-8")


if __name__ == "__main__":
    main()
