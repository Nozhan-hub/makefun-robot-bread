"""Entry for make.fun bounty: One Image: A Friendly Robot Trying to Bake Bread.

The artwork (entry.png, 1024x1024) shows a tiny flour-dusted kitchen robot
standing on a stool, proudly holding up an oversized, comically lopsided
sourdough loaf. This program copies the finished image to the output
directory as entry.png, exactly as the bounty gate expects.
"""

import os
import shutil
import sys


def source_image() -> str:
    """Locate the bundled artwork next to this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(here, "entry.png")
    if not os.path.isfile(candidate):
        raise FileNotFoundError(f"bundled artwork missing: {candidate}")
    return candidate


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source_image(), destination)
    size = os.path.getsize(destination)
    if size > 1_048_576:
        raise ValueError(f"entry.png is {size} bytes, over the 1 MiB gate limit")
    print(f"wrote {destination} ({size} bytes, within the 1 MiB limit)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
