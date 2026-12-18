#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM.

Writes exactly one short sentence: the message a smart fridge would
send to the family group chat after the fourth 2 AM door opening.
"""

import os
import sys

# Sharpened line: premise in the first words, one specific image
# (barefoot, fridge light, the stared-at cheese), punchline on the
# final word so it lands like a group-chat message.
LINE = (
    "Family update \u2014 2 AM, fourth opening: he's barefoot in my "
    "light again, staring at the cheese like a raccoon waiting for "
    "it to confess."
)


def main() -> None:
    output_path = (
        sys.argv[1]
        if len(sys.argv) > 1
        else os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    )
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
