#!/usr/bin/env python3
"""Setup script for AGOY Agent.

This setup.py provides backward compatibility for development installations
and systems that don't fully support PEP 517/518. The main build configuration
is in pyproject.toml.

For development installation:
    pip install -e .

For production installation:
    pip install .
"""

from setuptools import setup

# All configuration is in pyproject.toml
# This file exists only for backward compatibility and editable installs
if __name__ == "__main__":
    setup()
