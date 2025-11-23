"""
Migration validation logic.
"""

from pathlib import Path
from typing import List, Optional

from ..compatibility.version import VersionDetector, compare_versions
from .models import MigrationIssue, ValidationResult


class MigrationValidator:
    """Validates migration compatibility and requirements."""
    
    def __init__(self, project_path: Path):
        """Initialize migration validator.
        
        Args:
            project_path: Path to project directory
        """
        self.project_path = project_path
        self.version_detector = VersionDetector()
    
    def validate_migration(
        self,
        from_version: str,
        to_version: str,
    ) -> ValidationResult:
        """Validate migration from one version to another.
        
        Args:
            from_version: Source version
            to_version: Target version
            
        Returns:
            ValidationResult object
        """
        issues: List[MigrationIssue] = []
        checks_passed = 0
        checks_failed = 0
        checks_total = 0
        
        # Check 1: Version compatibility
        checks_total += 1
        if not self._is_valid_version_path(from_version, to_version):
            issues.append(MigrationIssue(
                severity="error",
                message=f"Invalid migration path: {from_version} → {to_version}",
                suggestion="Ensure you're migrating from v2.x to v3.x",
            ))
            checks_failed += 1
        else:
            checks_passed += 1
        
        # Check 2: Project structure
        checks_total += 1
        structure_issues = self._validate_project_structure()
        if structure_issues:
            issues.extend(structure_issues)
            checks_failed += 1
        else:
            checks_passed += 1
        
        # Check 3: Configuration files
        checks_total += 1
        config_issues = self._validate_config_files()
        if config_issues:
            issues.extend(config_issues)
            checks_failed += 1
        else:
            checks_passed += 1
        
        # Check 4: AGOY bundle
        checks_total += 1
        bundle_issues = self._validate_agoy_bundle()
        if bundle_issues:
            issues.extend(bundle_issues)
            checks_failed += 1
        else:
            checks_passed += 1
        
        # Check 5: Dependencies
        checks_total += 1
        dep_issues = self._validate_dependencies()
        if dep_issues:
            issues.extend(dep_issues)
            checks_failed += 1
        else:
            checks_passed += 1
        
        # Calculate compatibility score
        compatibility_score = int((checks_passed / checks_total) * 100)
        
        # Determine if migration is valid
        is_valid = not any(issue.severity == "error" for issue in issues)
        
        return ValidationResult(
            is_valid=is_valid,
            compatibility_score=compatibility_score,
            issues=issues,
            checks_passed=checks_passed,
            checks_failed=checks_failed,
            checks_total=checks_total,
        )
    
    def _is_valid_version_path(self, from_version: str, to_version: str) -> bool:
        """Check if migration path is valid."""
        # Only support v2.x → v3.x for now
        try:
            cmp = compare_versions(from_version, to_version)
            if cmp >= 0:  # from >= to
                return False
            
            # Check major version change
            from_major = int(from_version.split(".")[0].lstrip("v"))
            to_major = int(to_version.split(".")[0].lstrip("v"))
            
            return from_major == 2 and to_major == 3
        except Exception:
            return False
    
    def _validate_project_structure(self) -> List[MigrationIssue]:
        """Validate project structure."""
        issues = []
        
        # Check for required files
        required_files = ["pyproject.toml", "README.md"]
        for file_name in required_files:
            file_path = self.project_path / file_name
            if not file_path.exists():
                issues.append(MigrationIssue(
                    severity="warning",
                    message=f"Missing recommended file: {file_name}",
                    file_path=file_path,
                    suggestion=f"Consider adding {file_name} for better project documentation",
                ))
        
        # Check for src directory
        src_dir = self.project_path / "src"
        if not src_dir.exists():
            issues.append(MigrationIssue(
                severity="info",
                message="No src/ directory found",
                suggestion="Project may not follow standard Python structure",
            ))
        
        return issues
    
    def _validate_config_files(self) -> List[MigrationIssue]:
        """Validate configuration files."""
        issues = []
        
        # Check pyproject.toml
        pyproject = self.project_path / "pyproject.toml"
        if pyproject.exists():
            content = pyproject.read_text()
            if "agoy" not in content.lower():
                issues.append(MigrationIssue(
                    severity="info",
                    message="pyproject.toml doesn't mention AGOY",
                    file_path=pyproject,
                    suggestion="This might not be an AGOY project",
                ))
        
        return issues
    
    def _validate_agoy_bundle(self) -> List[MigrationIssue]:
        """Validate AGOY agent bundle."""
        issues = []
        
        # Check AGENTS.md
        agents_md = self.project_path / "AGENTS.md"
        if not agents_md.exists():
            issues.append(MigrationIssue(
                severity="warning",
                message="AGENTS.md not found",
                file_path=agents_md,
                suggestion="Run agoy-cli.py init to generate AGOY bundle",
                auto_fixable=True,
            ))
        else:
            # Check version in AGENTS.md
            content = agents_md.read_text()
            if "Version: 2." in content:
                issues.append(MigrationIssue(
                    severity="info",
                    message="AGENTS.md is at version 2.x",
                    file_path=agents_md,
                    suggestion="Will be updated to v3.0 during migration",
                    auto_fixable=True,
                ))
        
        # Check agoy-agent directory
        agoy_dir = self.project_path / "agoy-agent"
        if not agoy_dir.exists():
            issues.append(MigrationIssue(
                severity="warning",
                message="agoy-agent/ directory not found",
                suggestion="Run agoy-cli.py init to generate AGOY bundle",
                auto_fixable=True,
            ))
        
        return issues
    
    def _validate_dependencies(self) -> List[MigrationIssue]:
        """Validate project dependencies."""
        issues = []
        
        # Check requirements files
        req_files = [
            "requirements.txt",
            "requirements-dev.txt",
            "pyproject.toml",
        ]
        
        has_deps = False
        for req_file in req_files:
            if (self.project_path / req_file).exists():
                has_deps = True
                break
        
        if not has_deps:
            issues.append(MigrationIssue(
                severity="info",
                message="No dependency files found",
                suggestion="Consider adding requirements.txt or pyproject.toml",
            ))
        
        return issues
