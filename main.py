"""I Rang, You Negotiated - one line for make.fun."""

import os
from pathlib import Path

LINE = (
    "I did ring; you snoozed me nine times, called me dramatic, and then "
    "acted betrayed by the one clock that kept its promises."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
