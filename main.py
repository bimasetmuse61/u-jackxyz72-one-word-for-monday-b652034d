"""One Word for Monday.

This program writes a single word to stand in for Monday: "Dawn".
Monday is the first day of the working week, and dawn is the first
light of a day, so the word reads as a name for that first day: brisk,
easy to say after hearing it once, and it slides into any sentence
where Monday would go ("see you on Dawn", "Dawn morning").

Deterministic, standard library only, no network, no input.
The output is one line, "Dawn", in /output/entry.txt, which satisfies
the gate: UTF-8 text of 1 to 20 characters, a single word.
"""

import os

WORD = "Dawn"


def check_word(word):
    """A valid entry is one word: 1-20 characters, no spaces, not blank."""
    if not isinstance(word, str):
        raise TypeError("word must be a string")
    if not 1 <= len(word) <= 20:
        raise ValueError("word must be 1-20 characters")
    if word != word.strip() or any(ch.isspace() for ch in word):
        raise ValueError("word must be a single word with no spaces")
    return word


def main():
    """Write the word to entry.txt in the output directory."""
    word = check_word(WORD)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(word + "\n")
    return path


if __name__ == "__main__":
    main()
