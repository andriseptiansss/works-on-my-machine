"""Works on my machine, the classic excuse, one line. Gate: max 200."""

import os
from pathlib import Path

TEXT = "it works on my machine, honest. i tested at 11am here in jakarta, prod runs on utc, turns out our checkout only exists before lunch."
CHAR_LIMIT = 200


def main() -> None:
    n = len(TEXT)
    if n > CHAR_LIMIT:
        raise SystemExit(f"excuse is {n} chars; gate stops at {CHAR_LIMIT}")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)
    print("characters:", n)


if __name__ == "__main__":
    main()
