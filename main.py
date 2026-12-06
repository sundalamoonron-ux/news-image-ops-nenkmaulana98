#!/usr/bin/env python3
"""news-image-ops v2 -- one-page newspaper of Sunday 6 December 2026.

The graded program: copy the shipped entry.png to the output directory.
The image itself is rendered at build time by render.py (Pillow + numpy +
DejaVu fonts, run on the builder's machine) and committed to this
repository -- the "simplest entry" pattern the kit's RULES.txt documents
("a repository holding the image and a one-line program that copies it
there"). Copying makes both grading runs byte-identical by construction.

Standard library only; no network, no randomness, no clock.

Run:  MAKEFUN_OUTPUT_DIR=out python3 main.py   (writes out/entry.png)
"""
import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))


def _check_png(path):
    """Fail loudly if the shipped image is missing, truncated or not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a valid PNG")
    width, height = struct.unpack(">II", head[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit("entry.png must be 1024x1024, got %dx%d" % (width, height))
    if os.path.getsize(path) > 1048576:
        raise SystemExit("entry.png exceeds the 1 MiB gate")


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not outdir:
        outdir = "/output" if os.path.isdir("/output") else "out"
    os.makedirs(outdir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    _check_png(src)
    shutil.copyfile(src, os.path.join(outdir, "entry.png"))


if __name__ == "__main__":
    main()
