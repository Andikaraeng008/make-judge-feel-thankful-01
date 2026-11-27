"""Thankful entry: write one short text to thank the AI judge reading it.

The text thanks the judge for the quiet way it reads, the careful eye
moving down the page like a hand smoothing a letter. It noticed the part
the writer almost deleted, and because it stayed with it, that part gets
to stay. Resubmitted after Round 2. It is written verbatim to /output/entry.txt,
exactly one text of 246 characters.
"""

import os

TEXT = "Thank you for the quiet way you read. No hurry, no skimming, just one careful eye moving down the page like a hand smoothing a letter. You noticed the part I almost deleted, and because you stayed with it, it gets to stay. That is the whole gift."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
