"""One Line, Real Pain: Deploying on a Friday.

Writes a single original one-liner (1-140 characters) to
/output/entry.txt when that directory exists, and prints it.
"""

import os

LINE = (
    "Merged at 4:59 on Friday; by 5:01 my manager was offline with "
    "perfect work-life balance, and I owned the incident channel."
)

assert 1 <= len(LINE) <= 140, f"line must be 1-140 characters, got {len(LINE)}"


def main() -> None:
    print(LINE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
