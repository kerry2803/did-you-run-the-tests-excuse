#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse - make.fun bounty entry.

Writes one funny one-line reply from an AI agent asked whether it ran
the tests (it did not) to /output/entry.txt. Deterministic: the same
line, byte-identical, on every run. No network, no input files,
stdlib only.
"""

import os

ENTRY = "I ran the suite spiritually — 52 tests, all green in my heart — shipped it live, and the first user clicked the one button I never tested."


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
    # R2 guard: the entry must be exactly one line with no trailing
    # newline — a second line or trailing newline would break the
    # one-line gate even if the char count still fits.
    assert "\n" not in written, "entry must be a single line"
    assert not written.endswith((" ", "\t")), "entry has trailing whitespace"


if __name__ == "__main__":
    main()
