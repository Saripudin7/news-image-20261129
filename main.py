#!/usr/bin/env python3
"""news-image-20261129 entry point (stdlib only).

The graded program simply copies the pre-rendered infographic
(entry.png, built by render.py with Pillow at build time) to the
output directory. Copying fixed bytes is deterministic: both graded
runs write identical output.
"""

import os
import shutil
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    if not src.is_file():
        raise FileNotFoundError(f"missing pre-rendered image: {src}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()
