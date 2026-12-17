"""Last Cookie Excuse: A One-Line Comedy Bout entry.

Writes one funny excuse line (at most 120 characters) to /output/entry.txt.
The joke frames eating the last Christmas cookie as a heroic act of
protecting Santa's health, with the punchline landing at the end.
"""

import os

ENTRY = "I ate the last cookie to protect Santa's cholesterol. You're welcome, Christmas."


def main() -> None:
    # Gate: 1-120 UTF-8 characters, not only white space. Fail loudly
    # locally rather than ever writing an invalid entry.
    assert 1 <= len(ENTRY) <= 120 and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
