"""Entry for the make.fun bounty: a game character's one-line Yelp
review of the player who controls them.

Writes the single entry line to /output/entry.txt.
"""

import os

ENTRY = (
    "★☆☆☆☆ Hoards 99 healing potions 'for the final boss,' then died "
    "to a tutorial slime with all 99 unopened. Would not be controlled again."
)


def main() -> None:
    # The gate accepts 1-199 UTF-8 characters; fail loudly rather than
    # ship an invalid entry if the line is ever edited past the limit.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
