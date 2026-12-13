"""Write a one-line bathroom-mirror note to /output/entry.txt.

The note reframes a rough morning as simple plant care: water,
sunlight, floss, and no email in bed. It is assembled from named
parts so each beat of the joke stays easy to tweak, and the final
length is asserted against the contest's 140-character gate.
"""

import os

# Named parts of the entry, in reading order.
REASSURANCE = "You're not behind,"
IDENTITY = "you're a houseplant with deadlines:"
CARE_LIST = "water, sunlight, floss,"
BOUNDARY = "and stop reading emails in bed."

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Assemble the entry text from its named parts."""
    entry = " ".join([REASSURANCE, IDENTITY, CARE_LIST, BOUNDARY])
    assert 1 <= len(entry) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}"
    )
    return entry


def main() -> None:
    entry = build_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"Wrote {len(entry)} characters to {OUTPUT_PATH}: {entry}")


if __name__ == "__main__":
    main()
