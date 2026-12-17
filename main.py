#!/usr/bin/env python3
"""One line: the funniest excuse for being late to work.

Writes a single 138-character excuse to /output/entry.txt.
Standard library only; no input is read, no network is used.
"""

import os
from pathlib import Path

EXCUSE = (
    "I left on time, but the lift stopped at every floor for other late "
    "people, and by the lobby we'd formed a union and voted to start at ten."
)


def main() -> None:
    # One message, one file: the judge reads exactly this line, nothing else.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = EXCUSE
    assert 1 <= len(text) <= 140, f"excuse is {len(text)} chars, must be 1-140"
    assert text == text.strip(), "excuse must be a single trimmed line"
    assert "\n" not in text, "excuse must be one line"
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
