"""Last Cookie Excuse: A One-Line Comedy Bout entry.

Writes one fixed excuse line to entry.txt in the output directory:
the dog already gets the turkey skin, so the last Christmas cookie
was not going to be a second Christmas defeat.
Deterministic: no randomness, no network, no clock, no input files.
The line is 106 characters, inside the 1-120 character gate.
"""

import os

LINE = (
    "I ate the last cookie before the dog could; he gets the "
    "turkey skin, and I refuse to lose Christmas twice."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
