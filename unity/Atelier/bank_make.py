"""Run inside Blender with Atelier/make.py -- bank_make."""

from bank_gate import make_gate
from bank_lake import make_lake
from bank_square import make_square


def make() -> None:
    make_lake()
    make_gate()
    make_square()
