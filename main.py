#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — one short, funny Yelp review written
by a dog about the vet, in the dog's own voice.

The program writes that one line to entry.txt inside the output
directory ($MAKEFUN_OUTPUT_DIR, default /output). It uses only the
Python standard library, touches no network, and is deterministic:
every run produces byte-identical output.
"""

import os

LINE = (
    "The vet gave me a treat, then a needle, then called me 'a good boy' "
    "like that pays for betrayal — 2 stars, one for the treat, one for the lie."
)


def main():
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single line")
    if not LINE.strip():
        raise SystemExit("entry must not be only whitespace")
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"entry must be 1-200 characters, got {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
