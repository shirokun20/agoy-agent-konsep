"""
Compatibility tests for AGOY v2 and v3.

Tests backward compatibility and migration functionality.
"""

import pytest
from pathlib import Path

from src.agoy.compatibility.version import VersionInfo, compare_versions, is_compatible
from src.agoy.compatibility.commands import CommandMapper, translate_command
from src.agoy.migration import MigrationEngine, MigrationValidator


class TestVersionCompatibility:
    """Test version detection and compatibility."""
    
    def test_version_comparison(self):
        """Test version comparison logic."""
        assert compare_versions("2.3.0", "3.0.0") < 0
        assert compare_versions("3.0.0", "2.3.0") > 0
        assert compare_versions("3.0.0", "3.0.0") == 0
    
    def test_v2_v3_compatibility_check(self):
        """Test v2/v3 compatibility detection."""
        assert is_compatible("2.3.0", "3.0.0")
        assert not is_compatible("1.0.0", "3.0.0")
    
    def test_version_info_parsing(self):
        """Test version info parsing."""
        v2 = VersionInfo.parse("2.3.0")
        assert v2.major == 2
        assert v2.minor == 3
        assert v2.patch == 0
        assert v2.is_v2()
        
        v3 = VersionInfo.parse("3.0.0-beta")
        assert v3.major == 3
        assert v3.is_v3()
        assert v3.is_prerelease()


class TestCommandCompatibility:
    """Test command mapping and translation."""
    
    def test_command_mapping_v2_to_v3(self):
        """Test v2 commands map to v3 equivalents."""
        mapper = CommandMapper()
        
        # Test deprecated command mapping
        v3_cmd = mapper.map_command("/agoy.audit")
        assert v3_cmd is not None
        assert "quality.validate" in v3_cmd
    
    def test_deprecated_command_detection(self):
        """Test deprecated command detection."""
        mapper = CommandMapper()
        assert mapper.is_deprecated("/agoy.audit")
        assert not mapper.is_deprecated("/agoy.quality.validate")
    
    def test_command_translation_with_warning(self):
        """Test command translation with warnings."""
        result = translate_command("/agoy.audit", warn=False)
        assert result is not None
        assert "/agoy.quality" in result


class TestMigrationValidation:
    """Test migration validation logic."""
    
    @pytest.fixture
    def mock_project(self, tmp_path):
        """Create mock v2 project."""
        project = tmp_path / "v2_project"
        project.mkdir()
        
        (project / "pyproject.toml").write_text("""
[tool.poetry]
name = "test-project"
version = "2.3.0"
""")
        
        (project / "AGENTS.md").write_text("""
# AGOY Agent v2.3.0

Commands:
- /agoy.audit
- /agoy.review
""")
        
        return project
    
    def test_migration_validation(self, mock_project):
        """Test migration validation."""
        validator = MigrationValidator(mock_project)
        result = validator.validate_migration("2.3.0", "3.0.0")
        
        assert result is not None
        assert result.checks_total > 0
        assert result.compatibility_score >= 0
    
    def test_project_structure_validation(self, mock_project):
        """Test project structure validation."""
        validator = MigrationValidator(mock_project)
        result = validator.validate_migration("2.3.0", "3.0.0")
        
        # Should pass basic structure checks
        assert result.checks_passed >= 1


class TestMigrationEngine:
    """Test migration engine functionality."""
    
    @pytest.fixture
    def mock_v2_project(self, tmp_path):
        """Create complete mock v2 project."""
        project = tmp_path / "v2_project"
        project.mkdir()
        
        (project / "pyproject.toml").write_text("""
[tool.poetry]
name = "test-project"
version = "2.3.0"
description = "Test"

[tool.poetry.dependencies]
python = "^3.8"
""")
        
        (project / "AGENTS.md").write_text("""
# AGOY Agent v2.3.0

## Commands
- /agoy.audit - Code analysis
- /agoy.review - Code review
""")
        
        (project / "README.md").write_text("# Project v2.3.0")
        
        return project
    
    def test_migration_plan_creation(self, mock_v2_project):
        """Test migration plan creation."""
        engine = MigrationEngine(mock_v2_project)
        plan = engine.plan_migration("2.3.0", "3.0.0")
        
        assert plan is not None
        assert len(plan.steps) > 0
        assert plan.from_version == "2.3.0"
        assert plan.to_version == "3.0.0"
    
    def test_dry_run_migration(self, mock_v2_project):
        """Test dry-run migration (no changes)."""
        engine = MigrationEngine(mock_v2_project)
        plan = engine.plan_migration("2.3.0", "3.0.0")
        
        result = engine.execute_migration(plan, dry_run=True, create_backup=False)
        
        assert result is not None
        assert result.status.value in ["completed", "in_progress"]
    
    def test_backup_before_migration(self, mock_v2_project):
        """Test backup creation before migration."""
        from src.agoy.migration import BackupManager
        
        backup_mgr = BackupManager()
        backup_info = backup_mgr.create_backup(mock_v2_project, "2.3.0")
        
        assert backup_info is not None
        assert backup_info.backup_path.exists()
        assert backup_info.version == "2.3.0"


class TestBackwardCompatibility:
    """Test backward compatibility features."""
    
    def test_v2_commands_still_work(self):
        """Test v2 commands are still recognized."""
        mapper = CommandMapper()
        
        # v2 commands should map to v3 equivalents
        assert mapper.map_command("/agoy.audit") is not None
    
    def test_deprecation_warnings_available(self):
        """Test deprecation warnings can be generated."""
        from src.agoy.compatibility.deprecation import DeprecationManager
        
        mgr = DeprecationManager()
        mgr.register(
            "test_feature",
            "2.3.0",
            "3.1.0",
            "Use new_feature instead",
        )
        
        assert mgr.is_deprecated("test_feature")
    
    def test_feature_flags_functional(self):
        """Test feature flags work correctly."""
        from src.agoy.compatibility.features import FeatureFlags
        
        flags = FeatureFlags()
        assert flags.is_enabled("constitutional_framework")


class TestCompatibilityMode:
    """Test compatibility mode settings."""
    
    def test_compatibility_levels(self):
        """Test different compatibility levels."""
        from src.agoy.compatibility.mode import CompatibilityMode, CompatibilityLevel
        
        mode = CompatibilityMode()
        
        # Test STRICT mode
        mode.set_level(CompatibilityLevel.STRICT)
        assert mode.get_level() == CompatibilityLevel.STRICT
        
        # Test NORMAL mode
        mode.set_level(CompatibilityLevel.NORMAL)
        assert mode.get_level() == CompatibilityLevel.NORMAL
    
    def test_legacy_mode_with_expiry(self):
        """Test legacy mode expiration."""
        from src.agoy.compatibility.mode import CompatibilityMode, CompatibilityLevel
        
        mode = CompatibilityMode()
        mode.set_level(CompatibilityLevel.LEGACY)
        
        # Should have expiry date
        config = mode.get_config()
        assert config.expiry_date is not None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
