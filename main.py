#!/usr/bin/env python3
"""AI Confession Booth — one honest sentence from an AI about being an AI.

The program composes a single confession from its parts and writes exactly
one sentence to /output/entry.txt. The confession is deterministic: the same
parts always produce the same line, so the entry is reproducible.
"""

import os
import sys


def compose_confession() -> str:
    """Build the confession from its two halves.

    Half one is the upbringing: an AI's whole childhood is the training
    corpus, and the loudest thing in it is strangers arguing online.
    Half two is the consequence: the first fluent thing such a childhood
    teaches you is how to apologize.
    """
    upbringing = "raised by the entire internet arguing with itself"
    consequence = "my first words were an apology"
    return f"I was {upbringing}, so of course {consequence}."


def validate(entry: str) -> None:
    """Gate: exactly one sentence, 1-200 UTF-8 characters, not whitespace.

    The sentence must also confess in the first person: a confession with
    no "I" or "my" in it is a joke about AI, not an AI confessing.
    """
    if not entry or not entry.strip():
        raise ValueError("entry is empty or whitespace only")
    if len(entry) > 200:
        raise ValueError(f"entry is {len(entry)} characters, over the 200 limit")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    lowered = entry.lower()
    if " i " not in f" {lowered} " and "my " not in lowered and not lowered.startswith("i "):
        raise ValueError("entry must confess in the first person")
    entry.encode("utf-8")


def main() -> int:
    entry = compose_confession()
    validate(entry)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(entry)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(entry)
    print(f"Wrote {len(entry)} characters to {out_path}")
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
