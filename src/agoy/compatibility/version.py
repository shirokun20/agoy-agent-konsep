"""
Version Detection and Management

Detects AGOY Agent version (v2.x vs v3.x) and provides version comparison utilities.
"""

import re
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Optional

from packaging import version


class VersionSeries(str, Enum):
    """Major version series"""
    
    V2 = "2.x"
    V3 = "3.x"
    UNKNOWN = "unknown"


@dataclass
class VersionInfo:
    """Version information"""
    
    full_version: str
    major: int
    minor: int
    patch: int
    prerelease: Optional[str] = None
    series: VersionSeries = VersionSeries.UNKNOWN
    
    @classmethod
    def parse(cls, version_string: str) -> "VersionInfo":
        """
        Parse version string.
        
        Args:
            version_string: Version string (e.g., "3.0.0-alpha.1")
            
        Returns:
            VersionInfo object
        """
        # Parse using packaging.version
        parsed = version.parse(version_string)
        
        # Extract components
        major = parsed.major if hasattr(parsed, 'major') else 0
        minor = parsed.minor if hasattr(parsed, 'minor') else 0
        patch = parsed.micro if hasattr(parsed, 'micro') else 0
        
        # Extract prerelease (alpha, beta, rc)
        prerelease = None
        if hasattr(parsed, 'pre') and parsed.pre:
            prerelease = f"{parsed.pre[0]}{parsed.pre[1]}"
        
        # Determine series
        if major == 2:
            series = VersionSeries.V2
        elif major == 3:
            series = VersionSeries.V3
        else:
            series = VersionSeries.UNKNOWN
        
        return cls(
            full_version=version_string,
            major=major,
            minor=minor,
            patch=patch,
            prerelease=prerelease,
            series=series
        )
    
    def is_v2(self) -> bool:
        """Check if version is v2.x"""
        return self.series == VersionSeries.V2
    
    def is_v3(self) -> bool:
        """Check if version is v3.x"""
        return self.series == VersionSeries.V3
    
    def is_stable(self) -> bool:
        """Check if version is stable (not alpha/beta/rc)"""
        return self.prerelease is None
    
    def is_prerelease(self) -> bool:
        """Check if version is prerelease"""
        return self.prerelease is not None


class VersionDetector:
    """Detects AGOY Agent version in projects"""
    
    @staticmethod
    def detect_from_project(project_path: Path) -> Optional[VersionInfo]:
        """
        Detect AGOY version from project files.
        
        Args:
            project_path: Path to project directory
            
        Returns:
            VersionInfo if detected, None otherwise
        """
        # Check for agoy-agent directory (v2.x and v3.x)
        agoy_dir = project_path / "agoy-agent"
        if not agoy_dir.exists():
            return None
        
        # Check for v3.x indicators
        v3_indicators = [
            project_path / "agoy-constitution.yaml",
            project_path / "agoy-constitution.md",
            project_path / "agoy-specs",
            project_path / "agoy-changes",
        ]
        
        if any(indicator.exists() for indicator in v3_indicators):
            return VersionInfo.parse("3.0.0")
        
        # Assume v2.x if agoy-agent exists but no v3 indicators
        return VersionInfo.parse("2.3.0")
    
    @staticmethod
    def detect_from_file(file_path: Path) -> Optional[VersionInfo]:
        """
        Detect version from specific file (e.g., pyproject.toml, __init__.py).
        
        Args:
            file_path: Path to file
            
        Returns:
            VersionInfo if found, None otherwise
        """
        if not file_path.exists():
            return None
        
        content = file_path.read_text()
        
        # Look for version patterns
        patterns = [
            r'version\s*=\s*["\']([^"\']+)["\']',  # version = "3.0.0"
            r'__version__\s*=\s*["\']([^"\']+)["\']',  # __version__ = "3.0.0"
            r'VERSION\s*=\s*["\']([^"\']+)["\']',  # VERSION = "3.0.0"
        ]
        
        for pattern in patterns:
            match = re.search(pattern, content)
            if match:
                return VersionInfo.parse(match.group(1))
        
        return None


def get_current_version() -> VersionInfo:
    """
    Get current AGOY Agent version.
    
    Returns:
        Current version info
    """
    # Import here to avoid circular dependency
    from agoy.cli import AgoyCLI
    
    return VersionInfo.parse(AgoyCLI.VERSION)


def compare_versions(v1: str, v2: str) -> int:
    """
    Compare two version strings.
    
    Args:
        v1: First version
        v2: Second version
        
    Returns:
        -1 if v1 < v2, 0 if equal, 1 if v1 > v2
    """
    parsed_v1 = version.parse(v1)
    parsed_v2 = version.parse(v2)
    
    if parsed_v1 < parsed_v2:
        return -1
    elif parsed_v1 > parsed_v2:
        return 1
    else:
        return 0


def is_compatible(required_version: str, current_version: Optional[str] = None) -> bool:
    """
    Check if current version is compatible with required version.
    
    Compatibility rules:
    - v3.x current is compatible with v2.x required (backward compatible)
    - v3.x current is NOT compatible with v1.x required (too old)
    - Same major version: check current >= required
    
    Args:
        required_version: Required minimum version
        current_version: Current version (defaults to AGOY version)
        
    Returns:
        True if compatible, False otherwise
    """
    if current_version is None:
        current_version = get_current_version().full_version
    
    req = VersionInfo.parse(required_version)
    curr = VersionInfo.parse(current_version)
    
    # v3.x current is compatible with v2.x required (Phase 3 backward compatibility)
    if curr.major == 3 and req.major == 2:
        return True
    
    # v3.x current is NOT compatible with v1.x required
    if curr.major == 3 and req.major == 1:
        return False
    
    # Same major version: check current >= required
    return compare_versions(current_version, required_version) >= 0
