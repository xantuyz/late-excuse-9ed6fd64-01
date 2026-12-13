"""Write one funny excuse for being late to entry.txt."""

import os
import sys
from pathlib import Path

LINE = "Sorry I'm late. My shadow quit at noon, so I had to cover both our shifts."


def output_dir() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    check(LINE)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
