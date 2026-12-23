"""Render all mono cues or reproduce them in memory and compare with the WAV data."""

from __future__ import annotations

import argparse
import json

import numpy as np
from scipy.io import wavfile

from contact import RATE, ROOT
from press import CUES, master


def run(verify: bool) -> None:
    folder = ROOT / "Audio"
    proof = ROOT / "Review" / "printing.json"
    rows = []
    if not verify:
        folder.mkdir(exist_ok=True)
        proof.parent.mkdir(exist_ok=True)
    for name, cue in CUES.items():
        data, report = master(cue)
        path = folder / f"{name}.wav"
        if verify:
            rate, other = wavfile.read(path)
            if rate != RATE or other.dtype != data.dtype or not np.array_equal(other, data):
                raise ValueError("Changed output in " + name)
        else:
            wavfile.write(path, RATE, data)
        rows.append(report)
        print(
            "Matched" if verify else "Printed",
            name,
            "min",
            report["lowestGainDb"],
            "mean",
            report["meanReductionDb"],
            flush=True,
        )
    if not verify:
        proof.write_text(json.dumps(rows, indent=2, allow_nan=False) + "\n", encoding="utf8")
    elif rows != json.loads(proof.read_text(encoding="utf8")):
        raise ValueError("Reprinted layer statistics have changed")


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--verify", action="store_true", help="leave existing files untouched and compare")
    run(args.parse_args().verify)
