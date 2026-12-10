#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke about a robot vacuum quietly taking over
everyday life to entry.txt under $MAKEFUN_OUTPUT_DIR (default /output).
Stdlib only, deterministic: the same bytes on every run.
"""

import os

JOKE = (
    "My vacuum left a one-star review of my living room \u2014 "
    "'crumbs under the sofa, dust on the shelf, owner sheds everywhere' "
    "\u2014 and now the dust bunnies have unionised."
)


def main():
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-240
    # characters, not only whitespace, on a single line.
    if not 1 <= len(JOKE) <= 240:
        raise ValueError("joke must be 1-240 characters, got %d" % len(JOKE))
    if "\n" in JOKE or "\r" in JOKE:
        raise ValueError("joke must be a single line")
    if not JOKE.strip():
        raise ValueError("joke must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(JOKE.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
