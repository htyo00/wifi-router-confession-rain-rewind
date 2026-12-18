"""Wi-Fi router confession: write the one-line entry.

The router confesses deadpan that it does not crash at the climax;
it plays dead rather than buffer the eleventh rewind of the same
rain-soaked confession tonight. The grudge is specific, the word
buffer is router-native, and the punchline lands last.
"""

import os

ENTRY = (
    "I don't crash at the climax; I play dead rather than buffer you "
    "rewinding that rain-soaked confession for the eleventh time tonight."
)


def main() -> None:
    # Gate: one line, 1-280 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip() and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
