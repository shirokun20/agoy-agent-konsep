"""
AGOY Agent Generator - Core Business Logic

This module contains the core generation logic for AGOY Agent bundles.
It handles file copying, content generation, and bundle creation.
"""

import json
import shutil
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from agoy.exceptions import GenerationError, TemplateError, ValidationError
from agoy.validators import (
    sanitize_filename,
    validate_output_language,
    validate_programming_languages,
    validate_target_path,
)


@dataclass
class GenerationStats:
    """Statistics from bundle generation"""

    total_files: int = 0
    total_lines: int = 0
    language_files: int = 0
    template_files: int = 0
    core_files: int = 0
    example_files: int = 0
    errors: List[str] = field(default_factory=list)


class AgoyGenerator:
    """
    Core business logic for AGOY Agent bundle generation.

    This class handles:
    - AGENTS.md generation
    - Language adapter copying
    - Template copying
    - Core documentation copying
    - Example copying
    - Default template creation
    """

    # Supported languages
    SUPPORTED_OUTPUT_LANGS = ["id", "en", "es", "ja"]
    SUPPORTED_PROG_LANGS = [
        "kotlin",
        "javascript",
        "typescript",
        "python",
        "java",
        "go",
        "rust",
        "php",
    ]

    # Version
    VERSION = "2.3.0"

    def __init__(self, base_path: Optional[Path] = None) -> None:
        """
        Initialize generator with base paths.

        Args:
            base_path: Base directory containing source files (defaults to cwd)
        """
        self.base_path = base_path or Path.cwd()
        self.i18n_path = self.base_path / "i18n"
        self.languages_path = self.base_path / "languages"
        self.templates_path = self.base_path / "templates"
        self.core_path = self.base_path / "core"
        self.examples_path = self.base_path / "examples"

    def generate_bundle(
        self,
        output_lang: str,
        prog_langs: List[str],
        target_path: Path,
        dry_run: bool = False,
    ) -> GenerationStats:
        """
        Generate complete AGOY Agent bundle.

        Args:
            output_lang: Output language code (id, en, es, ja)
            prog_langs: List of programming languages
            target_path: Target directory for bundle
            dry_run: If True, don't write files (validation only)

        Returns:
            GenerationStats with file counts and lines

        Raises:
            ValidationError: If inputs are invalid
            GenerationError: If generation fails
        """
        # Validate inputs
        output_lang = validate_output_language(output_lang)
        prog_langs = validate_programming_languages(prog_langs)
        target_path = validate_target_path(str(target_path))

        stats = GenerationStats()

        try:
            # 1. Generate AGENTS.md
            agents_content = self.generate_agents_md(output_lang, prog_langs)
            if not dry_run:
                agents_path = target_path / "AGENTS.md"
                self._write_file(agents_path, agents_content)
                stats.total_files += 1
                stats.total_lines += len(agents_content.split("\n"))

            # 2. Copy core documentation
            if not dry_run:
                stats.core_files = self._copy_core_docs(target_path)
                stats.total_files += stats.core_files

            # 3. Copy templates
            if not dry_run:
                stats.template_files = self._copy_templates(target_path)
                stats.total_files += stats.template_files

            # 4. Copy language adapters
            if not dry_run:
                lang_files, lang_lines = self._copy_language_adapters(prog_langs, target_path)
                stats.language_files = lang_files
                stats.total_files += lang_files
                stats.total_lines += lang_lines

            # 5. Copy examples (if available)
            if not dry_run:
                stats.example_files = self._copy_examples(target_path)
                stats.total_files += stats.example_files

            # 6. Create bundle README
            if not dry_run:
                readme_content = self._generate_bundle_readme(output_lang, prog_langs)
                readme_path = target_path / "agoy-agent" / "README.md"
                self._write_file(readme_path, readme_content)
                stats.total_files += 1
                stats.total_lines += len(readme_content.split("\n"))

            return stats

        except (ValidationError, TemplateError) as e:
            raise
        except Exception as e:
            raise GenerationError(f"Bundle generation failed: {e}") from e

    def generate_agents_md(self, lang: str, prog_langs: List[str]) -> str:
        """
        Generate AGENTS.md content.

        Args:
            lang: Output language code
            prog_langs: List of programming languages

        Returns:
            Complete AGENTS.md content as string

        Raises:
            TemplateError: If template loading fails
        """
        # Load templates
        templates = self._load_templates_json()
        if not templates:
            raise TemplateError("Could not load i18n templates")

        # Get language template (fallback to English)
        t = templates.get(lang, templates.get("en", {}))
        if not t:
            raise TemplateError(f"No templates found for language: {lang}")

        cmds = templates.get("commands", {})

        # Acknowledgment maps
        ack_map = {
            "id": {
                "casual": ["siap bos", "siap komandan", "oke bos"],
                "formal": ["siap, tuan", "baik, pak"],
                "technical": ["understood", "processing", "executing"],
            },
            "en": {
                "casual": ["roger that", "got it", "on it"],
                "formal": ["acknowledged", "affirmative", "confirmed"],
                "technical": ["processing", "executing", "running"],
            },
            "es": {
                "casual": ["entendido jefe", "vale", "ok"],
                "formal": ["afirmativo", "confirmado"],
                "technical": ["procesando", "ejecutando"],
            },
            "ja": {
                "casual": ["了解です", "わかりました", "やります"],
                "formal": ["承知しました", "確認しました"],
                "technical": ["処理中", "実行中"],
            },
        }

        acks = ack_map.get(lang, ack_map["en"])

        # Build content sections
        content = [
            t.get("header", "# AGOY Agent"),
            "",
            "## 📚 Documentation Structure",
            "",
            "This AGENTS.md provides an overview and quick reference. For detailed examples, best practices, and language-specific analysis rules:",
            "",
            "- **Language Details**: See `agoy-agent/languages/*.md` for comprehensive code examples (good vs bad), framework-specific patterns, and analysis rules",
            "- **Report Templates**: See `agoy-agent/templates/*.md` for output format examples",
            "- **Core Concepts**: See `agoy-agent/core/*.md` for command system, response protocols, and methodology",
            "",
            "> **📌 Note on Multi-Language Examples:** Core documentation intentionally includes examples from multiple programming languages (Python, Kotlin, Java, Go, etc.) to serve as comprehensive references for AI agents. This enables AGOY to understand command patterns across different tech stacks. Only the selected language adapters in `agoy-agent/languages/` are customized for your project.",
            "",
            "---",
            "",
            t.get("acknowledgment_section", "## Acknowledgment"),
            t.get("acknowledgment_intro", ""),
            "",
            f"{t.get('acknowledgment_casual', 'Casual:')} {', '.join(acks['casual'])}",
            f"{t.get('acknowledgment_formal', 'Formal:')} {', '.join(acks['formal'])}",
            f"{t.get('acknowledgment_technical', 'Technical:')} {', '.join(acks['technical'])}",
            "",
            t.get("setup_section", "## Setup"),
            t.get("setup_intro", ""),
            "",
        ]

        # Add commands for each programming language
        for pl in prog_langs:
            if pl in cmds:
                content.append(f"### {pl.capitalize()}")
                content.append("")
                content.append("```bash")
                content.append("# Setup")
                content.append(cmds[pl].get("setup", ""))
                content.append("")
                content.append("# Run")
                content.append(cmds[pl].get("run", ""))
                content.append("")
                content.append("# Test")
                content.append(cmds[pl].get("test", ""))
                content.append("```")
                content.append("")

        # Available Commands Section
        content.extend(
            [
                t.get("commands_section", "## Available Commands"),
                t.get("commands_intro", ""),
                "",
            ]
        )

        # Command categories
        commands_dict = t.get("commands", {})

        # Analysis Commands
        if "analysis_title" in commands_dict:
            content.append(commands_dict["analysis_title"])
            for item in commands_dict.get("analysis_items", []):
                content.append(f"- `{item['cmd']}` - {item['desc']}")
            content.append("")

        # Spec Commands
        if "spec_title" in commands_dict:
            content.append(commands_dict["spec_title"])
            for item in commands_dict.get("spec_items", []):
                content.append(f"- `{item['cmd']}` - {item['desc']}")
            content.append("")

        # Generate Commands
        if "generate_title" in commands_dict:
            content.append(commands_dict["generate_title"])
            for item in commands_dict.get("generate_items", []):
                content.append(f"- `{item['cmd']}` - {item['desc']}")
            content.append("")

        # Phase 3: Advanced Commands (v3.0+)
        content.extend(self._generate_phase3_commands(lang))

        # Style section
        content.extend([t.get("style_section", "## Style"), ""])
        for principle in t.get("style_principles", []):
            content.append(f"- {principle}")
        content.append("")

        # Analysis Philosophy
        content.extend(
            [
                "## 🎯 Analysis Philosophy",
                "",
                "AGOY Agent focuses on:",
                "",
                "1. **Deep Analysis** - Context-aware analysis with actionable recommendations",
                "2. **Spec-Driven Development** - Clear specifications before implementation",
                "3. **Best Practices** - Language-specific patterns and conventions",
                "4. **Code Quality** - Maintainability, readability, and performance",
                "5. **Structured Output** - Consistent report formats with priorities",
                "",
                "### Analysis Workflow",
                "",
                "1. **Context Gathering** - Understand codebase structure and requirements",
                "2. **Pattern Detection** - Identify good patterns and anti-patterns",
                "3. **Quality Assessment** - Evaluate against best practices and standards",
                "4. **Recommendation Generation** - Prioritized, actionable improvements",
                "5. **Report Generation** - Structured output with examples and metrics",
                "",
                "---",
                "",
            ]
        )

        # Test section
        content.extend(
            [
                t.get("test_section", "## Testing"),
                t.get("test_intro", ""),
                "",
                "**Before committing:**",
                "- Run all tests and ensure they pass",
                "- Check code coverage meets project standards",
                "- Verify linting passes with no errors",
                "- Review changes against analysis recommendations",
                "",
            ]
        )

        # Code Examples Reference
        content.extend(
            [
                "## 📖 Code Quality Guidelines",
                "",
                "For detailed code examples (✅ Good vs ❌ Bad), best practices, and language-specific analysis rules:",
                "",
            ]
        )
        for pl in prog_langs:
            content.append(f"- **{pl.capitalize()}**: See `agoy-agent/languages/{pl}.md`")

        content.extend(
            [
                "",
                "Each language file contains:",
                "- ✅ **Good Code Examples** with explanations",
                "- ❌ **Bad Code Examples** (anti-patterns to avoid)",
                "- 📋 **Best Practices** specific to the language/framework",
                "- 🔍 **Analysis Rules** for code quality checks",
                "- 📊 **Example Analysis** with before/after comparisons",
                "",
                "---",
                "",
            ]
        )

        # Report Templates Reference
        content.extend(
            [
                "## 📄 Report Templates",
                "",
                "Analysis reports follow structured templates. See `agoy-agent/templates/` for:",
                "",
                "- `code-analysis-report.md` - Code quality analysis format",
                "- `architecture-analysis-report.md` - System architecture review format",
                "- `data-analysis-report.md` - Data structure analysis format",
                "- `spec-template.md` - Feature specification format",
                "",
                "Each template includes:",
                "- Executive Summary",
                "- Detailed Findings (Strengths, Improvements, Critical Issues)",
                "- Metrics and Scores",
                "- Prioritized Recommendations",
                "- Action Plan with timelines",
                "",
                "---",
                "",
            ]
        )

        # Integration section
        content.extend(
            [
                t.get("integration_section", "## Integration"),
                t.get("integration_intro", ""),
                "",
            ]
        )
        for tool in t.get("integration_tools", []):
            content.append(f"- {tool}")

        content.extend(
            [
                "",
                t.get("integration_note", ""),
                "",
                "---",
                "",
                "## 🚀 Quick Start",
                "",
                "1. **Initial Analysis**: `/agoy.analisis.architecture --scope=full`",
                '2. **Code Review**: `/agoy.analisis.code --files="src/**" --depth=deep`',
                "3. **Check Language Guide**: Read `agoy-agent/languages/{your-language}.md`",
                "4. **Follow Recommendations**: Implement prioritized improvements",
                "5. **Validate**: Re-run analysis to measure improvement",
                "",
            ]
        )

        return "\n".join(content)

    def _generate_phase3_commands(self, lang: str) -> List[str]:
        """
        Generate Phase 3 (v3.0+) command documentation.
        
        Args:
            lang: Language code
            
        Returns:
            List of content lines
        """
        content = []
        
        # Command definitions for Phase 3
        commands_data = {
            "en": {
                "constitutional": {
                    "title": "### 🏛️ Constitutional Framework Commands",
                    "commands": [
                        ("/agoy.constitution.create", "Create project constitution with governance principles"),
                        ("/agoy.constitution.update", "Update constitution principles or governance model"),
                        ("/agoy.constitution.validate", "Check project compliance with constitution"),
                        ("/agoy.constitution.show", "Display current constitution details"),
                        ("/agoy.constitution.enforce", "Apply governance rules and compliance checking"),
                        ("/agoy.constitution.export", "Export constitution to different formats"),
                        ("/agoy.constitution.import", "Import constitution from file"),
                    ]
                },
                "change": {
                    "title": "### 🔄 Change Management Commands",
                    "commands": [
                        ("/agoy.change.propose", "Create structured change proposal"),
                        ("/agoy.change.plan", "Create implementation plan for change"),
                        ("/agoy.change.track", "Track change implementation progress"),
                        ("/agoy.change.validate", "Validate change against specifications"),
                        ("/agoy.change.archive", "Archive completed changes"),
                        ("/agoy.change.list", "List all changes by state"),
                        ("/agoy.change.show", "Show detailed change information"),
                    ]
                },
                "workflow": {
                    "title": "### 📋 Workflow Control Commands",
                    "commands": [
                        ("/agoy.workflow.init", "Initialize project workflow"),
                        ("/agoy.workflow.status", "Show current workflow phase and progress"),
                        ("/agoy.workflow.next", "Advance to next workflow phase"),
                        ("/agoy.workflow.validate", "Validate current phase requirements"),
                        ("/agoy.workflow.dashboard", "Show interactive project dashboard"),
                    ]
                },
                "quality": {
                    "title": "### ✅ Quality Assurance Commands",
                    "commands": [
                        ("/agoy.quality.validate", "Run comprehensive quality validation"),
                        ("/agoy.quality.gates", "Check quality gates for current phase"),
                        ("/agoy.quality.metrics", "Display quality metrics dashboard"),
                        ("/agoy.quality.test", "Run automated quality tests"),
                        ("/agoy.quality.report", "Generate quality assessment report"),
                    ]
                },
                "analytics": {
                    "title": "### 📊 Analytics & Reporting Commands",
                    "commands": [
                        ("/agoy.analytics.dashboard", "Show analytics dashboard"),
                        ("/agoy.analytics.trends", "Analyze quality trends over time"),
                        ("/agoy.analytics.progress", "Track project progress metrics"),
                        ("/agoy.analytics.export", "Export analytics data (JSON, HTML, PDF)"),
                        ("/agoy.analytics.report", "Generate comprehensive analytics report"),
                    ]
                },
                "project": {
                    "title": "### 🗂️ Project Management Commands",
                    "commands": [
                        ("/agoy.project.init", "Initialize AGOY project structure"),
                        ("/agoy.project.status", "Show project status summary"),
                        ("/agoy.project.validate", "Validate project structure"),
                        ("/agoy.project.info", "Display project information"),
                    ]
                }
            },
            "id": {
                "constitutional": {
                    "title": "### 🏛️ Perintah Constitutional Framework",
                    "commands": [
                        ("/agoy.constitution.create", "Buat konstitusi project dengan prinsip governance"),
                        ("/agoy.constitution.update", "Update prinsip konstitusi atau model governance"),
                        ("/agoy.constitution.validate", "Cek kepatuhan project dengan konstitusi"),
                        ("/agoy.constitution.show", "Tampilkan detail konstitusi saat ini"),
                        ("/agoy.constitution.enforce", "Terapkan aturan governance dan compliance checking"),
                        ("/agoy.constitution.export", "Export konstitusi ke berbagai format"),
                        ("/agoy.constitution.import", "Import konstitusi dari file"),
                    ]
                },
                "change": {
                    "title": "### 🔄 Perintah Change Management",
                    "commands": [
                        ("/agoy.change.propose", "Buat proposal perubahan terstruktur"),
                        ("/agoy.change.plan", "Buat rencana implementasi untuk perubahan"),
                        ("/agoy.change.track", "Lacak progres implementasi perubahan"),
                        ("/agoy.change.validate", "Validasi perubahan terhadap spesifikasi"),
                        ("/agoy.change.archive", "Arsipkan perubahan yang sudah selesai"),
                        ("/agoy.change.list", "Tampilkan semua perubahan berdasarkan status"),
                        ("/agoy.change.show", "Tampilkan informasi detail perubahan"),
                    ]
                },
                "workflow": {
                    "title": "### 📋 Perintah Workflow Control",
                    "commands": [
                        ("/agoy.workflow.init", "Inisialisasi workflow project"),
                        ("/agoy.workflow.status", "Tampilkan fase workflow dan progress saat ini"),
                        ("/agoy.workflow.next", "Lanjut ke fase workflow berikutnya"),
                        ("/agoy.workflow.validate", "Validasi requirement fase saat ini"),
                        ("/agoy.workflow.dashboard", "Tampilkan dashboard project interaktif"),
                    ]
                },
                "quality": {
                    "title": "### ✅ Perintah Quality Assurance",
                    "commands": [
                        ("/agoy.quality.validate", "Jalankan validasi kualitas komprehensif"),
                        ("/agoy.quality.gates", "Cek quality gates untuk fase saat ini"),
                        ("/agoy.quality.metrics", "Tampilkan dashboard metrics kualitas"),
                        ("/agoy.quality.test", "Jalankan automated quality tests"),
                        ("/agoy.quality.report", "Generate laporan assessment kualitas"),
                    ]
                },
                "analytics": {
                    "title": "### 📊 Perintah Analytics & Reporting",
                    "commands": [
                        ("/agoy.analytics.dashboard", "Tampilkan dashboard analytics"),
                        ("/agoy.analytics.trends", "Analisis trend kualitas sepanjang waktu"),
                        ("/agoy.analytics.progress", "Lacak metrics progress project"),
                        ("/agoy.analytics.export", "Export data analytics (JSON, HTML, PDF)"),
                        ("/agoy.analytics.report", "Generate laporan analytics komprehensif"),
                    ]
                },
                "project": {
                    "title": "### 🗂️ Perintah Project Management",
                    "commands": [
                        ("/agoy.project.init", "Inisialisasi struktur project AGOY"),
                        ("/agoy.project.status", "Tampilkan ringkasan status project"),
                        ("/agoy.project.validate", "Validasi struktur project"),
                        ("/agoy.project.info", "Tampilkan informasi project"),
                    ]
                }
            }
        }
        
        # Get language-specific data (fallback to English)
        data = commands_data.get(lang, commands_data["en"])
        
        # Add Phase 3 header
        if lang == "id":
            content.extend([
                "### 🚀 Fitur Phase 3 (v3.0+)",
                "",
                "AGOY Agent v3.0 menambahkan fitur enterprise-grade untuk spec-driven development:",
                ""
            ])
        else:
            content.extend([
                "### 🚀 Phase 3 Features (v3.0+)",
                "",
                "AGOY Agent v3.0 adds enterprise-grade features for spec-driven development:",
                ""
            ])
        
        # Add each command category
        for category_key in ["constitutional", "change", "workflow", "quality", "analytics", "project"]:
            category = data.get(category_key, {})
            if category:
                content.append(category["title"])
                for cmd, desc in category["commands"]:
                    content.append(f"- `{cmd}` - {desc}")
                content.append("")
        
        return content

    def _copy_language_adapters(self, prog_langs: List[str], target: Path) -> Tuple[int, int]:
        """
        Copy language adapter files.

        Args:
            prog_langs: List of programming languages
            target: Target directory

        Returns:
            Tuple of (file_count, total_lines)
        """
        lang_dest = target / "agoy-agent" / "languages"
        lang_dest.mkdir(parents=True, exist_ok=True)

        file_count = 0
        total_lines = 0

        # Copy README if exists
        readme_source = self.languages_path / "README.md"
        if readme_source.exists():
            shutil.copy2(readme_source, lang_dest / "README.md")
            file_count += 1
            total_lines += len(readme_source.read_text().split("\n"))

        # Copy language files
        for pl in prog_langs:
            source_file = self.languages_path / f"{pl}.md"
            dest_file = lang_dest / f"{pl}.md"

            if source_file.exists():
                content = source_file.read_text()
                shutil.copy2(source_file, dest_file)
                file_count += 1
                total_lines += len(content.split("\n"))
            else:
                # Track missing files but don't fail
                pass

        return file_count, total_lines

    def _copy_templates(self, target: Path) -> int:
        """
        Copy template files.

        Args:
            target: Target directory

        Returns:
            Number of files copied
        """
        templates_dest = target / "agoy-agent" / "templates"
        file_count = 0

        if self.templates_path.exists() and any(self.templates_path.iterdir()):
            # Copy existing templates
            if templates_dest.exists():
                shutil.rmtree(templates_dest)
            shutil.copytree(self.templates_path, templates_dest)
            file_count = len(list(templates_dest.glob("*.md")))
        else:
            # Create default templates
            templates_dest.mkdir(parents=True, exist_ok=True)
            self._create_default_templates(templates_dest)
            file_count = 4

        return file_count

    def _copy_core_docs(self, target: Path) -> int:
        """
        Copy core documentation files.

        Args:
            target: Target directory

        Returns:
            Number of files copied
        """
        core_dest = target / "agoy-agent" / "core"

        if self.core_path.exists():
            if core_dest.exists():
                shutil.rmtree(core_dest)
            shutil.copytree(self.core_path, core_dest)
            return len(list(core_dest.glob("*.md")))

        return 0

    def _copy_examples(self, target: Path) -> int:
        """
        Copy example files if they exist.

        Args:
            target: Target directory

        Returns:
            Number of files copied
        """
        examples_dest = target / "agoy-agent" / "examples"

        if self.examples_path.exists():
            if examples_dest.exists():
                shutil.rmtree(examples_dest)
            shutil.copytree(self.examples_path, examples_dest)
            return len(list(examples_dest.rglob("*.*")))

        return 0

    def _create_default_templates(self, templates_dir: Path) -> None:
        """
        Create default template files as fallback.

        Args:
            templates_dir: Directory to create templates in
        """
        templates = {
            "code-analysis-report.md": """# 📊 Code Analysis Report

**Generated:** {{timestamp}}  
**Scope:** {{scope}}  
**Language:** {{language}}  
**Agent:** AGOY Agent v2.3.0

---

## Executive Summary

{{summary}}

**Overall Quality Score:** {{score}}/10

---

## 🟢 Strengths

### Code Organization
- {{strength_organization}}

### Code Quality
- {{strength_quality}}

### Best Practices Followed
- {{strength_practices}}

---

## 🟡 Areas for Improvement

### Code Structure
**Issue:** {{improvement_structure_issue}}  
**Impact:** {{improvement_structure_impact}}  
**Recommendation:** {{improvement_structure_recommendation}}

---

## 🔴 Critical Issues

### Issue 1: {{critical_issue_1_title}}
**Severity:** {{critical_issue_1_severity}}  
**Location:** {{critical_issue_1_location}}  
**Description:** {{critical_issue_1_description}}

**Recommended Fix:**
```{{language}}
{{critical_issue_1_fix_code}}
```

---

## 📊 Code Quality Metrics

| Metric | Score | Benchmark | Status |
|--------|-------|-----------|--------|
| Code Clarity | {{metric_clarity}}/10 | 7.0/10 | {{status_clarity}} |
| Maintainability | {{metric_maintainability}}/10 | 7.5/10 | {{status_maintainability}} |
| Test Coverage | {{metric_coverage}}% | 80% | {{status_coverage}} |

---

## 💡 Recommendations

### High Priority
1. {{recommendation_high_1}}

### Medium Priority
2. {{recommendation_medium_1}}

---

## ✅ Next Steps

- [ ] {{action_immediate_1}}
- [ ] {{action_shortterm_1}}

---

**Report Generated By:** AGOY Agent v2.3.0
""",
            "architecture-analysis-report.md": """# 🏗️ Architecture Analysis Report

**Generated:** {{timestamp}}  
**Scope:** {{scope}}  
**System:** {{system_name}}  
**Agent:** AGOY Agent v2.3.0

---

## Executive Summary

{{summary}}

**Overall Architecture Score:** {{score}}/10

---

## 🎯 System Overview

### Purpose
{{system_purpose}}

### Key Components
1. {{component_1}} - {{component_1_description}}
2. {{component_2}} - {{component_2_description}}

### Tech Stack
- **Backend:** {{tech_backend}}
- **Frontend:** {{tech_frontend}}
- **Database:** {{tech_database}}

---

## 🟢 Architectural Strengths

### 1. {{strength_1_title}}
{{strength_1_description}}

---

## 🟡 Areas for Improvement

### 1. {{improvement_1_title}}
{{improvement_1_description}}

---

## 📊 Architecture Metrics

| Component | Coupling | Cohesion | Stability | Status |
|-----------|----------|----------|-----------|--------|
| {{component}} | {{coupling}} | {{cohesion}} | {{stability}} | {{status}} |

---

## 💡 Recommendations

### High Priority
1. {{recommendation_high_1}}

---

## ✅ Next Steps

- [ ] {{action_1}}
- [ ] {{action_2}}

---

**Report Generated By:** AGOY Agent v2.3.0
""",
            "data-analysis-report.md": """# 📊 Data Analysis Report

**Generated:** {{timestamp}}  
**Scope:** {{scope}}  
**Database/API:** {{data_source_name}}  
**Agent:** AGOY Agent v2.3.0

---

## Executive Summary

{{summary}}

**Overall Data Quality Score:** {{score}}/10

---

## 🎯 Data Overview

### Data Sources
1. **{{source_1_name}}** - {{source_1_type}}
2. **{{source_2_name}}** - {{source_2_type}}

### Data Volume
- **Total Records:** {{total_records}}
- **Total Tables/Collections:** {{total_tables}}
- **Storage Size:** {{storage_size}}

---

## 🟢 Data Strengths

### 1. {{strength_1_title}}
{{strength_1_description}}

---

## 🟡 Data Quality Issues

### 1. {{issue_1_title}}
**Severity:** {{issue_1_severity}}  
**Problem:** {{issue_1_problem}}

**Recommended Fix:**
{{issue_1_solution}}

---

## 📊 Data Metrics

| Metric | Current | Target | Status |
|--------|---------|--------|--------|
| Completeness | {{metric_completeness}}% | 95% | {{status_completeness}} |
| Accuracy | {{metric_accuracy}}% | 98% | {{status_accuracy}} |

---

## 💡 Recommendations

### High Priority
1. {{recommendation_high_1}}

---

## ✅ Action Plan

- [ ] {{action_1}}
- [ ] {{action_2}}

---

**Report Generated By:** AGOY Agent v2.3.0
""",
            "spec-template.md": """# 📝 Feature Specification

**Feature:** {{feature_name}}  
**Created:** {{timestamp}}  
**Author:** {{author}}  
**Status:** {{status}}  
**Version:** {{version}}

---

## 📋 Overview

### Summary
{{summary}}

### Problem Statement
{{problem_statement}}

### Proposed Solution
{{proposed_solution}}

### Success Criteria
- {{success_criteria_1}}
- {{success_criteria_2}}

---

## 🎯 Objectives & Goals

### Business Objectives
1. {{business_objective_1}}
2. {{business_objective_2}}

### User Goals
1. {{user_goal_1}}
2. {{user_goal_2}}

---

## 🔍 Requirements

### Functional Requirements

#### FR1: {{fr_1_title}}
**Description:** {{fr_1_description}}  
**Priority:** {{fr_1_priority}}  
**Complexity:** {{fr_1_complexity}}

**Acceptance Criteria:**
- [ ] {{fr_1_ac_1}}
- [ ] {{fr_1_ac_2}}

**User Story:**
```
As a {{fr_1_user_role}},
I want to {{fr_1_user_want}},
So that {{fr_1_user_benefit}}.
```

---

### Non-Functional Requirements

#### NFR1: {{nfr_1_category}} - {{nfr_1_title}}
**Description:** {{nfr_1_description}}  
**Target Metric:** {{nfr_1_metric}}  
**Priority:** {{nfr_1_priority}}

**Acceptance Criteria:**
- [ ] {{nfr_1_ac_1}}
- [ ] {{nfr_1_ac_2}}

---

## 🏗️ Technical Design

### Architecture

**Key Components:**
1. {{component_1}} - {{component_1_description}}
2. {{component_2}} - {{component_2_description}}

### Technology Stack

| Layer | Technology | Justification |
|-------|------------|---------------|
| Frontend | {{tech_frontend}} | {{tech_frontend_justification}} |
| Backend | {{tech_backend}} | {{tech_backend_justification}} |
| Database | {{tech_database}} | {{tech_database_justification}} |

---

## 🧪 Testing Strategy

### Unit Tests

**Coverage Target:** {{unit_test_coverage}}%

**Key Test Cases:**
1. {{unit_test_1}}
2. {{unit_test_2}}

---

### Integration Tests

**Scenarios:**
1. {{integration_test_1}}
2. {{integration_test_2}}

---

## 📊 Acceptance Criteria

### Definition of Done

- [ ] {{dod_1}}
- [ ] {{dod_2}}
- [ ] {{dod_3}}

---

## 📅 Implementation Plan

### Phase 1: {{phase_1_name}} ({{phase_1_duration}})

**Tasks:**
- [ ] {{phase_1_task_1}}
- [ ] {{phase_1_task_2}}

**Deliverables:**
- {{phase_1_deliverable_1}}

---

## ⚠️ Risks & Mitigation

### Risk 1: {{risk_1_title}}
**Probability:** {{risk_1_probability}}  
**Impact:** {{risk_1_impact}}  
**Mitigation:** {{risk_1_mitigation}}

---

**Spec Created By:** AGOY Agent v2.3.0  
**Last Updated:** {{last_updated}}
""",
        }

        for filename, content in templates.items():
            (templates_dir / filename).write_text(content, encoding="utf-8")

    def _generate_bundle_readme(self, output_lang: str, prog_langs: List[str]) -> str:
        """
        Generate README for the bundle.

        Args:
            output_lang: Output language code
            prog_langs: List of programming languages

        Returns:
            README content
        """
        return f"""# AGOY Agent Bundle

This bundle contains:

- **AGENTS.md** - Main configuration file (read by all AI tools)
- **core/** - Command system, protocols, methodology
- **templates/** - Report format templates
- **languages/** - Language-specific guides with examples
- **examples/** - Usage examples (if available)

## Configuration

- **Output Language**: {output_lang.upper()}
- **Programming Languages**: {', '.join(prog_langs)}

## How to Use

1. AI tools will automatically read `AGENTS.md`
2. For detailed code examples: see `languages/*.md`
3. For report formats: see `templates/*.md`
4. For system docs: see `core/*.md`
5. Use commands like: `/agoy.analisis.code --files="src/**"`

## Note

i18n (internationalization) files are NOT included in this bundle.
They are used internally by AGOY Agent for response templates.
Response language is controlled via `--ui-lang` parameter.

Generated with AGOY CLI v{self.VERSION}
"""

    def _load_templates_json(self) -> Dict:
        """
        Load i18n templates JSON file.

        Returns:
            Template dictionary or empty dict on error
        """
        templates_file = self.i18n_path / "agents_templates.json"
        try:
            if templates_file.exists():
                with open(templates_file, "r", encoding="utf-8") as f:
                    return json.load(f)
        except Exception:
            pass
        return {}

    def _write_file(self, path: Path, content: str) -> None:
        """
        Write file with error handling.

        Args:
            path: Target file path
            content: File content

        Raises:
            GenerationError: If write fails
        """
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        except Exception as e:
            raise GenerationError(f"Failed to write {path}: {e}") from e


def get_acknowledgment(lang: str) -> str:
    """
    Get acknowledgment phrase for language.

    Args:
        lang: Language code (id, en, es, ja)

    Returns:
        Acknowledgment phrase
    """
    ack_map = {
        "id": "Siap, Bos!",
        "en": "Acknowledged.",
        "es": "¡Entendido!",
        "ja": "了解しました！",
    }
    return ack_map.get(lang, "Acknowledged.")
