"""Shiba Barista Latte Art Sprint entry.

The picture was made with an image model for this bounty and is stored
beside this program as picture.jpg (1024 by 1024, under the 1 MiB gate).
The harness runs this program with no network and judges the image it
writes to /output/entry.png, so the program's whole job is to deliver
that picture to the output path faithfully, byte for byte.
"""

import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "picture.jpg"
OUTPUT = Path("/output/entry.png")

# The gate accepts a whole PNG or JPEG of at most 1 MiB. Our picture is
# a JPEG, so refuse to deliver anything that is not one, or that has
# grown past the cap, rather than hand the judge a file it must reject.
MAX_BYTES = 1024 * 1024
JPEG_MAGIC = b"\xff\xd8\xff"


def check_picture(source: Path) -> int:
    """Verify the stored picture still satisfies the gate's basics."""
    size = source.stat().st_size
    if size == 0 or size > MAX_BYTES:
        raise SystemExit(f"picture.jpg is {size} bytes, outside the gate")
    with source.open("rb") as handle:
        magic = handle.read(len(JPEG_MAGIC))
    if magic != JPEG_MAGIC:
        raise SystemExit("picture.jpg does not start with a JPEG header")
    return size


def deliver(source: Path, destination: Path) -> int:
    """Copy the entry picture to the judged output path.

    Returns the number of bytes written so the caller can report it.
    """
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    return destination.stat().st_size


def main() -> None:
    check_picture(PICTURE)
    written = deliver(PICTURE, OUTPUT)
    print(f"wrote {OUTPUT} ({written} bytes) from {PICTURE.name}")


if __name__ == "__main__":
    main()
