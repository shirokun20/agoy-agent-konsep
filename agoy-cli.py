#!/usr/bin/env python3
"""
AGOY CLI v2.3.0 - Backward Compatibility Wrapper

This script provides backward compatibility for users running agoy-cli.py directly.
The main implementation has moved to src/agoy/ for better organization and testing.

For new installations, use:
  - Development: pip install -e .
  - Production: pip install agoy-agent
  - Direct run: python -m agoy.cli
"""

import sys
from pathlib import Path

# Add src to path for development mode
src_path = Path(__file__).parent / "src"
if src_path.exists():
    sys.path.insert(0, str(src_path))

try:
    # Import from new modular structure
    from agoy.cli import main

    if __name__ == "__main__":
        sys.exit(main())

except ImportError as e:
    # Fallback error message if src/agoy not found
    print("Error: Could not import agoy module.")
    print("Please install: pip install -e .")
    print(f"Details: {e}")
    sys.exit(1)
