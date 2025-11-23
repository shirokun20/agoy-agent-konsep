"""
V2 to V3 migration logic.
"""

import re
from pathlib import Path
from typing import Dict, List, Optional

from .models import MigrationIssue, MigrationPlan, MigrationStep


class V2ToV3Migrator:
    """Handles migration from AGOY v2.x to v3.x."""
    
    # Command mappings from v2 to v3
    COMMAND_MAPPINGS = {
        "/agoy.audit": "/agoy.quality.validate --scope=comprehensive",
        "/agoy.review": "/agoy.quality.validate --scope=standard",
    }
    
    # File patterns that need updating
    FILE_PATTERNS = {
        "*.md": ["AGENTS.md", "README.md", "docs/**/*.md"],
        "*.py": ["src/**/*.py", "tests/**/*.py"],
        "*.toml": ["pyproject.toml"],
    }
    
    def __init__(self, project_path: Path):
        """Initialize v2 to v3 migrator.
        
        Args:
            project_path: Path to project directory
        """
        self.project_path = project_path
    
    def create_migration_plan(self, from_version: str, to_version: str) -> MigrationPlan:
        """Create migration plan from v2 to v3.
        
        Args:
            from_version: Source version (v2.x)
            to_version: Target version (v3.x)
            
        Returns:
            MigrationPlan object
        """
        issues: List[MigrationIssue] = []
        
        # Define migration steps
        steps = [
            MigrationStep.BACKUP,
            MigrationStep.VALIDATE,
            MigrationStep.UPDATE_CONFIG,
            MigrationStep.UPDATE_FILES,
            MigrationStep.UPDATE_DOCS,
            MigrationStep.GENERATE_BUNDLE,
            MigrationStep.VERIFY,
            MigrationStep.CLEANUP,
        ]
        
        # Breaking changes in v3
        breaking_changes = [
            "Constitutional framework is now required for new projects",
            "Workflow phases must be followed for structured development",
            "Quality gates enforce minimum thresholds",
            "Some v2 commands have new equivalents (see command mappings)",
        ]
        
        # Manual steps required
        manual_steps = [
            "Review and customize generated constitution.md",
            "Update CI/CD pipelines to use new quality gates",
            "Update team documentation with Phase 3 workflow",
            "Test migrated commands in your development environment",
        ]
        
        # Scan for potential issues
        issues.extend(self._scan_for_deprecated_commands())
        issues.extend(self._scan_for_config_updates())
        
        # Estimate duration (in seconds)
        estimated_duration = 180  # 3 minutes for typical project
        
        return MigrationPlan(
            from_version=from_version,
            to_version=to_version,
            steps=steps,
            estimated_duration=estimated_duration,
            backup_required=True,
            breaking_changes=breaking_changes,
            manual_steps=manual_steps,
            issues=issues,
        )
    
    def migrate_file(self, file_path: Path, dry_run: bool = False) -> Dict[str, List[str]]:
        """Migrate a single file to v3 format.
        
        Args:
            file_path: Path to file to migrate
            dry_run: If True, don't actually modify files
            
        Returns:
            Dictionary of changes made
        """
        changes: Dict[str, List[str]] = {}
        
        if not file_path.exists():
            return changes
        
        content = file_path.read_text()
        original_content = content
        
        # Update version references
        if "2.3.0" in content or "v2.3.0" in content:
            content = content.replace("2.3.0", "3.0.0-beta")
            content = content.replace("v2.3.0", "v3.0.0-beta")
            changes.setdefault("version_updates", []).append(str(file_path))
        
        # Update command references
        for old_cmd, new_cmd in self.COMMAND_MAPPINGS.items():
            if old_cmd in content:
                content = content.replace(old_cmd, new_cmd)
                changes.setdefault("command_updates", []).append(
                    f"{file_path}: {old_cmd} → {new_cmd}"
                )
        
        # Update documentation links
        if file_path.suffix == ".md":
            # Add Phase 3 documentation references
            if "## Related Documentation" in content:
                phase3_links = self._get_phase3_doc_links()
                if not any(link in content for link in phase3_links):
                    content = self._add_phase3_links(content)
                    changes.setdefault("doc_updates", []).append(str(file_path))
        
        # Update pyproject.toml
        if file_path.name == "pyproject.toml":
            content = self._update_pyproject_toml(content)
            if content != original_content:
                changes.setdefault("config_updates", []).append(str(file_path))
        
        # Write changes if not dry run
        if not dry_run and content != original_content:
            file_path.write_text(content)
        
        return changes
    
    def migrate_all_files(self, dry_run: bool = False) -> Dict[str, List[str]]:
        """Migrate all project files to v3 format.
        
        Args:
            dry_run: If True, don't actually modify files
            
        Returns:
            Dictionary of all changes made
        """
        all_changes: Dict[str, List[str]] = {}
        
        # Migrate markdown files
        for pattern in self.FILE_PATTERNS["*.md"]:
            for file_path in self.project_path.glob(pattern):
                changes = self.migrate_file(file_path, dry_run)
                for key, values in changes.items():
                    all_changes.setdefault(key, []).extend(values)
        
        # Migrate Python files
        for pattern in self.FILE_PATTERNS["*.py"]:
            for file_path in self.project_path.glob(pattern):
                if file_path.is_file():
                    changes = self.migrate_file(file_path, dry_run)
                    for key, values in changes.items():
                        all_changes.setdefault(key, []).extend(values)
        
        # Migrate config files
        for pattern in self.FILE_PATTERNS["*.toml"]:
            for file_path in self.project_path.glob(pattern):
                changes = self.migrate_file(file_path, dry_run)
                for key, values in changes.items():
                    all_changes.setdefault(key, []).extend(values)
        
        return all_changes
    
    def _scan_for_deprecated_commands(self) -> List[MigrationIssue]:
        """Scan for deprecated v2 commands in project files."""
        issues = []
        
        # Search in markdown and Python files
        for ext in ["*.md", "*.py"]:
            for file_path in self.project_path.rglob(ext):
                if file_path.is_file():
                    content = file_path.read_text()
                    for old_cmd in self.COMMAND_MAPPINGS.keys():
                        if old_cmd in content:
                            issues.append(MigrationIssue(
                                severity="warning",
                                message=f"Found deprecated command: {old_cmd}",
                                file_path=file_path,
                                suggestion=f"Will be updated to: {self.COMMAND_MAPPINGS[old_cmd]}",
                                auto_fixable=True,
                            ))
        
        return issues
    
    def _scan_for_config_updates(self) -> List[MigrationIssue]:
        """Scan for configuration files that need updates."""
        issues = []
        
        pyproject = self.project_path / "pyproject.toml"
        if pyproject.exists():
            content = pyproject.read_text()
            if "version = \"2." in content:
                issues.append(MigrationIssue(
                    severity="info",
                    message="pyproject.toml version needs updating",
                    file_path=pyproject,
                    suggestion="Version will be updated to 3.0.0-beta",
                    auto_fixable=True,
                ))
        
        return issues
    
    def _get_phase3_doc_links(self) -> List[str]:
        """Get Phase 3 documentation link strings."""
        return [
            "PHASE3-CONSTITUTION.md",
            "PHASE3-WORKFLOW.md",
            "PHASE3-QUALITY.md",
            "MIGRATION-V2-TO-V3.md",
        ]
    
    def _add_phase3_links(self, content: str) -> str:
        """Add Phase 3 documentation links to markdown content."""
        phase3_section = """
### Phase 3 Guides (v3.x)
- **[Constitutional Framework](../docs/guides/PHASE3-CONSTITUTION.md)** - Project constitution
- **[Workflow Management](../docs/guides/PHASE3-WORKFLOW.md)** - Development workflow
- **[Quality Assurance](../docs/guides/PHASE3-QUALITY.md)** - Quality gates and metrics
- **[Migration Guide](../docs/guides/MIGRATION-V2-TO-V3.md)** - v2→v3 migration
"""
        
        # Find "## Related Documentation" section
        pattern = r"## Related Documentation\n"
        if re.search(pattern, content):
            content = re.sub(
                pattern,
                f"## Related Documentation\n{phase3_section}\n",
                content,
            )
        
        return content
    
    def _update_pyproject_toml(self, content: str) -> str:
        """Update pyproject.toml for v3."""
        # Update version
        content = re.sub(
            r'version\s*=\s*"2\.\d+\.\d+"',
            'version = "3.0.0-beta"',
            content,
        )
        
        # Add Phase 3 dependencies if needed
        if "packaging" not in content:
            # Add packaging for version detection
            content = re.sub(
                r'(\[tool\.poetry\.dependencies\])',
                r'\1\npackaging = "^23.0"  # For AGOY Phase 3 version detection',
                content,
            )
        
        return content
