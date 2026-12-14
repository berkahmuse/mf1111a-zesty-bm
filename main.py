#!/usr/bin/env python3
"""Write the one-line late excuse entry for the make.fun bounty."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late, my GPS rerouted me through my childhood "
    "and I had to stop and wave at everyone I used to be."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
