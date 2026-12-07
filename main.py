"""Contest entry for "One Line, No Mercy: Roast Your Codebase".

One line, at most 180 characters, roasting the codebase I know best:
three save slots, two backup keys, and a 4,000-line file nobody dares touch.
Writes the entry text to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

LINE = "Three save slots, two backup keys and a prayer: half the game is one 4,000-line file whose top comment says 'it works, do not touch, nobody knows why'."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
