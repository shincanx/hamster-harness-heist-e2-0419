"""Hamster harness heist, entry two, rebuilt fresh at dawn.

Six hand-sketched angles were weighed before this frame won:
a plain tug-of-war, a thread pulley over a spoon, a board cart
with bottle-cap wheels, a crumb-trail map across the counter,
a cliff-edge rescue at the counter lip, and finally the combined
rig -- red thread harness, wheeled board, teaspoon lever, and a
winding crumb trail telling the whole wordless rescue at a glance.
The picture itself lives beside this file as hamster.png; this
script only validates its PNG header and copies it, byte for
byte, to entry.png in the output directory the grader provides.
No text appears in the image, and none is needed: puffed cheeks,
leaning paws, and a croissant many times the hero's size say it.
"""

import os
import shutil
import struct
from pathlib import Path


def png_dimensions(path):
    """Read width and height from a PNG IHDR chunk, stdlib only."""
    with open(path, "rb") as handle:
        header = handle.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("hamster.png is not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = Path(__file__).resolve().parent
    source = here / "hamster.png"
    width, height = png_dimensions(source)
    if (width, height) != (1024, 1024):
        raise ValueError(f"expected 1024x1024, got {width}x{height}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    if source.stat().st_size > 1024 * 1024:
        raise ValueError("hamster.png exceeds the 1 MiB entry budget")
    shutil.copyfile(source, target)
    print(f"entry.png written: {width}x{height}, {target.stat().st_size} bytes")


if __name__ == "__main__":
    main()
