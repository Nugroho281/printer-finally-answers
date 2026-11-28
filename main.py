"""The Printer Finally Answers — make.fun entry.

Writes the winning one-line comeback to /output/entry.txt by default
(or to argv[1] when given). Pure Python standard library only.
"""

import os
import sys

LINE = "Thump me all afternoon and I will still print exactly what you sent, including the typo."


def validate(text):
    """Enforce the competition gate: 1-240 UTF-8 chars, one line, not blank."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be 1-240 characters")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable
    return text


def main(argv):
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    validate(LINE)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # Read-back verification: what is on disk must be exactly the line.
    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != LINE + "\n":
        raise ValueError("read-back mismatch: file does not match the entry line")
    validate(written.rstrip("\n"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
