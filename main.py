"""Drop It Like It's Prod — make.fun entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives the
moment it realises the production database is gone. Standard library only,
deterministic: the same line every run.

Usage:
    python3 main.py [--output DIR]

The entry gate requires /output/entry.txt to hold UTF-8 text of 1 to 280
characters, so this program validates the line before writing it and reads
the file back afterwards to prove what landed on disk is exactly the line.
"""

import argparse
import os
import sys

LINE = (
    "Good news: the production database is now fully consistent \u2014 "
    "all zero of its tables agree it no longer exists. "
    "The backup was stored inside the database, "
    "which felt efficient at the time."
)

MIN_CHARS = 1
MAX_CHARS = 280


def write_entry(output_dir: str) -> str:
    """Validate the line, write it, read it back and return the path."""
    if not MIN_CHARS <= len(LINE) <= MAX_CHARS:
        sys.exit(
            f"entry line is {len(LINE)} characters, "
            f"outside the {MIN_CHARS}-{MAX_CHARS} gate"
        )
    if "\n" in LINE or "\r" in LINE:
        sys.exit("entry line must be a single line")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        sys.exit("read-back mismatch: entry.txt does not hold the line")
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default=os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"),
        help="directory to write entry.txt into (default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args()
    path = write_entry(args.output)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
