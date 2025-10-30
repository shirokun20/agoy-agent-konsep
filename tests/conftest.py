"""Pytest configuration and shared fixtures."""

from pathlib import Path
from typing import Dict, List

import pytest


@pytest.fixture
def sample_templates() -> Dict:
    """Provide sample template data for testing."""
    return {
        "en": {
            "header": "# AGOY Agent",
            "acknowledgment_section": "## Acknowledgments",
            "acknowledgment_intro": "Use these responses:",
            "acknowledgment_casual": "- **Casual:**",
            "acknowledgment_formal": "- **Formal:**",
            "acknowledgment_technical": "- **Technical:**",
            "setup_section": "## Setup",
            "setup_intro": "Installation instructions:",
            "commands_section": "## Commands",
            "commands_intro": "Available commands:",
            "commands": {
                "analysis_title": "### Analysis Commands",
                "analysis_items": [
                    {"cmd": "/agoy.audit", "desc": "Full audit"},
                    {"cmd": "/agoy.review", "desc": "Code review"},
                ],
                "spec_title": "### Spec Commands",
                "spec_items": [
                    {"cmd": "/agoy.spec", "desc": "Generate spec"},
                ],
                "generate_title": "### Generate Commands",
                "generate_items": [
                    {"cmd": "/agoy.generate", "desc": "Generate code"},
                ],
            },
            "style_section": "## Style",
            "style_principles": [
                "Clear and concise",
                "Well-documented",
            ],
            "test_section": "## Testing",
            "test_intro": "Run tests:",
            "integration_section": "## Integration",
            "integration_intro": "Compatible with:",
            "integration_tools": [
                "GitHub Copilot",
                "Cursor",
            ],
            "integration_note": "Works automatically!",
        },
        "id": {
            "header": "# AGOY Agent",
            "acknowledgment_section": "## Pengakuan",
            "acknowledgment_intro": "Gunakan respons ini:",
            "acknowledgment_casual": "- **Santai:**",
            "acknowledgment_formal": "- **Formal:**",
            "acknowledgment_technical": "- **Teknis:**",
            "setup_section": "## Pengaturan",
            "setup_intro": "Instruksi instalasi:",
            "commands_section": "## Perintah",
            "commands_intro": "Perintah tersedia:",
            "commands": {
                "analysis_title": "### Perintah Analisis",
                "analysis_items": [
                    {"cmd": "/agoy.audit", "desc": "Audit lengkap"},
                ],
                "spec_title": "### Perintah Spesifikasi",
                "spec_items": [
                    {"cmd": "/agoy.spec", "desc": "Buat spesifikasi"},
                ],
                "generate_title": "### Perintah Generate",
                "generate_items": [
                    {"cmd": "/agoy.generate", "desc": "Generate kode"},
                ],
            },
            "style_section": "## Gaya",
            "style_principles": [
                "Jelas dan ringkas",
            ],
            "test_section": "## Testing",
            "test_intro": "Jalankan tes:",
            "integration_section": "## Integrasi",
            "integration_intro": "Kompatibel dengan:",
            "integration_tools": [
                "GitHub Copilot",
            ],
            "integration_note": "Bekerja otomatis!",
        },
        "commands": {
            "python": {
                "setup": "pip install -r requirements.txt",
                "run": "python main.py",
                "test": "pytest",
            },
            "javascript": {
                "setup": "npm install",
                "run": "npm start",
                "test": "npm test",
            },
        },
    }


@pytest.fixture
def temp_project_dir(tmp_path: Path) -> Path:
    """Create a temporary project directory for testing.

    Args:
        tmp_path: Pytest's built-in tmp_path fixture

    Returns:
        Path to temporary project directory
    """
    project_dir = tmp_path / "test_project"
    project_dir.mkdir()
    return project_dir


@pytest.fixture
def sample_core_docs(tmp_path: Path) -> Path:
    """Create sample core documentation files.

    Args:
        tmp_path: Pytest's built-in tmp_path fixture

    Returns:
        Path to directory containing sample core docs
    """
    core_dir = tmp_path / "core"
    core_dir.mkdir()

    # Create sample docs
    (core_dir / "command-system.md").write_text("# Command System\n\nSample content.")
    (core_dir / "response-protocol.md").write_text("# Response Protocol\n\nSample content.")
    (core_dir / "language-detection.md").write_text("# Language Detection\n\nSample content.")
    (core_dir / "ai-tool-compatibility.md").write_text("# AI Tool Compatibility\n\nSample content.")

    return core_dir


@pytest.fixture
def sample_language_files(tmp_path: Path) -> Path:
    """Create sample language adapter files.

    Args:
        tmp_path: Pytest's built-in tmp_path fixture

    Returns:
        Path to directory containing sample language files
    """
    lang_dir = tmp_path / "languages"
    lang_dir.mkdir()

    # Create sample language files
    (lang_dir / "python.md").write_text("# Python Guide\n\nBest practices...")
    (lang_dir / "javascript.md").write_text("# JavaScript Guide\n\nBest practices...")
    (lang_dir / "typescript.md").write_text("# TypeScript Guide\n\nBest practices...")
    (lang_dir / "README.md").write_text("# Language Adapters\n\nOverview...")

    return lang_dir


@pytest.fixture
def sample_templates_dir(tmp_path: Path) -> Path:
    """Create sample template files.

    Args:
        tmp_path: Pytest's built-in tmp_path fixture

    Returns:
        Path to directory containing sample templates
    """
    templates_dir = tmp_path / "templates"
    templates_dir.mkdir()

    # Create sample templates
    (templates_dir / "code-analysis-report.md").write_text("# Code Analysis Report\n\n{{content}}")
    (templates_dir / "architecture-analysis-report.md").write_text(
        "# Architecture Report\n\n{{content}}"
    )
    (templates_dir / "data-analysis-report.md").write_text("# Data Report\n\n{{content}}")
    (templates_dir / "spec-template.md").write_text("# Spec Template\n\n{{content}}")

    return templates_dir
