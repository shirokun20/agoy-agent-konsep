"""
Constitution Validator

Advanced validation for constitutional compliance checking.
"""

from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from agoy.constitution.models import (
    ComplianceLevel,
    Constitution,
    ConstitutionPrinciple,
)


class ViolationType(str, Enum):
    """Types of constitution violations"""

    STRUCTURAL = "structural"
    SEMANTIC = "semantic"
    COMPLETENESS = "completeness"
    CONSISTENCY = "consistency"


@dataclass
class Violation:
    """A constitution violation"""

    violation_type: ViolationType
    severity: ComplianceLevel
    principle_id: Optional[str]
    message: str
    location: Optional[str] = None
    suggestion: Optional[str] = None
    auto_fixable: bool = False


@dataclass
class ValidationResult:
    """Result of constitution validation"""

    is_valid: bool
    violations: List[Violation]
    warnings: List[str]
    suggestions: List[str]

    @property
    def has_blocking_violations(self) -> bool:
        """Check if there are any mandatory violations"""
        return any(v.severity == ComplianceLevel.MANDATORY for v in self.violations)

    def get_violations_by_type(self, violation_type: ViolationType) -> List[Violation]:
        """Get violations of specific type"""
        return [v for v in self.violations if v.violation_type == violation_type]

    def get_violations_by_principle(self, principle_id: str) -> List[Violation]:
        """Get violations related to specific principle"""
        return [v for v in self.violations if v.principle_id == principle_id]


