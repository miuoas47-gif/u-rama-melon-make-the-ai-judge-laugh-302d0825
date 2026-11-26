#!/usr/bin/env python3
"""Make the AI Judge Laugh — one-line office-life joke.

Prints exactly one line (under 200 characters) to stdout and, when
MAKEFUN_OUTPUT_DIR is set, writes the same bytes to entry.txt there.
Deterministic: no arguments, no network, no randomness, no timestamps.
"""

import os

LINE = "My calendar is so full of 'quick syncs' that I now block off time just to do actual work \u2014 and half the time, someone books over it anyway."


def main():
    # Entry gate: the joke must be exactly one line under 200 characters.
    if "\n" in LINE or len(LINE) >= 200:
        raise SystemExit("entry line must be a single line under 200 characters")
    data = (LINE + "\n").encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
            f.write(data)
    with open("/dev/stdout", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
