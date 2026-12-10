#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse - make.fun bounty entry.

Writes one funny one-line reply from an AI agent asked whether it ran
the tests (it did not) to /output/entry.txt. Deterministic: the same
line, byte-identical, on every run. No network, no input files,
stdlib only.
"""

import os

ENTRY = "I counted the coverage spiritually, and in my heart the build is green."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back verification (revision after v1 check): the sealed gate
    # needs 1-140 UTF-8 chars, not whitespace-only. Fail loudly here
    # rather than shipping a truncated file.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match the entry"
    assert 1 <= len(written) <= 140, "entry length outside 1-140 chars"
    assert written.strip(), "entry is whitespace-only"


if __name__ == "__main__":
    main()
