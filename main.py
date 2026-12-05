"""Funniest Screenshot On Your Phone.

The entry is one real screenshot already on the user's phone: a swap
receipt showing an absurdly large token amount sold for a tiny amount of
BNB (and a network fee larger than what was received). The screenshot is
shipped in this repository as screenshot.png, already scaled to the gate
limits (460x1024, whole image, nothing cropped or retouched). This
program copies it to /output/entry.png and verifies the gate limits
(whole PNG, at most 1 MiB, at most 1024x1024) using only the standard
library, so it runs in the grading sandbox with no extra packages.
"""

import os
import shutil
import struct
import sys

ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshot.png")
OUTPUT = "/output/entry.png"
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def png_dimensions(path):
    """Return (width, height) of a PNG file by reading its IHDR chunk."""
    with open(path, "rb") as fh:
        header = fh.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file: %s" % path)
    if header[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR chunk first: %s" % path)
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    if not os.path.isfile(ASSET):
        print("missing bundled screenshot: %s" % ASSET, file=sys.stderr)
        return 1
    width, height = png_dimensions(ASSET)
    if width > MAX_DIM or height > MAX_DIM:
        print("asset too large: %dx%d" % (width, height), file=sys.stderr)
        return 1
    if os.path.getsize(ASSET) > MAX_BYTES:
        print("asset over 1 MiB", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(ASSET, OUTPUT)
    out_w, out_h = png_dimensions(OUTPUT)
    out_size = os.path.getsize(OUTPUT)
    assert (out_w, out_h) == (width, height), "output dimensions changed"
    assert out_size <= MAX_BYTES, "output over 1 MiB"
    print("wrote %s (%dx%d, %d bytes)" % (OUTPUT, out_w, out_h, out_size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
