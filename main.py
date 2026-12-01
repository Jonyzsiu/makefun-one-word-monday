"""One Word for Monday — make.fun entry.

Writes a single replacement word for Monday to /output/entry.txt.

The word is "Lundi": the French name for Monday, and therefore a real
calendar day-name, not an invented pun or a description. It is one word,
two syllables, easy to say out loud and to remember after hearing it once,
brisk rather than gloomy, and it slides into any sentence where Monday
would go ("See you Lundi", "Lundi morning", "next Lundi").
"""

import os
import sys

WORD = "Lundi"
OUTPUT_PATH = "/output/entry.txt"


def validate(word: str) -> None:
    """Guard the gate: 1-20 UTF-8 chars, a single word, not whitespace."""
    if not word:
        raise ValueError("word is empty")
    if len(word) > 20:
        raise ValueError(f"word is {len(word)} chars, over the 20-char gate")
    if word != word.strip() or any(ch.isspace() for ch in word):
        raise ValueError("word must be a single word with no whitespace")
    if not word.isalpha():
        raise ValueError("word must contain letters only")


def main() -> int:
    validate(WORD)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    # Verify-after-write: the file on disk must be exactly the word.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != WORD:
        print(f"ERROR: wrote {written!r}, expected {WORD!r}", file=sys.stderr)
        return 1
    validate(written)
    print(f"Wrote {WORD!r} to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
