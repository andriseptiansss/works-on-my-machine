#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Revised: named the city and the hour, punch is the checkout
that only exists before lunch. Writes the excuse to
<MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Gate from RULES.txt: UTF-8, 1 to 200 characters.
"""

import os
from pathlib import Path

LINE = (
    "it works on my machine, honest. i tested at 11am here in jakarta, "
    "prod runs on utc, turns out our checkout only exists before lunch."
)

MIN_LEN = 1
MAX_LEN = 200


def main() -> None:
    if not MIN_LEN <= len(LINE) <= MAX_LEN or not LINE.strip():
        raise ValueError(f"entry must be {MIN_LEN}-{MAX_LEN} chars, got {len(LINE)}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
