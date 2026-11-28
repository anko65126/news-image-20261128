"""Copy the front page built by make_front_page.py to /output/entry.png.

The image is drawn once, stored next to this file, and copied byte
for byte on every run, so the entry is identical each time it runs.
Pass a path as the first argument to write somewhere else instead,
which is useful for a local dry run.
"""

import hashlib
import os
import shutil
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = "/output/entry.png"


def digest(path):
    with open(path, "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()


def run(argv):
    if not os.path.exists(SRC):
        sys.exit("entry.png is missing: run make_front_page.py first")
    target = argv[1] if len(argv) > 1 else DST
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(SRC, target)
    if digest(target) != digest(SRC):
        sys.exit("copy mismatch: %s differs from %s" % (target, SRC))
    print("wrote %s (%d bytes, md5 %s)"
          % (target, os.path.getsize(target), digest(target)[:8]))


if __name__ == "__main__":
    run(sys.argv)
