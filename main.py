"""The Houseplant's Long Memory — one line from a neglected houseplant.

Writes a single line to /output/entry.txt: the note the plant leaves
for the person who forgot to water it. Standard library only, no network.
"""

import os

LINE = (
    "No rush \u2014 I have learned to drink the dust off my own leaves, "
    "and the watering can beside the sink has quite forgotten the shape "
    "of your hand."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
