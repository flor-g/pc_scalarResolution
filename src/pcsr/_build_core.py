"""cffi build script: csrc/ -> the extension module pcsr._core.

Run by `pip install` through setup.py's `cffi_modules` (`make build`), which puts the module
beside the sources in an editable install. The C files are compiled
with -ffp-contract=off, so that the compiler fuses no multiply and add (clang fuses them by
default on arm64), and without -ffast-math: either would change the last bits, and
the C files are required to agree with src/pcsr/reference.py bit for bit.
"""

import os
import sys
from pathlib import Path

import cffi

CSRC = Path(__file__).resolve().parents[2] / "csrc"
SOURCES = ["settle.c", "unimodal.c"]

ffibuilder = cffi.FFI()
ffibuilder.cdef(
    "\n".join(
        line for line in (CSRC / "pcsr_core.h").read_text().splitlines()
        if not line.startswith("#")
    )
)
ffibuilder.set_source(
    "pcsr._core",
    '#include "pcsr_core.h"',
    # relative paths: setuptools refuses absolute ones in an installed build
    sources=[os.path.relpath(CSRC / name) for name in SOURCES],
    include_dirs=[os.path.relpath(CSRC)],
    extra_compile_args=(
        [] if sys.platform == "win32" else ["-std=c99", "-O2", "-ffp-contract=off", "-fno-fast-math"]
    ),
)
