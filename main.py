"""One Word for Monday — make.fun entry.

The program writes one word, the replacement name for Monday, to
/output/entry.txt. Nothing else is written.
"""

import os
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The word. "Munday" keeps Monday's sound and rhythm in one syllable less:
# it reads as a calendar name, is easy to say and remember after one hearing,
# feels brisk like the first day of a working week, and slides into every
# sentence Monday would go in ("Munday morning", "see you Munday").
WORD = "Munday"


def validated_word(raw: str) -> str:
    word = raw.strip()
    if not word:
        raise ValueError("entry word must not be empty or whitespace only")
    if len(word.split()) != 1:
        raise ValueError("entry must be exactly one word")
    if not 1 <= len(word) <= 20:
        raise ValueError("entry word must be 1-20 characters")
    return word


def main() -> None:
    word = validated_word(WORD)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(word, encoding="utf-8")


if __name__ == "__main__":
    main()
