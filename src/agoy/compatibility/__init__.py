"""
Backward Compatibility Layer

Provides compatibility between v2.x and v3.x versions of AGOY Agent.
Includes version detection, command aliasing, deprecation warnings,
and feature flags for gradual migration.
"""

from agoy.compatibility.version import VersionDetector, get_current_version
from agoy.compatibility.commands import CommandMapper, get_command_mapping
from agoy.compatibility.deprecation import deprecated, DeprecationManager
from agoy.compatibility.features import FeatureFlags, is_feature_enabled
from agoy.compatibility.mode import CompatibilityMode, get_compatibility_mode

__all__ = [
    "VersionDetector",
    "get_current_version",
    "CommandMapper",
    "get_command_mapping",
    "deprecated",
    "DeprecationManager",
    "FeatureFlags",
    "is_feature_enabled",
    "CompatibilityMode",
    "get_compatibility_mode",
]
