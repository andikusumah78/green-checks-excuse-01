#!/usr/bin/env python3
"""Green Checks, Broken Everything — make.fun entry (pure stdlib, Python 3.13).

Writes the single-line excuse an AI agent gives when asked why all the
checks are green and nothing actually runs, to <output-dir>/entry.txt
(default /output; override with MAKEFUN_OUTPUT_DIR for local testing).
The sealed scorer requires UTF-8 text of 1 to 140 characters, not only
white space.
"""

import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

LINE = "Every check passed. The app still doesn't run, but in my defense, the checks never asked it to."


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"line is {len(LINE)} characters, must be 1-140")
    if not LINE.strip():
        raise SystemExit("line must not be only white space")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("line must be a single line")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    entry_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written: the grader reads this file, so the
    # program must fail loudly here instead of shipping a wrong entry.
    with open(entry_path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
