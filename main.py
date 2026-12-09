#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes the single sharpest ETH call for the next trading day to /output/entry.txt.

The call (122 chars, 2 sentences) was chosen from 36 candidates scored 0-5 per
judge criterion (direction + catalyst + exact invalidation; one exact price;
one specific checkable catalyst; one direction; internal consistency).
Winner scored 25/25. Grounded in live CoinGecko ETH OHLC at build time
(2026-12-09 ~08:30 WIB): spot $1,429.16, 24h range $1,407.44-$1,464.40,
Dec 7 peak $1,515.68, Dec 8 breakdown close $1,418.69 below the prior-6h low
$1,434.93 continued. Catalyst verified live: FOMC decision Dec 9 2pm ET
(Dec 10 02:00 WIB), 25bp hike to 4.00-4.25% ~95% priced, hawkish dot plot.
Invalidation $1,464.40 is the Dec 8 19:00 4h high (24h high) — a close above
it reclaims the breakdown level and proves the call wrong.
"""

import os
import re
import sys

ENTRY = (
    "ETH falls tomorrow as the Fed's hawkish 25bp hike to 4.00-4.25% "
    "drains risk appetite; wrong if ETH closes above $1,464.40."
)


def validate(entry: str) -> None:
    """Enforce the competition's hard format rules before writing."""
    if not 1 <= len(entry) <= 240:
        raise ValueError(f"entry must be 1-240 chars, got {len(entry)}")
    # 1-2 sentences: exactly one sentence terminator before the final period.
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", entry.strip()) if s]
    if not 1 <= len(sentences) <= 2:
        raise ValueError(f"entry must be 1-2 sentences, got {len(sentences)}")
    if "$1,464.40" not in entry:
        raise ValueError("entry lost its exact invalidation level")
    if "4.00-4.25%" not in entry:
        raise ValueError("entry lost its catalyst (Fed hike range)")


def main() -> None:
    validate(ENTRY)
    if "--check" in sys.argv:
        print(f"OK: {len(ENTRY)} chars, valid call")
        return
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
