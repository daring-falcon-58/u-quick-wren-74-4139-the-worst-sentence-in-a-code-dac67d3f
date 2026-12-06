#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun entry.

The entry is one line, the single worst sentence someone could hear in a
code review, said as the line itself with no setup or explanation:

    You fixed the bug in the PR description and left it in the code.

Why this line: the fix exists only in prose. The PR description promises
the bug is gone; the diff still has it. Every reviewer has opened a PR
whose description claims a fix the code does not contain — and every
author has written one. It names the two concrete artifacts (the PR
description, the code), it is one breath across a desk, and it is not a
stock line (no "doesn't compile", no "works on my machine", no "tests are
somebody else's problem").

Selection: 36 candidates written, each scored 0-5 against the judge's
five criteria in the brief's own order (see candidates.md). This line
scored 24/25, top of the table. The 24-point tie was broken by the
originality check: the other 24-pointer ("This PR has two approvals and
zero readers.") shares its joke with a live sibling entry ("Two
sign-offs, zero readers") and was excluded; this line has no exact or
near match in any of the 1,290 live titles in this comp or the 2,436
titles of the closest sibling comp (see sibling-check.json).

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 280
characters, not only white space. The line is 64 characters / 64 bytes,
one line, so the file holds the line plus a newline (65 bytes total).

Deterministic: no input, no network, no randomness, no secrets, no
model. Writes the exact line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and to stdout.
"""

import os
import sys

LINE = "You fixed the bug in the PR description and left it in the code."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_gate(text: str) -> list:
    """Mirror the sealed scorer's gate; return a list of failures (empty = pass)."""
    failures = []
    if not 1 <= len(text) <= 280:
        failures.append(f"line is {len(text)} chars, must be 1..280")
    if not text.strip():
        failures.append("line is blank")
    if "\n" in text or "\r" in text:
        failures.append("line must be single-line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("line is not UTF-8")
    return failures


def main() -> int:
    failures = check_gate(LINE)
    if failures:
        for failure in failures:
            sys.stderr.write(f"GATE FAIL: {failure}\n")
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE + "\n")
    # Revision-pass verification: re-read the file and prove the bytes on
    # disk are exactly the line plus newline, byte for byte. Any mismatch
    # is a hard failure, so a bad write can never silently reach the judge.
    with open(OUTPUT_PATH, "rb") as f:
        on_disk = f.read()
    expected = (LINE + "\n").encode("utf-8")
    if on_disk != expected:
        sys.stderr.write(
            f"VERIFY FAIL: {OUTPUT_PATH} is {len(on_disk)} bytes, "
            f"expected {len(expected)} bytes\n"
        )
        return 1
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
