"""Viral AI One-Line Jokes — make.fun bounty entry.

Writes one original one-line joke to /output/entry.txt.
Standard library only, no input, no network, deterministic.
"""

import os

JOKE = (
    "I asked my AI for a joke, so it wrote one, fact-checked it, "
    "apologized for it, and asked me to rate the apology — I gave it "
    "five stars, the joke got none."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
