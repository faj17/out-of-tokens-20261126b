#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence — writes a one-line error message to /output/entry.txt.

An AI agent's error message for running out of tokens mid-sentence.
validate() enforces the competition gate (1-140 chars, not only whitespace)
before anything is written.
"""

import os

SETUP = "Error: token budget exhausted."
PUNCH = "This error message is the last thing I can afford to say."

MAX_CHARS = 140


def assemble() -> str:
    return f"{SETUP} {PUNCH}"


def validate(text: str) -> str:
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    text.encode("utf-8")  # must be valid UTF-8
    return text


def main():
    line = validate(assemble())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
