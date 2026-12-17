#!/usr/bin/env python3
"""Deliver the robot-bread picture for the make.fun image bounty.

The artwork lives beside this script as ``entry.png``: a small kitchen
robot, dusted head to toe in flour, standing on a stool and holding a
huge lopsided sourdough loaf over its head like a trophy. All this
program has to do is hand that file to the grader unchanged, so it
copies the PNG into the output folder and checks the copy still fits
the bounty's size cap before declaring success.
"""

import os
import shutil
import sys

# The bounty gate rejects anything larger than one mebibyte.
MAX_BYTES = 1_048_576
ARTWORK_NAME = "entry.png"


def bundled_artwork() -> str:
    """Return the path of the PNG shipped next to this script."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(script_dir, ARTWORK_NAME)


def output_folder() -> str:
    """Where the grader expects the entry; overridable for local runs."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def deliver() -> str:
    """Copy the artwork into the output folder and return its path."""
    source = bundled_artwork()
    if not os.path.isfile(source):
        raise SystemExit(f"missing bundled artwork: {source}")

    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, ARTWORK_NAME)
    shutil.copyfile(source, target)
    return target


def check_png(path: str) -> None:
    """Confirm the delivered file really is a 1024x1024 PNG.

    Reads just the signature and the IHDR chunk: eight magic bytes,
    then width and height as big-endian integers at offset 16.
    """
    with open(path, "rb") as handle:
        header = handle.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit(f"{path} does not start with a PNG signature")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if (width, height) != (1024, 1024):
        raise SystemExit(f"{path} is {width}x{height}, expected 1024x1024")


def main() -> int:
    target = deliver()
    size = os.path.getsize(target)
    if size > MAX_BYTES:
        raise SystemExit(
            f"{target} is {size} bytes, over the {MAX_BYTES}-byte limit"
        )
    check_png(target)
    print(f"entry ready: {target} ({size} bytes, 1024x1024 PNG)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
