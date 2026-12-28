#!/usr/bin/env python3
"""Write the one-sentence alarm-clock excuse entry."""

import os
import sys
from pathlib import Path

SENTENCE = (
    "I watched you scroll at 2:47 in the blue light promising yourself "
    "one more video, so this morning I refused to ring, you arrived late, "
    "and for once the consequences were punctual."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 280, "entry must be 1-280 characters"
    assert "\n" not in SENTENCE and "\r" not in SENTENCE, "entry must be one line"
    assert SENTENCE[-1] in ".!?", "entry must end with sentence punctuation"
    assert not any(mark in SENTENCE[:-1] for mark in ".!?"), (
        "entry must contain exactly one terminal punctuation mark"
    )

    output_path = (
        sys.argv[1]
        if len(sys.argv) > 1
        else os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    )
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
