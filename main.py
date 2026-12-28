#!/usr/bin/env python3
"""Write the one-sentence alarm-clock excuse entry."""

import os
import sys
import tempfile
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
    if path.is_dir():
        raise IsADirectoryError(f"output path is a directory: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)

    # Write to a temporary file in the same directory, flush it to disk,
    # then atomically rename it over the destination. A crash mid-write
    # can therefore never leave a truncated entry file behind: readers
    # either see the previous complete file or the new complete one.
    tmp_fd, tmp_name = tempfile.mkstemp(
        dir=path.parent, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(tmp_fd, "w", encoding="utf-8", newline="\n") as tmp:
            tmp.write(SENTENCE + "\n")
            tmp.flush()
            os.fsync(tmp.fileno())
        os.replace(tmp_name, path)
    except BaseException:
        # Never leave the partial temporary file behind on failure.
        try:
            os.unlink(tmp_name)
        except FileNotFoundError:
            pass
        raise

    # Best-effort fsync of the directory so the rename itself is durable.
    try:
        dir_fd = os.open(path.parent, os.O_RDONLY)
    except OSError:
        return
    try:
        os.fsync(dir_fd)
    except OSError:
        pass
    finally:
        os.close(dir_fd)


if __name__ == "__main__":
    main()
