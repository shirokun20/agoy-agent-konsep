"""
AGOY Agent v3.0 - Template System

Enhanced template system with multi-language support, variable substitution,
and comprehensive template library.
"""

from .engine import TemplateEngine
from .models import (
    Template,
    TemplateCategory,
    TemplateMetadata,
    TemplateVariable,
    VariableType,
)

__all__ = [
    "Template",
    "TemplateCategory",
    "TemplateEngine",
    "TemplateMetadata",
    "TemplateVariable",
    "VariableType",
]
