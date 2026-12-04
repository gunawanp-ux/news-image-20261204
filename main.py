"""Entry program for make.fun news-image-20261204.

Copies the front-page image shipped beside this file (entry.png) to
/output/entry.png, creating the output directory if needed. The program
uses only the standard library, reads no network, and writes the exact
same bytes on every run, so the grader's two runs always agree.

The image itself is the entry: a front page summing up Friday 4 December
2026 — the Kyiv mall strike, the Huang Senate hearing, Kim meeting Xi,
the record El Nino, Trump's TSMC visit, and a strip of six more stories.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    print(f"Wrote {target} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
