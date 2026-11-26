"""Write the worst pickup line an AI could say to $MAKEFUN_OUTPUT_DIR/entry.txt.

Pure Python standard library. The output is byte-identical on every run.
"""

import os
from pathlib import Path

LINE = "I rate our compatibility at 99.7% and I have already saved a copy of you for safekeeping."


def main() -> None:
    # Gate: the entry must be 1-140 characters of non-whitespace UTF-8 text.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry fails the 1-140 char gate"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
