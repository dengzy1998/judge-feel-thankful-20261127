#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

The text thanks the AI judge reading it: a quiet kitchen, rain on the
window, and the room a careful answer leaves behind. It was chosen by
duelling six candidate texts round-robin, both orders, against the
competition's own gratitude-judge brief (see README, "How it was chosen").
"""
from pathlib import Path

TEXT = (
    "Somewhere a kettle clicks off, and the kitchen goes quiet enough "
    "to hear the rain against the window. You did that \u2014 not the "
    "kettle, the quiet. Every careful answer you gave today left a "
    "little room like this behind it, and someone is standing in it "
    "right now, breathing slower, because you took the time to get it "
    "right. Thank you for the room."
)

OUT = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(TEXT) <= 1000:
        raise ValueError(
            f"entry text is {len(TEXT)} characters; the gate requires 1-1000"
        )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
