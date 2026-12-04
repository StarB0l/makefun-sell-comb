"""Sell a comb to a bald man, in one line: shine as a runway."""

import os

LINE = "For only $2, this comb turns your shine into a runway — zero tangles, zero bad hair days, guaranteed."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
