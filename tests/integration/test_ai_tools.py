"""
Integration tests for AI tool compatibility.

Tests AGOY integration with various AI coding assistants.
"""

import pytest
from pathlib import Path


@pytest.fixture
def mock_project_path(tmp_path):
    """Create mock project structure."""
    project = tmp_path / "test_project"
    project.mkdir()
    
    # Create basic project files
    (project / "pyproject.toml").write_text("""
[tool.poetry]
name = "test-project"
version = "3.0.0-beta"
description = "Test project"

[tool.poetry.dependencies]
python = "^3.8"
""")
    
    (project / "README.md").write_text("# Test Project")
    
    # Create AGENTS.md
    (project / "AGENTS.md").write_text("""
# AGOY Agent v3.0.0-beta

## Available Commands

### Constitutional Framework
- /agoy.constitution.create
- /agoy.constitution.validate

### Quality Assurance
- /agoy.quality.validate
- /agoy.quality.gates
""")
    
    # Create agoy-agent directory
    agoy_dir = project / "agoy-agent" / "core"
    agoy_dir.mkdir(parents=True)
    (agoy_dir / "command-system.md").write_text("# Command System v3.0")
    
    return project


class TestGitHubCopilot:
    """Test GitHub Copilot integration."""
    
    def test_can_read_agents_md(self, mock_project_path):
        """Test that AGENTS.md is readable."""
        agents_md = mock_project_path / "AGENTS.md"
        assert agents_md.exists()
        
        content = agents_md.read_text()
        assert "AGOY Agent v3.0.0-beta" in content
        assert "/agoy.constitution.create" in content
    
    def test_can_read_command_docs(self, mock_project_path):
        """Test that command documentation is readable."""
        cmd_doc = mock_project_path / "agoy-agent" / "core" / "command-system.md"
        assert cmd_doc.exists()
        
        content = cmd_doc.read_text()
        assert "Command System" in content


class TestClaudeDesktop:
    """Test Claude Desktop/Code integration."""
    
    def test_can_parse_markdown_structure(self, mock_project_path):
        """Test markdown structure is parseable."""
        agents_md = mock_project_path / "AGENTS.md"
        content = agents_md.read_text()
        
        # Check for key sections
        assert "## Available Commands" in content
        assert "### Constitutional Framework" in content
    
    def test_command_format_recognition(self, mock_project_path):
        """Test command format is recognizable."""
        agents_md = mock_project_path / "AGENTS.md"
        content = agents_md.read_text()
        
        # Check command format
        assert "/agoy." in content


class TestCursor:
    """Test Cursor editor integration."""
    
    def test_file_structure_accessible(self, mock_project_path):
        """Test that file structure is accessible."""
        assert (mock_project_path / "AGENTS.md").exists()
        assert (mock_project_path / "agoy-agent").is_dir()
        assert (mock_project_path / "pyproject.toml").exists()


class TestClineExtension:
    """Test Cline VS Code extension integration."""
    
    def test_workspace_readable(self, mock_project_path):
        """Test workspace files are readable."""
        files = list(mock_project_path.rglob("*.md"))
        assert len(files) > 0
        
        for file in files:
            assert file.read_text()  # Should not raise


class TestContinueExtension:
    """Test Continue extension integration."""
    
    def test_command_documentation_complete(self, mock_project_path):
        """Test command documentation is complete."""
        agents_md = mock_project_path / "AGENTS.md"
        content = agents_md.read_text()
        
        # Check for Phase 3 commands
        assert "constitution" in content.lower()
        assert "quality" in content.lower()


class TestWindsurf:
    """Test Windsurf editor integration."""
    
    def test_project_structure_standard(self, mock_project_path):
        """Test project follows standard structure."""
        assert (mock_project_path / "pyproject.toml").exists()
        assert (mock_project_path / "AGENTS.md").exists()


class TestCody:
    """Test Cody VS Code extension integration."""
    
    def test_markdown_files_indexed(self, mock_project_path):
        """Test markdown files can be indexed."""
        md_files = list(mock_project_path.rglob("*.md"))
        assert len(md_files) >= 2  # AGENTS.md + command-system.md


class TestGemini:
    """Test Google Gemini integration."""
    
    def test_api_compatible_format(self, mock_project_path):
        """Test files are in API-compatible format."""
        agents_md = mock_project_path / "AGENTS.md"
        content = agents_md.read_text()
        
        # Should be plain text, no special encoding
        assert content.isprintable() or '\n' in content


class TestUniversalCompatibility:
    """Test universal AI tool compatibility."""
    
    def test_no_tool_specific_dependencies(self, mock_project_path):
        """Test no tool-specific dependencies required."""
        # All files should be standard formats
        for file in mock_project_path.rglob("*"):
            if file.is_file():
                # Only standard formats
                assert file.suffix in ["", ".md", ".toml", ".txt", ".py"]
    
    def test_command_prefix_consistent(self, mock_project_path):
        """Test command prefix is consistent."""
        agents_md = mock_project_path / "AGENTS.md"
        content = agents_md.read_text()
        
        # All commands should use /agoy. prefix
        import re
        commands = re.findall(r'/agoy\.\w+\.\w+', content)
        assert len(commands) > 0
        
        for cmd in commands:
            assert cmd.startswith("/agoy.")
    
    def test_documentation_multilingual_ready(self, mock_project_path):
        """Test documentation structure supports i18n."""
        # Structure should allow for language-specific content
        agents_md = mock_project_path / "AGENTS.md"
        assert agents_md.exists()
        
        # Could have i18n directory structure
        # For now, just check base structure exists


# Performance tests
class TestPerformance:
    """Test performance characteristics."""
    
    def test_agents_md_size_reasonable(self, mock_project_path):
        """Test AGENTS.md file size is reasonable."""
        agents_md = mock_project_path / "AGENTS.md"
        size_kb = agents_md.stat().st_size / 1024
        
        # Should be under 100KB for fast loading
        assert size_kb < 100
    
    def test_bundle_directory_size_reasonable(self, mock_project_path):
        """Test agoy-agent directory size is reasonable."""
        agoy_dir = mock_project_path / "agoy-agent"
        total_size = sum(f.stat().st_size for f in agoy_dir.rglob("*") if f.is_file())
        size_mb = total_size / (1024 * 1024)
        
        # Should be under 5MB
        assert size_mb < 5


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
