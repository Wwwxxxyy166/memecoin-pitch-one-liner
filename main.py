"""One-line entry for the "One-Line Memecoin Pitch" bounty on make.fun.

Writes the single approved pitch line to /output/entry.txt.
"""

from pathlib import Path

LINE = "Meet $NAP: the coin for people who bought the top, napped through the dip, and woke up rich in spirit."

# The output path is fixed by the make.fun one-liner format, so the
# directory is created here rather than taken from any argument.
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the line, with no trailing newline.
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
