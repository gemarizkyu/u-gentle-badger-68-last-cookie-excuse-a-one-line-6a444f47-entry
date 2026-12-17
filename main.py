"""Last Cookie Excuse: adopt the final cookie, then write the excuse out.

The entry is one deterministic, family-friendly line of at most
120 characters, written as UTF-8 to /output/entry.txt.
"""

import os

LINE = (
    "I ate the last cookie because it begged not to spend Christmas night alone, "
    "so I adopted it — permanently, with milk."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
