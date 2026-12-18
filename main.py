#!/usr/bin/env python3
"""Cat's Out-of-Office: write the winning one-line auto-reply.

Gate: /output/entry.txt must be UTF-8, 1-200 characters, not only
whitespace. The line was chosen from seven scored candidates in NOTES.md.
"""

import os

ENTRY = (
    "Auto-reply: my human is on vacation. I am not. I live here, "
    "pay no rent, and your urgent deadline has been batted under the fridge."
)


def check_gate(text: str) -> None:
    """Self-check the sealed gate before writing."""
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    check_gate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
