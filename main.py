"""Write one line: the funniest excuse for being late.

The program writes a single deadpan excuse to /output/entry.txt.
Deterministic: the same line on every run, no randomness, no network.
"""

import os

LINE = "My Uber driver took a wrong turn into 2019."

# The entry is one line, 43 characters, no trailing newline: a wrong turn
# is an ordinary excuse, and "into 2019" is the absurd twist. Deadpan.


def main():
    os.makedirs("/output", exist_ok=True)
    # The grader reads entry.txt as another user: pin directory and file
    # modes explicitly instead of trusting the sandbox umask (a plain
    # open() under umask 0007 leaves the file 0660 and unreadable).
    os.chmod("/output", 0o755)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
