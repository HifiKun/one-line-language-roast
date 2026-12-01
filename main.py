"""One-Line Language Roast: write a single roast of JavaScript to /output/entry.txt.

The program writes one line, up to 160 characters, roasting one programming
language. The line roasts JavaScript for its oldest surviving bug:
``typeof null`` has answered "object" since 1995, and the language keeps it
because fixing it would break the web. The language is named up front, the
jab is a specific quirk every JavaScript writer recognises, and the punch
("a load-bearing feature") lands in the last few words.
"""

import os

LINE = (
    "JavaScript's `typeof null` has said 'object' since 1995, and fixing it "
    "would break the internet \u2014 so the bug is now a load-bearing feature."
)


def main() -> None:
    # The gate only accepts 1-160 characters of non-blank text on one line,
    # so refuse to write anything that would fail it instead of guessing.
    if not LINE.strip() or "\n" in LINE or not 1 <= len(LINE) <= 160:
        raise ValueError(
            f"entry line must be one line of 1-160 characters, got {len(LINE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
