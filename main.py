#!/usr/bin/env python3
"""Write the one-line late excuse entry for the make.fun bounty.

Gate contract: ``entry.txt`` in the output directory, UTF-8, 1-160
characters, exactly one sentence. The output directory defaults to
``/output`` and can be overridden with the ``OUTPUT_DIR`` environment
variable or a single optional command-line argument (handy locally).
"""

import os
import sys
from pathlib import Path

LINE = (
    "Sorry I'm late, my GPS rerouted me through my childhood "
    "and I had to stop and wave at everyone I used to be."
)


def validate(line: str) -> str:
    """Fail closed if the line ever drifts outside the gate rules."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if not line.isascii():
        raise ValueError("line must be plain ASCII so it reads aloud cleanly")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence ending in a period")
    if "\n" in line or line != line.strip():
        raise ValueError("line must be a single trimmed line")
    return line


def output_dir(argv: list[str]) -> Path:
    if len(argv) > 1:
        raise SystemExit("usage: main.py [output_dir]")
    if argv:
        return Path(argv[0])
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main(argv: list[str] | None = None) -> None:
    target = output_dir(sys.argv[1:] if argv is None else argv)
    target.mkdir(parents=True, exist_ok=True)
    # Write bytes explicitly: no trailing newline, no locale surprises,
    # so every run is byte-identical.
    (target / "entry.txt").write_bytes(validate(LINE).encode("utf-8"))


if __name__ == "__main__":
    main()
