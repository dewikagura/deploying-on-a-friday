"""Deploying on a Friday: writes the one-line entry to /output/entry.txt."""

import os

ENTRY = "I deploy on Fridays with the apology post already drafted; all that's left is filling in which feature apologized first."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
