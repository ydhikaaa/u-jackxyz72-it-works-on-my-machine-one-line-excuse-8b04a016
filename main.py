"""Write the one-line excuse for the make.fun bounty.

The program emits exactly one line (well under the 200-character gate)
to /output/entry.txt, creating the directory when it is missing.
"""

import os

LINE = (
    "— because my laptop has the table I forgot to migrate, "
    "a cache older than our intern, and no CEO watching at 9:01 a.m. "
    "when you double-clicked Pay."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
