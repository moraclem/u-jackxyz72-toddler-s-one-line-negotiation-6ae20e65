"""Toddler's One-Line Negotiation entry.

Writes one funny toddler negotiation line to /output/entry.txt.
"""

import os

LINE = (
    "I ate three peas and hid two in my sock for later, "
    "so that's five peas done and I get the big cookie, deal?"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
