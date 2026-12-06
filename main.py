#!/usr/bin/env python3
"""Ship the v2 front page for make.fun bounty news-image-20261205.

The poster (art.png, drawn at build time by poster-v2.py with Pillow)
is the entry. This script is the only thing that runs in the grading
sandbox: it checks the PNG byte for byte against the pinned digest,
then copies it to $MAKEFUN_OUTPUT_DIR/entry.png (or /output).

Standard library only. No network, no clock, no randomness, no
environment reads besides the output directory: two runs always write
the same bytes. Anything unexpected aborts with a message on stderr
and exit code 1, before anything is written to the output directory.
"""

import hashlib
import os
import struct
import sys
import zlib

# Identity of the v2 poster, fixed at build time (6 Dec 2026, 1024x1024,
# drawn by poster-v2.py: 12 illustrated stories + 6 in the ALSO TODAY
# strip, led by Bitcoin below $42,000 and the Fort Hood firing squad).
# Recompute with sha256sum art.png after any redraw, and update both
# values together.
EXPECTED_DIGEST = "5acdeb6dca277198de642b1223af45d28745e7f40724e5aa03767feee0d03c01"
EXPECTED_SIZE = 136377

LIMIT_BYTES = 1048576
WANT_W, WANT_H = 1024, 1024
WANT_DEPTH, WANT_TYPE = 8, 2  # 8-bit truecolour RGB
MAGIC = b"\x89PNG\r\n\x1a\n"


def die(msg):
    print("FAIL: " + msg, file=sys.stderr)
    sys.exit(1)


def inspect_png(blob):
    """Check signature, chunk CRCs, IEND, and IHDR; return the header."""
    if blob[:8] != MAGIC:
        die("art.png is not a PNG file")
    pos, closed, header = 8, False, None
    while pos + 8 <= len(blob):
        size, kind = struct.unpack(">I4s", blob[pos:pos + 8])
        end = pos + 8 + size
        if end + 4 > len(blob):
            die("chunk %r is cut off at offset %d" % (kind, pos))
        body = blob[pos + 8:end]
        want_crc, = struct.unpack(">I", blob[end:end + 4])
        if zlib.crc32(kind + body) & 0xFFFFFFFF != want_crc:
            die("chunk %r has a bad CRC at offset %d" % (kind, pos))
        if kind == b"IHDR":
            header = struct.unpack(">IIBBBBB", body[:13])
        pos = end + 4
        if kind == b"IEND":
            closed = True
            break
    if not closed:
        die("PNG has no closing IEND chunk")
    if header is None:
        die("PNG has no IHDR chunk")
    return header


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "art.png")
    try:
        with open(src, "rb") as fh:
            blob = fh.read()
    except OSError as exc:
        die("cannot read art.png: %s" % exc)
    if len(blob) > LIMIT_BYTES:
        die("art.png is %d bytes, over the 1 MiB limit" % len(blob))
    if len(blob) != EXPECTED_SIZE:
        die("art.png is %d bytes, expected %d" % (len(blob), EXPECTED_SIZE))
    if hashlib.sha256(blob).hexdigest() != EXPECTED_DIGEST:
        die("art.png digest does not match the pinned digest")
    width, height, depth, ctype, _, _, _ = inspect_png(blob)
    if (width, height, depth, ctype) != (WANT_W, WANT_H, WANT_DEPTH, WANT_TYPE):
        die("IHDR is %dx%d depth %d type %d, expected %dx%d depth %d "
            "type %d" % (width, height, depth, ctype,
                         WANT_W, WANT_H, WANT_DEPTH, WANT_TYPE))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.png")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "wb") as fh:
            fh.write(blob)
        with open(out_path, "rb") as fh:
            written = fh.read()
    except OSError as exc:
        die("cannot write %s: %s" % (out_path, exc))
    if hashlib.sha256(written).hexdigest() != EXPECTED_DIGEST:
        die("written copy does not match the pinned digest")
    print("OK: entry.png written (%d bytes, sha256 %s)"
          % (len(written), EXPECTED_DIGEST[:12]))


if __name__ == "__main__":
    main()
