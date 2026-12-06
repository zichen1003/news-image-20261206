"""Entrypoint for the news-image-20261206 entry.

Renders the one-page newspaper image (see draw_news.py) and writes it
to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).

Deterministic: the same input always produces the same bytes, and the
program uses no network. Standard library only, plus Pillow via the
draw_news module it ships with.

Note on permissions: the output directory may belong to another user
in the grading sandbox, so this program never changes the directory
itself -- no chmod, no delete, no recreate. It only creates the
directory if missing (makedirs, exist_ok=True) and chmods the file it
just wrote, to 0644.
"""

import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

import draw_news


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    draw_news.save_image(path)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print("wrote %s (%d bytes)" % (path, os.path.getsize(path)))


if __name__ == "__main__":
    main()
