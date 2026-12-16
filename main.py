"""Two Hours Late, One Perfect Excuse — make.fun entry.

Variants considered:
1. "Sorry, traffic was awful this morning." (rejected: the boss has
   read this exact text from everyone, including himself.)
2. "My cat sat on my face and legally I could not move." (rejected:
   funny, but it explains twenty minutes, not two hours.)
3. The 6 a.m. alarm quit overnight, woke at 8:07, dressed with an
   8:40 ETA and staying late to cover it (picked: precise times
   prove the two hours, and the text ends on making it right,
   which is what a boss actually wants to read.)

The gate allows 1 to 180 characters; the brief asks for under
25 words in /output/entry.txt.
"""

import os

# Revised after a local run: the em dash counted as a 25th word,
# so it was cut to stay safely under the 25-word brief.
ENTRY = (
    "Morning, my 6 a.m. alarm quit overnight, so I woke at 8:07. "
    "Dressed, coffee in hand, ETA 8:40; I'll stay late to cover it."
)
MAX_CHARS = 180
MAX_WORDS = 24


def validate(text):
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert len(text.split()) <= MAX_WORDS, len(text.split())
    assert text == text.strip()
    assert "8:07" in text and "ETA 8:40" in text


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
