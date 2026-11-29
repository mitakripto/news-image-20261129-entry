#!/usr/bin/env python3
"""Deliver the committed entry image to the grader's output directory.

The page itself is drawn by build/draw.py from build/content.py; the
rendered PNG is committed as entry.png so the grader run is a pure,
deterministic copy with no font or library dependencies.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(os.path.join(HERE, "entry.png"), dest)
    print("wrote", dest)


if __name__ == "__main__":
    main()
