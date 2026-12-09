#!/usr/bin/env python3
"""Drop a single-sentence dog review of a vet visit into entry.txt.

The whole payload is one review sentence. It is checked for stray line
breaks, emptiness, and length, then written with exactly one trailing
newline into the folder named by MAKEFUN_OUTPUT_DIR (or /output).
"""

import os


REVIEW = (
    "The vet gave me a treat, then a needle, then called me 'a good boy' "
    "like that pays for betrayal — 2 stars, one for the treat, one for "
    "the lie."
)


def _check(text):
    faults = []
    if not text:
        faults.append("empty")
    if "\n" in text or "\r" in text:
        faults.append("embedded line break")
    if not 1 <= len(text) <= 200:
        faults.append("length out of range")
    if faults:
        raise SystemExit("review failed checks: " + ", ".join(faults))


def _write(text):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(target, 0o644)


def main():
    _check(REVIEW)
    _write(REVIEW)


if __name__ == "__main__":
    main()