class ConstitutionValidator:
    """
    Validator for constitutional compliance.

    Performs structural, semantic, and consistency checks on constitutions
    and validates compliance with constitutional principles.
    """

    def __init__(self, constitution: Constitution) -> None:
        """
        Initialize validator.

        Args:
            constitution: Constitution to validate
        """
        self.constitution = constitution
        self.violations: List[Violation] = []
        self.warnings: List[str] = []
        self.suggestions: List[str] = []

    def validate(self) -> ValidationResult:
        """
        Perform comprehensive constitution validation.

        Returns:
            ValidationResult with all findings
        """
        self.violations = []
        self.warnings = []
        self.suggestions = []

        # Run all validation checks
        self._validate_structure()
        self._validate_completeness()
        self._validate_consistency()
        self._validate_principles()
        self._validate_quality_gates()
        self._validate_compliance_rules()

        return ValidationResult(
            is_valid=len(self.violations) == 0,
            violations=self.violations,
            warnings=self.warnings,
            suggestions=self.suggestions,
        )

    def validate_project_compliance(self, project_path: Path) -> ValidationResult:
        """
        Validate project compliance with constitution.

        Args:
            project_path: Path to project root

        Returns:
            ValidationResult with compliance findings
        """
        self.violations = []
        self.warnings = []
        self.suggestions = []

        # Check project structure
        self._check_required_directories(project_path)
        self._check_spec_compliance(project_path)
        self._check_documentation_compliance(project_path)

        return ValidationResult(
            is_valid=not any(
                v.severity == ComplianceLevel.MANDATORY for v in self.violations
            ),
            violations=self.violations,
            warnings=self.warnings,
            suggestions=self.suggestions,
        )

    def _validate_structure(self) -> None:
        """Validate constitutional structure"""
        # Check project name
        if not self.constitution.project_name.strip():
            self.violations.append(
                Violation(
                    violation_type=ViolationType.STRUCTURAL,
                    severity=ComplianceLevel.MANDATORY,
                    principle_id=None,
                    message="Project name cannot be empty",
                    suggestion="Provide a meaningful project name",
                )
            )

        # Check version format
        version_parts = self.constitution.version.split(".")
        if len(version_parts) not in [2, 3]:
            self.warnings.append(
                f"Version '{self.constitution.version}' doesn't follow semantic versioning"
            )

    def _validate_completeness(self) -> None:
        """Validate constitution completeness"""
        # Check minimum principles
        if len(self.constitution.principles) < 3:
            self.violations.append(
                Violation(
                    violation_type=ViolationType.COMPLETENESS,
                    severity=ComplianceLevel.RECOMMENDED,
                    principle_id=None,
                    message=f"Only {len(self.constitution.principles)} principles defined (recommended: at least 3)",
                    suggestion="Add more principles to cover key aspects of development",
                )
            )

        # Check mandatory principles exist
        mandatory_count = len(self.constitution.get_mandatory_principles())
        if mandatory_count == 0:
            self.violations.append(
                Violation(
                    violation_type=ViolationType.COMPLETENESS,
                    severity=ComplianceLevel.RECOMMENDED,
                    principle_id=None,
                    message="No mandatory principles defined",
                    suggestion="Mark critical principles as mandatory",
                )
            )

        # Check quality gates coverage
        if len(self.constitution.quality_gates) == 0:
            self.warnings.append("No quality gates defined")
            self.suggestions.append("Add quality gates to ensure consistent quality")

    def _validate_consistency(self) -> None:
        """Validate internal consistency"""
        # Check principle IDs are referenced in compliance rules
        principle_ids = {p.id for p in self.constitution.principles}
        rule_principle_ids = set()
        for rule in self.constitution.compliance_rules:
            rule_principle_ids.update(rule.principle_ids)

        # Warn about principles without compliance rules
        unreferenced = principle_ids - rule_principle_ids
        if unreferenced:
            self.warnings.append(
                f"Principles without compliance rules: {', '.join(unreferenced)}"
            )
            self.suggestions.append(
                "Consider adding compliance rules for automated checking"
            )

        # Check for orphaned compliance rules
        orphaned = rule_principle_ids - principle_ids
        if orphaned:
            self.violations.append(
                Violation(
                    violation_type=ViolationType.CONSISTENCY,
                    severity=ComplianceLevel.MANDATORY,
                    principle_id=None,
                    message=f"Compliance rules reference non-existent principles: {', '.join(orphaned)}",
                    suggestion="Remove invalid principle references or add missing principles",
                )
            )

    def _validate_principles(self) -> None:
        """Validate individual principles"""
        for principle in self.constitution.principles:
            # Check description length
            if len(principle.description) < 50:
                self.violations.append(
                    Violation(
                        violation_type=ViolationType.COMPLETENESS,
                        severity=ComplianceLevel.OPTIONAL,
                        principle_id=principle.id,
                        message=f"Principle '{principle.id}' has short description ({len(principle.description)} chars)",
                        suggestion="Provide more detailed description (recommended: 50+ characters)",
                    )
                )

            # Check for rationale
            if not principle.rationale:
                self.warnings.append(
                    f"Principle '{principle.id}' lacks rationale"
                )
                self.suggestions.append(
                    f"Add rationale to explain why principle '{principle.title}' exists"
                )

            # Check for examples
            if len(principle.examples) == 0:
                self.suggestions.append(
                    f"Add examples to principle '{principle.id}' for clarity"
                )

    def _validate_quality_gates(self) -> None:
        """Validate quality gates"""
        # Check for duplicate gate names per phase
        phase_gates: Dict[str, List[str]] = {}
        for gate in self.constitution.quality_gates:
            if gate.phase not in phase_gates:
                phase_gates[gate.phase] = []
            if gate.name in phase_gates[gate.phase]:
                self.violations.append(
                    Violation(
                        violation_type=ViolationType.CONSISTENCY,
                        severity=ComplianceLevel.MANDATORY,
                        principle_id=None,
                        message=f"Duplicate gate name '{gate.name}' in phase '{gate.phase}'",
                        suggestion="Use unique gate names within each phase",
                    )
                )
            phase_gates[gate.phase].append(gate.name)

        # Check for empty criteria
        for gate in self.constitution.quality_gates:
            if len(gate.criteria) == 0:
                self.violations.append(
                    Violation(
                        violation_type=ViolationType.COMPLETENESS,
                        severity=ComplianceLevel.RECOMMENDED,
                        principle_id=None,
                        message=f"Quality gate '{gate.name}' has no criteria",
                        location=f"phase: {gate.phase}",
                        suggestion="Add pass/fail criteria for the quality gate",
                    )
                )

    def _validate_compliance_rules(self) -> None:
        """Validate compliance rules"""
        # Check for duplicate rule IDs
        rule_ids = [r.rule_id for r in self.constitution.compliance_rules]
        duplicates = [rid for rid in rule_ids if rule_ids.count(rid) > 1]
        if duplicates:
            self.violations.append(
                Violation(
                    violation_type=ViolationType.CONSISTENCY,
                    severity=ComplianceLevel.MANDATORY,
                    principle_id=None,
                    message=f"Duplicate compliance rule IDs: {', '.join(set(duplicates))}",
                    suggestion="Use unique IDs for each compliance rule",
                )
            )

    def _check_required_directories(self, project_path: Path) -> None:
        """Check for required project directories"""
        required_dirs = ["agoy-specs", "agoy-changes"]
        for dir_name in required_dirs:
            dir_path = project_path / dir_name
            if not dir_path.exists():
                self.warnings.append(
                    f"Recommended directory '{dir_name}' not found in project"
                )
                self.suggestions.append(
                    f"Create '{dir_name}' directory for better project organization"
                )

    def _check_spec_compliance(self, project_path: Path) -> None:
        """Check specification compliance"""
        specs_dir = project_path / "agoy-specs"
        if not specs_dir.exists():
            return

        # Check for spec-first principle
        spec_first = self.constitution.get_principle("spec-first")
        if spec_first and spec_first.compliance_level == ComplianceLevel.MANDATORY:
            # Count spec files
            spec_files = list(specs_dir.rglob("*.md"))
            if len(spec_files) == 0:
                self.violations.append(
                    Violation(
                        violation_type=ViolationType.SEMANTIC,
                        severity=ComplianceLevel.MANDATORY,
                        principle_id="spec-first",
                        message="No specification files found despite spec-first principle",
                        location=str(specs_dir),
                        suggestion="Create specification files in agoy-specs/",
                    )
                )

    def _check_documentation_compliance(self, project_path: Path) -> None:
        """Check documentation compliance"""
        # Check for README
        readme_path = project_path / "README.md"
        if not readme_path.exists():
            self.warnings.append("No README.md found in project root")
            self.suggestions.append("Create README.md with project overview")

        # Check for AGENTS.md
        agents_path = project_path / "AGENTS.md"
        if not agents_path.exists():
            self.warnings.append("No AGENTS.md found (AI tool configuration)")
            self.suggestions.append("Generate AGENTS.md for AI tool compatibility")
