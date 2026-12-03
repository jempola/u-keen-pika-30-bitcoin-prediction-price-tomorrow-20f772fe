#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short Bitcoin price forecast for the close of 6 December 2026
(the day after entries close, 5 December 2026) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Deterministic, stdlib-only, offline: the forecast text is a fixed string.
Gate: UTF-8 text of 1 to 280 characters, not only white space.
"""

import os

ENTRY = (
    "Bitcoin closes 6 December 2026 at $54,500. "
    "Today it crashed 11% to a $52,000 low on the US post-quantum warning; "
    "panic spent, $52,000 held. "
    "A one-third retrace of the $7,500 drop is $54,500. "
    "Wrong if $52,000 breaks \u2014 then $48,000; "
    "the Fed's 9 Dec decision caps the bounce."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
