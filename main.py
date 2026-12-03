#!/usr/bin/env python3
"""Graded program for news-image-20261203.

Writes the finished front page to the output directory. The image is
drawn ahead of time by build_image.py (Pillow, flat vector panels,
DejaVu type) and held in this repository as entry.png; this program
only copies it byte for byte and checks the copy by SHA-256, so two
runs write identical bytes. No network, no randomness, standard
library only.

Usage:
    python3 main.py            # writes $MAKEFUN_OUTPUT_DIR/entry.png,
                               # or ./out/entry.png when unset
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
EXPECTED_SHA256 = "e30b7e36176d154198531720e71634741f9c54278fd0ac8b6d00d87ce8ab9e65"


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(HERE, "out")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    got = sha256_of(dest)
    if got != EXPECTED_SHA256:
        print("entry.png copy failed its SHA-256 check", file=sys.stderr)
        print("expected %s" % EXPECTED_SHA256, file=sys.stderr)
        print("got      %s" % got, file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 %s)" % (dest, os.path.getsize(dest), got))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
