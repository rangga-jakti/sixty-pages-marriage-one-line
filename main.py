"""Emit the chosen excuse for the printer mix-up.

The program is deliberately boring around the joke: fixed text, no
network calls, no clock reads, and no input from the environment
besides the output folder. Boring plumbing keeps the grade stable.
"""

import os
from pathlib import Path

LINE = (
    "The library printer gave me my boarding pass, then 60 pages of a "
    "stranger's divorce, and I had to return his whole marriage."
)


def check_gate(text: str) -> None:
    # Reject anything the judge gate would refuse, before writing.
    size = len(text.encode("utf-8"))
    if size < 1 or size > 200:
        raise ValueError("excuse must fit the 200 byte gate")
    if text.strip() != text or "\n" in text:
        raise ValueError("excuse must be a single trimmed line")


def main() -> None:
    check_gate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
