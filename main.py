#!/usr/bin/env python3
"""Validate art.png and copy it unchanged to the Make Fun output dir.

Every check runs before anything is written: the PNG signature, the
CRC of each chunk, a closing IEND chunk, the IHDR geometry (1024x1024,
8-bit, colour type 2), the exact byte size and the SHA-256 digest.
A failed check prints ERROR to stderr and exits 1 without writing
a file. On success the copy is read back, its SHA-256 confirmed,
and OK is printed.
"""

import hashlib
import os
import struct
import sys
import zlib
from pathlib import Path

EXPECTED_SHA256 = (
    "c573cd0363447ddbc86c9b69c70529d03234e5fad9d91e910817821a8df8ba8f"
)
EXPECTED_SIZE = 137229
MAX_SIZE = 1048576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
EXPECTED_BIT_DEPTH = 8
EXPECTED_COLOUR_TYPE = 2
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def abort(message):
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(1)


def check_png(data):
    if len(data) > MAX_SIZE:
        abort(f"file too large: {len(data)} bytes (max {MAX_SIZE})")
    if len(data) != EXPECTED_SIZE:
        abort(f"unexpected size: {len(data)} bytes (expected {EXPECTED_SIZE})")
    if data[:8] != PNG_SIGNATURE:
        abort("bad PNG signature")

    pos = 8
    first_chunk = True
    closed = False
    while pos < len(data):
        if pos + 8 > len(data):
            abort("truncated chunk header")
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        chunk_type = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            abort(f"truncated chunk {chunk_type!r}")
        body = data[pos + 8:pos + 8 + length]
        stored_crc = struct.unpack(">I", data[pos + 8 + length:end])[0]
        actual_crc = zlib.crc32(chunk_type + body) & 0xFFFFFFFF
        if actual_crc != stored_crc:
            abort(f"CRC mismatch in chunk {chunk_type.decode('latin-1')}")

        if first_chunk:
            if chunk_type != b"IHDR":
                abort("first chunk is not IHDR")
            if length != 13:
                abort("IHDR has wrong length")
            width, height, depth, colour = struct.unpack(">IIBB", body[:10])
            if (width, height, depth, colour) != (
                EXPECTED_WIDTH,
                EXPECTED_HEIGHT,
                EXPECTED_BIT_DEPTH,
                EXPECTED_COLOUR_TYPE,
            ):
                abort(
                    f"bad IHDR: {width}x{height} depth {depth} "
                    f"colour type {colour}"
                )
            first_chunk = False

        if chunk_type == b"IEND":
            if length != 0:
                abort("IEND chunk is not empty")
            if end != len(data):
                abort("trailing bytes after IEND")
            closed = True
            break
        pos = end

    if not closed:
        abort("missing closing IEND chunk")

    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        abort(f"SHA-256 mismatch: {digest}")


def main():
    here = Path(__file__).resolve().parent
    source = here / "art.png"
    if not source.is_file():
        abort("art.png not found next to main.py")

    data = source.read_bytes()
    check_png(data)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(data)

    again = hashlib.sha256(target.read_bytes()).hexdigest()
    if again != EXPECTED_SHA256:
        abort("re-read of entry.png does not match expected SHA-256")

    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
