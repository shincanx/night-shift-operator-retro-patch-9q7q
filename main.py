#!/usr/bin/env python3
"""Night Shift Operator retro-futuristic mission patch entry.

Copies the bundled patch artwork to $MAKEFUN_OUTPUT_DIR/entry.png
(falling back to /output), byte for byte.
"""
import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "patch.png"
    if not source.is_file():
        raise FileNotFoundError(f"bundled artwork missing: {source}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    if target.stat().st_size != source.stat().st_size:
        raise IOError("entry.png size does not match bundled patch.png")


if __name__ == "__main__":
    main()
