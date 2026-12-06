#!/usr/bin/env python3
"""Deliver the 6 December 2026 front page to the grader's output folder.

The picture (entry.png, drawn from verified 6 December 2026 reporting
by draw_news.py in this same repository) is shipped beside this file.
This program copies those exact bytes to entry.png under the output
directory, so repeated runs are byte-identical. It needs no network
and no third-party package: only the standard library.

Run it locally with:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "entry.png"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def picture_size(blob):
    """Width and height from a PNG IHDR chunk, or None if not a PNG."""
    magic = bytes((0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A))
    if len(blob) < 24 or blob[:8] != magic or blob[12:16] != b"IHDR":
        return None
    wide = int.from_bytes(blob[16:20], "big")
    tall = int.from_bytes(blob[20:24], "big")
    return wide, tall


def problems(blob):
    """Gate limits this picture would break, as plain messages."""
    found = []
    if len(blob) > MAX_BYTES:
        found.append(f"entry.png is {len(blob)} bytes, over the {MAX_BYTES} cap")
    size = picture_size(blob)
    if size is None:
        found.append("entry.png is not a PNG image")
    elif size[0] > MAX_SIDE or size[1] > MAX_SIDE:
        found.append(f"entry.png is {size[0]}x{size[1]}, over {MAX_SIDE}x{MAX_SIDE}")
    return found


def deliver():
    blob = PICTURE.read_bytes()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(PICTURE, target)
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    print(f"entry.png: {len(blob)} bytes, sha256 {digest}")
    for item in problems(blob):
        print(f"main.py: warning: {item}", file=sys.stderr)


if __name__ == "__main__":
    deliver()
