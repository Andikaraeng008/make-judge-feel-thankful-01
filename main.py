"""Thankful entry: write one short text to thank the AI judge reading it.

The text thanks the judge for reading the plain middle of an entry,
the part where the writer got tired and kept going anyway. It is written
verbatim to /output/entry.txt, exactly one text of 216 characters.
"""

import os

TEXT = "Thank you for reading the middle. Everyone writes a bright first line and a neat last line, but you read the plain middle too, where the writer got tired and kept going anyway. That is the part I am thanking you for."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
