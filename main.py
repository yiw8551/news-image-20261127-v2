#!/usr/bin/env python3
"""news-image-20261127 v2 entrypoint: copy the pre-rendered entry.png
to the output directory as entry.png. Standard library only."""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def output_dir():
    if len(sys.argv) > 1:
        return sys.argv[1]
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    return "/output"


def main():
    with open(SRC, "rb") as f:
        head = f.read(len(PNG_SIGNATURE))
    if head != PNG_SIGNATURE:
        raise SystemExit("entry.png is not a PNG file")
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out, "entry.png"))


if __name__ == "__main__":
    main()
