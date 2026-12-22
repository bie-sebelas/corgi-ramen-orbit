"""Corgi Planet, Ramen Ring.

One square picture: a cheerful corgi in a tiny white spacesuit floats
before a round window over blue Earth, slurping a single unbroken
golden noodle that loops around its head like Saturn's rings, while
broth droplets and green-onion rings drift past like tiny moons and
the tilted ramen cup escapes below.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "entry.jpg"
    # The grader mounts /output; MAKEFUN_OUTPUT_DIR redirects the same
    # copy for a local smoke test without touching the gate path.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output = output_dir / "entry.png"

    assert source.is_file(), "entry.jpg must sit beside main.py"
    size = source.stat().st_size
    # 300-600 KB band: detailed enough to read at thumbnail size,
    # safely under the gate's 1 MiB cap.
    assert 300_000 <= size <= 600_000, f"entry.jpg is {size} bytes"
    with source.open("rb") as handle:
        head = handle.read(2)
    assert head == b"\xff\xd8", "entry.jpg is not really a JPEG"

    output_dir.mkdir(parents=True, exist_ok=True)
    # The gate accepts a whole PNG or JPEG at /output/entry.png, so
    # ship the 1024x1024 JPEG byte for byte instead of re-encoding.
    shutil.copyfile(source, output)
    assert output.stat().st_size == size


if __name__ == "__main__":
    main()
