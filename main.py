#!/usr/bin/env python3
"""The Midnight Meow Bakery.

Copies the committed 1024x1024 entry.png (rendered locally with PIL)
to /output/entry.png. Runtime is standard library only, because the
grader sandbox (python3 -P -s) has no Pillow.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = "/output"
    out_file = os.path.join(out_dir, "entry.png")

    # The output directory must be world-readable/executable (0755)
    # from the moment it is created; never chmod the directory itself,
    # because the grader's /output may be root-owned.
    os.umask(0o022)
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    shutil.copyfile(source, out_file)
    os.chmod(out_file, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
