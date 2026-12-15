"""Write one late excuse to the output directory.

Deterministic and standard library only: no network, no clock, no input.
The line is 124 bytes, inside the 1 to 200 character gate.
"""

import os
from pathlib import Path

LINE = (
    "The library printer gave me my boarding pass, then 60 pages of a "
    "stranger's divorce, and I had to return his whole marriage."
)


def main() -> None:
    # Gate check first, so a bad edit fails here instead of on the server.
    if not 1 <= len(LINE.encode("utf-8")) <= 200 or "\n" in LINE:
        raise ValueError("entry must be one line of 1 to 200 bytes")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
