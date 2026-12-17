"""Write the scorched-rice salvage text for a make.fun bounty entry."""

import os
import sys
from pathlib import Path

TEXT = "Three steps, no promises: heat off, because burnt starch keeps bittering while it's hot; the top two inches out with a dry spoon, because scraping mixes ash through rice; a cloth under the lid ten minutes, because steam carries the smell back down."


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = Path(output_dir())
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
