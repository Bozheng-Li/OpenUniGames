"""Blender command entry point: blender -b --factory-startup -P Atelier/make.py -- lamps."""
from __future__ import annotations

from importlib import import_module
from pathlib import Path
import sys

local=Path(__file__).resolve().parent
sys.path.insert(0,str(local))
for module in sys.argv[sys.argv.index("--")+1:]:
    if not (local/(module+".py")).is_file() or not module.isidentifier():
        raise ValueError(f"No workshop source named {module}")
    import_module(module).make()

