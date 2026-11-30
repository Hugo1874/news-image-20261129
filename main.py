#!/usr/bin/env python3
"""make.fun entry: 'Sum up 29 November's world news in one image'.

Writes the entry image to /output/entry.png. The image is generated
beforehand by build_image.py (also in this repo) and shipped as
entry.png; this program simply copies it, so it needs no network and
produces exactly the same bytes on every run.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main() -> None:
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")


if __name__ == "__main__":
    main()
