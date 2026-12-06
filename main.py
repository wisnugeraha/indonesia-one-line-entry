#!/usr/bin/env python3
"""make.fun entry: "Indonesia in One Line".

Competition u-rainaaprilia-indonesia-in-one-line-13ce195d.
One line promoting Indonesia to the world — islands, a sunrise over
Bromo, and a plate of rendang. The program writes it to
/output/entry.txt, where the house gate checks the file is UTF-8 text
of 1 to 280 characters, not only white space. The same gate runs here
before and after the write, so a bad artifact is caught locally first.

Standard library only; runs under python3.13 with no network.
"""

import os
import sys

# Longest entry the house gate accepts, in characters.
MAX_CHARS = 280

# The file the house scorer reads.
OUTPUT_PATH = os.path.join("/output", "entry.txt")

# The entry: islands, a Bromo sunrise, and rendang that ruins every
# other holiday.
INDONESIA_LINE = (
    "Indonesia: 17,000 islands, one sunrise over Bromo, and a plate "
    "of rendang that will ruin every other holiday you've ever taken."
)


def gate(text: str) -> str:
    """Apply the house gate to the entry text before it is written."""
    if not isinstance(text, str):
        raise SystemExit(f"entry must be text, got {type(text).__name__}")
    if not text.strip():
        raise SystemExit("entry is blank: the gate refuses white space only")
    if text != text.strip():
        raise SystemExit("entry must not carry surrounding white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in text):
        raise SystemExit("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_CHARS} cap"
        )
    encoded = text.encode("utf-8", errors="strict")
    if encoded.decode("utf-8", errors="strict") != text:
        raise SystemExit("entry does not round-trip through UTF-8")
    return text


def emit(text: str) -> None:
    """Write the entry line to the output path, exactly, no newline."""
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)
            fh.flush()
            os.fsync(fh.fileno())
    except OSError as exc:
        raise SystemExit(f"cannot write {OUTPUT_PATH}: {exc}")


def confirm(text: str) -> None:
    """Read the artifact back and hold it to the gate byte for byte."""
    try:
        with open(OUTPUT_PATH, "rb") as fh:
            raw = fh.read()
    except OSError as exc:
        raise SystemExit(f"cannot read back {OUTPUT_PATH}: {exc}")
    if raw != text.encode("utf-8"):
        raise SystemExit(f"{OUTPUT_PATH} does not hold the entry byte for byte")
    gate(raw.decode("utf-8", errors="strict"))


def main() -> int:
    text = gate(INDONESIA_LINE)
    emit(text)
    confirm(text)
    print(f"wrote and confirmed {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
