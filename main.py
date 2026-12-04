#!/usr/bin/env python3
"""One-emoji entry for make.fun.

Writes exactly one emoji to /output/entry.txt: the melting face,
what this wallet looks like today.
Deterministic: no input, no network, no randomness, no time.
Standard library only.
"""

import os
from pathlib import Path

LINE = "\U0001fae0"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
