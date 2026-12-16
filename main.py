"""One line from the cat, sent at 3 A.M.

Dry, specific, and proud of the night's work.
"""

import os

TEXT = (
    "i killed the spider and left it on your pillow. "
    "not a threat. a receipt. i provide for this family."
)


def main():
    assert 1 <= len(TEXT) <= 120
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
