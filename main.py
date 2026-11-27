#!/usr/bin/env python3
"""THE WORLD — front page of Friday 27 November 2026.

This entry is a single static image: ``entry.png`` in the repository root.
Running this script copies that image, unchanged, into ``/output/entry.png``
so the grader can find it in the standard location.

What the script checks before writing anything:

* the source file exists next to this script;
* its first eight bytes are the PNG signature;
* its size is at most one mebibyte (1,048,576 bytes).

No network access, no third-party packages, no randomness: the same input
always produces the same output bytes, and the script prints the SHA-256 of
the bytes it wrote so two runs can be compared directly.
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

# The PNG file format starts with these eight bytes, always, in this order.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

# The competition caps the entry image at one mebibyte.
MAX_IMAGE_BYTES = 1_048_576

SOURCE_NAME = "entry.png"
DEST_DIR = Path("/output")
DEST_NAME = "entry.png"


def source_path() -> Path:
    """Return the entry image sitting next to this script."""
    return Path(__file__).resolve().parent / SOURCE_NAME


def read_source(path: Path) -> bytes:
    """Read the entry image, failing loudly if it is missing."""
    if not path.is_file():
        raise SystemExit(f"missing entry image: {path}")
    return path.read_bytes()


def check_png(data: bytes, path: Path) -> None:
    """Reject anything that is not really a PNG file."""
    if data[: len(PNG_MAGIC)] != PNG_MAGIC:
        raise SystemExit(f"not a PNG file (bad signature): {path}")


def check_size(data: bytes, path: Path) -> None:
    """Reject an entry image over the one-mebibyte limit."""
    if len(data) > MAX_IMAGE_BYTES:
        raise SystemExit(
            f"entry image too large: {len(data)} bytes "
            f"(limit {MAX_IMAGE_BYTES}): {path}"
        )


def write_output(data: bytes) -> Path:
    """Write the validated bytes to /output/entry.png, creating /output."""
    DEST_DIR.mkdir(parents=True, exist_ok=True)
    target = DEST_DIR / DEST_NAME
    target.write_bytes(data)
    return target


def report(target: Path, data: bytes) -> None:
    """Print a short, stable summary of what was written."""
    digest = hashlib.sha256(data).hexdigest()
    print(f"wrote {target} ({len(data)} bytes)")
    print(f"sha256 {digest}")


def main() -> int:
    src = source_path()
    data = read_source(src)
    check_png(data, src)
    check_size(data, src)
    target = write_output(data)
    report(target, data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
