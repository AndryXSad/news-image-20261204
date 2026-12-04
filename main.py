"""news-image-20261204 entry: copy the built front page to the output dir.

The image (entry.png, in this repository) is a one-page newspaper front
page summing up Friday 4 December 2026: Kim Jong Un's return home from
his first state visit to China, the record El Nino, Sudan's welcome of
the UAE's Quad exit, India's women's-quota bills, Nepal's flood toll,
the World Chess Championship, and the day in brief. This program only
copies that image to MAKEFUN_OUTPUT_DIR/entry.png (or /output/entry.png)
so the two graded runs produce byte-identical output. Standard library
only, no network.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
TARGET = OUT_DIR / "entry.png"


def main() -> int:
    if not SOURCE.is_file():
        print(f"entry.png not found beside {__file__}", file=sys.stderr)
        return 1
    header = SOURCE.read_bytes()[:8]
    if header != b"\x89PNG\r\n\x1a\n":
        print("entry.png is not a PNG file", file=sys.stderr)
        return 1
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print(f"wrote {TARGET} ({TARGET.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
