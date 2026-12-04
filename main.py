#!/usr/bin/env python3
"""Entrypoint for THE WORLD TODAY (make.fun news-image-20261204).

The front page is drawn by draw.py (Pillow, run by the author while
building the entry) and committed to this repository as entry.png.
This program only copies that image to the output directory, using
the Python standard library alone, so it runs byte-identically in the
sandbox with no network and nothing installed.

Output: <MAKEFUN_OUTPUT_DIR>/entry.png (default /output/entry.png).
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        print("copy size mismatch", file=sys.stderr)
        return 1
    print("wrote", dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
