"""One Line, Real Pain: Deploying on a Friday.

Writes a single original one-liner (1-140 characters) to
/output/entry.txt when that directory exists, and prints it.

Angle: the deploy meant to *save* the weekend converts it into a
spectator sport — a screenshare, fourteen onlookers, grep, pajamas.
Specific time, specific headcount, anticlimax ending.
"""

import os

LINE = (
    "Deployed at 4:59 Friday to save the weekend; now it's a screenshare "
    "with 14 people watching me grep logs in my pajamas."
)

assert 1 <= len(LINE) <= 140, f"line must be 1-140 characters, got {len(LINE)}"


def main() -> None:
    print(LINE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
