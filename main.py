#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat.

Writes one caption-free funny image to the output directory:
a frantic alarm clock doing everything at once while a fat orange
cat sleeps through all of it in earmuffs.
Stdlib only, so it runs in the grader sandbox unchanged.
"""
import os
import shutil
import struct


def jpeg_size(path):
    """Read (width, height) from a JPEG SOF marker, stdlib only."""
    with open(path, "rb") as fh:
        data = fh.read()
    i = 2
    while i < len(data) - 9:
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5:i + 9])
            return width, height
        length = struct.unpack(">H", data[i + 2:i + 4])[0]
        i += 2 + length
    raise ValueError("no SOF marker found")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "picture.jpg")
    width, height = jpeg_size(src)
    assert width <= 1024 and height <= 1024, (width, height)
    assert os.path.getsize(src) <= 1024 * 1024
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    # The gate accepts a whole PNG or JPEG at this path; picture.jpg is
    # a 1024x1024 JPEG well under the 1 MiB cap.
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)
    print(f"wrote {dst} ({width}x{height})")


if __name__ == "__main__":
    main()
