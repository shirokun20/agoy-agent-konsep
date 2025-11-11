"""AGOY Agent - Universal AI Development Assistant.

A modern CLI tool for generating AI agent documentation bundles
that work with all major AI coding assistants.
"""

__version__ = "3.0.0-rc1"
__author__ = "AGOY Team"
__license__ = "MIT"

# Public API exports
from .cli import AgoyCLI, main
from .exceptions import AgoyError, GenerationError, ValidationError
from .generator import AgoyGenerator, GenerationStats, get_acknowledgment
from .validators import (
    validate_output_language,
    validate_programming_languages,
    validate_target_path,
)

__all__ = [
    "__version__",
    "AgoyError",
    "ValidationError",
    "GenerationError",
    "AgoyGenerator",
    "GenerationStats",
    "get_acknowledgment",
    "AgoyCLI",
    "main",
    "validate_output_language",
    "validate_programming_languages",
    "validate_target_path",
]
