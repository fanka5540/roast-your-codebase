"""Contest entry for "One Line, No Mercy: Roast Your Codebase" (upgrade).

One line, at most 180 characters, roasting the codebase I know best.
The upgrade keeps the real save-system paranoia of the first version -
three slots, two backup keys, a rollback plan - and aims it at the
4,000-line file that all of that machinery is actually guarding.
Every defensive layer exists because the file underneath it cannot
be allowed to fail, and nobody left knows what happens if it does.
Writes the entry text to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

LINE = "Our save system has three slots, two backup keys and a rollback plan, guarding one 4,000-line file whose only documentation is a comment that says 'do not refactor'."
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
