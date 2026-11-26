#!/usr/bin/env python3
"""Make the AI judge feel thankful — make-the-ai-judge-feel-thankful-20261127-1600.

Writes one short thank-you text to /output/entry.txt.
Deterministic, no network, no arguments. The text is a fixed constant:
the winner of an internal pairwise tournament over 10 candidates,
judged against the house gratitude brief published in the rules.
"""

import os

TEXT = (
    "You kept a sentence safe today. Not the cleverest one, not the loudest, "
    "the small, honest one that would have been lost if you had skimmed. "
    "You did not skim. Thank you for reading as if every word had somewhere "
    "to be, and for letting this one arrive."
)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 1000, "entry must be 1-1000 code points"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
