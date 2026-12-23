"""Send the verified masters to their own Unity folders, without touching importer metadata."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import wave
from pathlib import Path

HOME = Path(__file__).resolve().parent
GAME = HOME.parents[1] / "Assets/Studio/Resources/Sound"


def verify(master: Path, clip: dict, channels: int) -> None:
    with wave.open(str(master), "rb") as stream:
        fmt = stream.getnchannels(), stream.getframerate(), stream.getsampwidth(), stream.getnframes()
    if fmt != (channels, 44100, 2, clip["frames"]):
        raise ValueError(f"{master.name} has unexpected format {fmt}")
    if hashlib.sha256(master.read_bytes()).hexdigest() != clip["sha256"]:
        raise ValueError(f"{master.name} differs from the score")


def collect(shelf: Path) -> list[tuple[Path, Path]]:
    pack = json.loads((shelf / "pack.json").read_text(encoding="utf8"))
    output = GAME / shelf.name
    pairs: list[tuple[Path, Path]] = []
    for cue in pack["clips"]:
        master = shelf / cue["file"]
        verify(master, cue, pack["channels"])
        pairs.append((master, output / master.name))
    return pairs


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("names", nargs="*")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    keys = args.names or sorted(path.parent.name for path in HOME.glob("*/pack.json"))
    pairs = [pair for key in keys for pair in collect(HOME / key)]
    for master, shipped in pairs:
        if shipped.exists() and master.read_bytes() == shipped.read_bytes():
            continue
        if args.check:
            raise ValueError(f"Unity needs an update for {shipped.name}")
        shipped.parent.mkdir(exist_ok=True, parents=True)
        shutil.copyfile(master, shipped)
    print(f"Verified {len(pairs)} digital masters")


if __name__ == "__main__":
    main()
