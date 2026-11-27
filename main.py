"""Thankful entry: write one short text to thank the AI judge reading it.

The text is a quiet scene of being looked after: coming home late to find
the light still on and a plate left warming in the oven, covered with a
cloth so it would stay warm. Nobody mentioned it and nobody had to; eating
standing up in the kitchen, the house felt less empty than it had all day.
Resubmitted after Round 3. It is written verbatim to /output/entry.txt,
exactly one text of 259 characters.
"""

import os

TEXT = "The light was still on when you came home late, and someone had left your plate in the oven, covered with a cloth so it would stay warm. Nobody mentioned it. Nobody had to. You ate standing up in the kitchen, and the house felt less empty than it had all day."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
