"""Entrypoint for the news-image-20261206 entry.

Writes the one-page newspaper image for Sunday 6 December 2026 to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).

The image is entry.png, which this repository ships: it was drawn
offline (see draw_news.py, the generator) and is copied here verbatim.
The grader's image is plain Python 3.13 with no third-party packages,
so this entrypoint uses only the standard library -- no Pillow, no
network -- and always writes the same bytes.

Note on permissions: the output directory may belong to another user
in the grading sandbox, so this program never changes the directory
itself -- no chmod, no delete, no recreate. It only creates the
directory if missing (makedirs, exist_ok=True) and chmods the file it
just wrote, to 0644.
"""

import os
import shutil

_HERE = os.path.dirname(os.path.abspath(__file__))
_SOURCE = os.path.join(_HERE, "entry.png")

_PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
_MAX_BYTES = 1048576


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(_SOURCE, "rb") as src:
        magic = src.read(len(_PNG_MAGIC))
    if magic != _PNG_MAGIC:
        raise SystemExit("entry.png is not a PNG file")
    path = os.path.join(out_dir, "entry.png")
    # copyfile writes a fresh file (never a 0600 temp renamed into place),
    # so the grader's other-reader rule holds; chmod pins it to 0644.
    shutil.copyfile(_SOURCE, path)
    size = os.path.getsize(path)
    if size > _MAX_BYTES:
        raise SystemExit("entry.png is over the 1 MiB limit")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print("wrote %s (%d bytes)" % (path, size))


if __name__ == "__main__":
    main()
