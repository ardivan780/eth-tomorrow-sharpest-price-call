#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call - entrypoint.

Copies the pre-written forecast (entry.txt, next to this file) to the
grader's output directory as entry.txt. Nothing else runs; nothing is
written into the repository. The forecast text is fixed at build time
so the output is byte-identical on every run.
"""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "r", encoding="utf-8") as f:
        text = f.read()
    stripped = text.strip()
    if not stripped or len(stripped) > 600:
        raise SystemExit("entry.txt must be 1-600 non-blank characters")
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
