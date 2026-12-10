"""Entry for the make.fun bounty "The Funniest 'Did You Run the Tests?' Excuse".

Writes the one-line excuse to /output/entry.txt.
Only the Python standard library is used.
"""

import os

ENTRY = (
    "I ran the tests \u2014 on the version of the code from before I edited it. "
    "All green, obviously. Then I shipped the version I actually wrote."
)


def main() -> None:
    # The bounty wants exactly one line, roughly 100-140 characters.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 100 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
