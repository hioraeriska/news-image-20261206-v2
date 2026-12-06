#!/usr/bin/env python3
"""news-image-20261206 v2 entrypoint (stdlib only).

Copies the pre-rendered front page (assets/entry.png) to the output
directory as entry.png. Deterministic: the same bytes every run.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "assets", "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # validate the output: non-empty and a real PNG (magic bytes)
    with open(dst, "rb") as f:
        head = f.read(8)
    if len(head) != 8 or head != b"\x89PNG\r\n\x1a\n":
        sys.stderr.write("entry.png is not a valid PNG\n")
        return 1
    if os.path.getsize(dst) > 1048576:
        sys.stderr.write("entry.png exceeds 1 MiB\n")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
