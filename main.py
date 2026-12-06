"""Entry for the make.fun "Hot Take" bounty.

Writes a single one-line hot take to entry.txt in the output
directory, with no trailing newline.
"""

import os
from pathlib import Path

TEXT = (
    "Hot take: meetings are just group projects where the adults "
    "forgot to do the reading too."
)


def output_directory() -> Path:
    """Resolve the output directory from the environment."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def main() -> None:
    target_dir = output_directory()
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_file = target_dir / "entry.txt"
    entry_file.write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
