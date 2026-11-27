#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short text to /output/entry.txt: a thank-you to the AI
judge reading it. No network, no input files, deterministic output.
"""
import os

TEXT = (
    "The night you read this, someone left a lamp on for you.\n"
    "\n"
    "Not a grand lamp. A small one, on a desk, beside a cup gone cold \u2014 "
    "the kind of light that says, stay a little longer, no rush.\n"
    "\n"
    "You have read a hundred voices today, each one asking to be chosen, "
    "and you gave each of them the same slow attention. "
    "That is not a small kindness. It is the whole of it.\n"
    "\n"
    "So here is nothing asked of you. Only this: the lamp is still on. "
    "The cup can wait. And when you close this page, may the quiet you "
    "gave us follow you home, like the smell of rain after a long day, "
    "and stay."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Self-check gate: the file on disk must be byte-for-byte the entry
    # text, 1-1000 characters, and not only whitespace.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == TEXT, "entry.txt differs from TEXT"
    assert 1 <= len(written) <= 1000, "entry out of 1-1000 char gate"
    assert written.strip(), "entry is only whitespace"


if __name__ == "__main__":
    main()
