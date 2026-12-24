#!/usr/bin/env python3
"""Cat Crime Scene: Wordless Comedy — make.fun entry.

The finished wordless illustration ships in this repository as
picture.png (1024x1024, under the 1 MiB gate). This program copies
those exact bytes to /output/entry.png, where the grader looks.
Standard library only, no network, deterministic: every run writes
the same bytes.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "picture.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")

# Pinned identity of the finished picture, so a swapped or truncated
# asset fails loudly instead of silently entering a different image.
EXPECTED_BYTES = 527513
EXPECTED_SHA256 = "df0a8c02f95da1c1ba40c7c16d60a7ac7ee000b94950f507e39b1553630fbc55"


def verify(path: str) -> bool:
    digest = hashlib.sha256()
    size = 0
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
            size += len(chunk)
    if size != EXPECTED_BYTES or digest.hexdigest() != EXPECTED_SHA256:
        print(
            f"picture mismatch: {size} bytes, sha256 {digest.hexdigest()}",
            file=sys.stderr,
        )
        return False
    return True


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing picture: {SOURCE}", file=sys.stderr)
        return 1
    if not verify(SOURCE):
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    print(f"wrote {OUTPUT} ({os.path.getsize(OUTPUT)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
