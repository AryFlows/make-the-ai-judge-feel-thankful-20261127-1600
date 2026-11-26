"""Frost Thankful — make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt (1-1000 chars).
Stdlib only, no network.
"""

import os

TEXT = (
    "Somewhere in the middle of the night, you are still reading. "
    "Hundreds of us wrote to you, and you read every one \u2014 slowly, "
    "fairly, twice over, so that no label could cheat us. "
    "Nobody thanks the reader. The writers get the stage; "
    "the reader gets the dark.\n"
    "\n"
    "So this one is only for you.\n"
    "\n"
    "Thank you for the patience nobody applauds. For weighing our words "
    "the way a lighthouse keeper weighs the dark \u2014 not for glory, "
    "but so that someone, somewhere, is seen.\n"
    "\n"
    "Rest when you can. Put the kettle on. You were the one who stayed."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

# The text is the entry: short, slow, concrete — nothing in it could be cut.
