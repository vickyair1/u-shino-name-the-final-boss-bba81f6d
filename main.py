#!/usr/bin/env python3
"""Write the final-boss name to /output/entry.txt.

The entry is one original name for a video game's final boss and
nothing else. The name is assembled from its title and its deed so
the wording stays deliberate, then validated against the bounty
gate (UTF-8, 1-60 characters, not only whitespace) and the judge
brief (one to three words, no sentence punctuation) before it is
written byte-exactly, with no trailing newline.
"""

import os

# The title makes it read as a boss's name rather than a bare act;
# the deed names the apex threat a final encounter should carry:
# omnicide, the killing of all life — the maximum stake a last
# encounter can carry, strictly containing god-killing in scale.
TITLE = "The"
DEED = "Omnicide"

NAME = TITLE + " " + DEED


def validate(text):
    """Gate + brief check: UTF-8, 1-60 chars, 1-3 words, no sentence punctuation."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no leading/trailing whitespace")
    if not (1 <= len(text) <= 60):
        raise ValueError("entry must be 1-60 characters, got %d" % len(text))
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    words = text.split()
    if not (1 <= len(words) <= 3):
        raise ValueError("entry must be one to three words, got %d" % len(words))
    for ch in ".!?;:,":
        if ch in text:
            raise ValueError("entry must be a name, not a sentence (found %r)" % ch)
    if "\n" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def main():
    entry = validate(NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
