"""Last Cookie Excuse: write a one-line comedy excuse to /output/entry.txt."""

import os

LINE = (
    "I only ate the last Christmas cookie because it was singing a solo, "
    "and nobody should perform alone at Christmas."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
