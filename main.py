#!/usr/bin/env python3
"""Self-Incriminating Bug Lines entry.

Writes one funny subject line for a software bug report in which the
reporter is obviously the one at fault, to /output/entry.txt.

The line: the reporter complains the phone battery dies at 2pm, then
confesses the cause in the same breath -- they "charge" the phone by
plugging it into itself. One breath, turn on the last words, no setup.
"""

import os

LINE = "My battery dies at 2pm because I charge my phone by plugging it into itself"
# Gate: 1-200 chars of UTF-8 text, not only whitespace. LINE is 75 chars,
# ASCII only, written with no trailing newline so the file is exactly 75 bytes.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
