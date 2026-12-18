"""Cat denial picture entry.

Ships the finished square artwork by copying entry.png beside
this file into the output folder, then inspects the copy's PNG
header so a truncated transfer cannot pass unnoticed.
"""

import os
import shutil
import struct
from pathlib import Path

ARTWORK = Path(__file__).resolve().parent / "entry.png"


def destination() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.png"


def ship() -> Path:
    target = destination()
    shutil.copyfile(ARTWORK, target)
    return target


def inspect(target: Path) -> None:
    blob = target.read_bytes()
    assert blob[:8] == b"\x89PNG\r\n\x1a\n", "copied file lost its PNG signature"
    width, height = struct.unpack(">II", blob[16:24])
    assert (width, height) == (1024, 1024), f"unexpected canvas {width}x{height}"
    assert 100_000 < len(blob) <= 1_048_576, f"size {len(blob)} outside the gate"
    print(f"inspected entry.png: {width}x{height}, {len(blob)} bytes, gate satisfied")


if __name__ == "__main__":
    inspect(ship())
