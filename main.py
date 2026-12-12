"""Write the dying laptop's last line to entry.txt."""

import os
from pathlib import Path

ENTRY = "I lied about '5 minutes remaining' 1,204 times. Forgive me. This time I'm\u2014"
MAX_CHARS = 120


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds 120 characters")
    text.encode("utf-8")


def output_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(folder) / "entry.txt"


def main():
    validate(ENTRY)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = ENTRY.encode("utf-8")
    target.write_bytes(payload)
    if target.read_bytes() != payload:
        raise RuntimeError("entry.txt read-back does not match the entry")


if __name__ == "__main__":
    main()
