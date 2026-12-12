"""Builds the C core (csrc/ -> pcsr._core) through cffi. Everything else is in pyproject.toml."""

from setuptools import setup

setup(cffi_modules=["src/pcsr/_build_core.py:ffibuilder"])
