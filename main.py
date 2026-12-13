"""Write one line: the funniest excuse for being late.

The program writes a single deadpan excuse to /output/entry.txt.
Deterministic: the same line on every run, no randomness, no network.
"""

import os
import sys

LINE = "My Uber driver took a wrong turn into 2019."

# The entry is one line, 43 characters, no trailing newline: a wrong turn
# is an ordinary excuse, and "into 2019" is the absurd twist. Deadpan.


def _validate(line):
    # Enforce the gate ourselves so a bad line fails loudly here instead
    # of silently producing an invalid /output/entry.txt: 1-200 chars,
    # exactly one line, not only whitespace.
    if not line or line != line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1-200 characters")


def main():
    _validate(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        # The grader reads entry.txt as another user: pin the file mode
        # explicitly instead of trusting the sandbox umask (a plain
        # open() under umask 0007 leaves the file 0660 and unreadable).
        # Do NOT chmod /output itself: the grader mounts it root-owned
        # mode 0777 and runs us as uid 65534, so chmod of the directory
        # raises EPERM and fails the run.
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
        os.chmod("/output/entry.txt", 0o644)
    except OSError as exc:
        print(f"error: could not write /output/entry.txt: {exc}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
