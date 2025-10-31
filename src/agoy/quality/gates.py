"""
Automated Quality Gates System

Provides phase-based quality gates to ensure standards are met before progression:
- Constitution phase gates
- Specification phase gates
- Planning phase gates
- Implementation phase gates
- Validation phase gates
"""

from enum import Enum
from typing import List, Dict, Any, Optional
from pathlib import Path
from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict

from agoy.workflow.models import WorkflowPhase
from agoy.quality.validation import ValidationSystem, ValidationResult


class GateStatus(str, Enum):
    """Quality gate status"""

    PASSED = "passed"
    FAILED = "failed"
    WARNING = "warning"
    SKIPPED = "skipped"
    PENDING = "pending"


class QualityGateResult(BaseModel):
    """Result of a quality gate check"""

    model_config = ConfigDict(use_enum_values=True)

    gate_name: str
    phase: WorkflowPhase
    status: GateStatus
    message: str
    checks_passed: int = 0
    checks_failed: int = 0
    checks_total: int = 0
    timestamp: datetime = Field(default_factory=datetime.now)
    details: List[str] = Field(default_factory=list)
    recommendations: List[str] = Field(default_factory=list)

    @property
    def success_rate(self) -> float:
        """Calculate success rate"""
        if self.checks_total == 0:
            return 0.0
        return (self.checks_passed / self.checks_total) * 100

    @property
    def is_passed(self) -> bool:
        """Check if gate passed"""
        return self.status == GateStatus.PASSED

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "gate_name": self.gate_name,
            "phase": self.phase,
            "status": self.status,
            "message": self.message,
            "checks_passed": self.checks_passed,
            "checks_failed": self.checks_failed,
            "checks_total": self.checks_total,
            "success_rate": self.success_rate,
            "timestamp": self.timestamp.isoformat(),
            "details": self.details,
            "recommendations": self.recommendations,
        }


class QualityGate:
    """Base quality gate"""

    def __init__(self, name: str, phase: WorkflowPhase, project_path: Path):
        """
        Initialize quality gate

        Args:
            name: Gate name
            phase: Workflow phase
            project_path: Path to project root
        """
        self.name = name
        self.phase = phase
        self.project_path = project_path
        self.validation_system = ValidationSystem(project_path)

    def check(self) -> QualityGateResult:
        """
        Execute quality gate checks

        Returns:
            Quality gate result
        """
        raise NotImplementedError("Subclasses must implement check()")


class ConstitutionPhaseGate(QualityGate):
    """Quality gate for constitution phase"""

    def __init__(self, project_path: Path):
        super().__init__("Constitution Completeness", WorkflowPhase.CONSTITUTION, project_path)

    def check(self) -> QualityGateResult:
        """Check constitution phase requirements"""
        details = []
        recommendations = []
        checks_passed = 0
        checks_failed = 0
        checks_total = 5

        constitution_file = self.project_path / "agoy-constitution.md"

        # Check 1: Constitution file exists
        if constitution_file.exists():
            details.append("✓ Constitution file exists")
            checks_passed += 1
        else:
            details.append("✗ Constitution file missing")
            recommendations.append("Create constitution file with /agoy.constitution.create")
            checks_failed += 1

        # Check 2: Principles defined
        if constitution_file.exists():
            content = constitution_file.read_text()
            if "## Core Principles" in content and len(content) > 500:
                details.append("✓ Core principles defined")
                checks_passed += 1
            else:
                details.append("✗ Core principles incomplete")
                recommendations.append("Define at least 3 core principles")
                checks_failed += 1
        else:
            checks_failed += 1

        # Check 3: Governance model specified
        if constitution_file.exists():
            content = constitution_file.read_text()
            if "Governance" in content:
                details.append("✓ Governance model specified")
                checks_passed += 1
            else:
                details.append("✗ Governance model not specified")
                recommendations.append("Specify governance model (democratic/benevolent/committee)")
                checks_failed += 1
        else:
            checks_failed += 1

        # Check 4: Compliance rules set
        if constitution_file.exists():
            content = constitution_file.read_text()
            if "Compliance" in content or "Standards" in content:
                details.append("✓ Compliance rules set")
                checks_passed += 1
            else:
                details.append("✗ Compliance rules missing")
                recommendations.append("Define compliance and quality standards")
                checks_failed += 1
        else:
            checks_failed += 1

        # Check 5: Document length adequate
        if constitution_file.exists():
            content = constitution_file.read_text()
            if len(content) >= 1000:
                details.append(f"✓ Constitution is comprehensive ({len(content)} chars)")
                checks_passed += 1
            else:
                details.append(f"✗ Constitution too brief ({len(content)} chars)")
                recommendations.append("Expand constitution to at least 1000 characters")
                checks_failed += 1
        else:
            checks_failed += 1

        # Determine status
        if checks_failed == 0:
            status = GateStatus.PASSED
            message = "Constitution phase requirements met"
        elif checks_passed >= 3:
            status = GateStatus.WARNING
            message = "Constitution phase partially complete"
        else:
            status = GateStatus.FAILED
            message = "Constitution phase requirements not met"

        return QualityGateResult(
            gate_name=self.name,
            phase=self.phase,
            status=status,
            message=message,
            checks_passed=checks_passed,
            checks_failed=checks_failed,
            checks_total=checks_total,
            details=details,
            recommendations=recommendations,
        )


class SpecificationPhaseGate(QualityGate):
    """Quality gate for specification phase"""

    def __init__(self, project_path: Path):
        super().__init__("Specification Quality", WorkflowPhase.SPECIFICATION, project_path)

    def check(self) -> QualityGateResult:
        """Check specification phase requirements"""
        details = []
        recommendations = []
        checks_passed = 0
        checks_failed = 0
        checks_total = 4

        specs_dir = self.project_path / "agoy-specs"

        # Check 1: Specifications directory exists
        if specs_dir.exists():
            details.append("✓ Specifications directory exists")
            checks_passed += 1
        else:
            details.append("✗ Specifications directory missing")
            recommendations.append("Create specifications with /agoy.spec.create")
            checks_failed += 1

        # Check 2: At least one specification exists
        if specs_dir.exists():
            spec_files = list(specs_dir.rglob("*.json"))
            if len(spec_files) > 0:
                details.append(f"✓ Found {len(spec_files)} specifications")
                checks_passed += 1
            else:
                details.append("✗ No specifications found")
                recommendations.append("Create at least one feature specification")
                checks_failed += 1
        else:
            checks_failed += 1

        # Check 3: Requirements completeness
        if specs_dir.exists():
            spec_files = list(specs_dir.rglob("*.json"))
            if len(spec_files) > 0:
                # Check if specs have requirements
                import json

                has_requirements = False
                for spec_file in spec_files:
                    try:
                        spec_data = json.loads(spec_file.read_text())
                        if spec_data.get("requirements") and len(spec_data["requirements"]) > 0:
                            has_requirements = True
                            break
                    except Exception:
                        pass

                if has_requirements:
                    details.append("✓ Specifications have requirements defined")
                    checks_passed += 1
                else:
                    details.append("✗ Specifications lack requirements")
                    recommendations.append("Add detailed requirements to specifications")
                    checks_failed += 1
            else:
                checks_failed += 1
        else:
            checks_failed += 1

        # Check 4: Constitutional compliance
        validation_results = self.validation_system.validate_all()
        constitutional_errors = [
            r for r in validation_results.get("constitutional", []) if r.is_error
        ]
        if len(constitutional_errors) == 0:
            details.append("✓ Specifications comply with constitution")
            checks_passed += 1
        else:
            details.append(f"✗ Found {len(constitutional_errors)} constitutional violations")
            recommendations.append("Fix constitutional compliance issues")
            checks_failed += 1

        # Determine status
        if checks_failed == 0:
            status = GateStatus.PASSED
            message = "Specification phase requirements met"
        elif checks_passed >= 2:
            status = GateStatus.WARNING
            message = "Specification phase partially complete"
        else:
            status = GateStatus.FAILED
            message = "Specification phase requirements not met"

        return QualityGateResult(
            gate_name=self.name,
            phase=self.phase,
            status=status,
            message=message,
            checks_passed=checks_passed,
            checks_failed=checks_failed,
            checks_total=checks_total,
            details=details,
            recommendations=recommendations,
        )


class PlanningPhaseGate(QualityGate):
    """Quality gate for planning phase"""

    def __init__(self, project_path: Path):
        super().__init__("Planning Completeness", WorkflowPhase.PLANNING, project_path)

    def check(self) -> QualityGateResult:
        """Check planning phase requirements"""
        details = []
        recommendations = []
        checks_passed = 0
        checks_failed = 0
        checks_total = 3

        changes_dir = self.project_path / "agoy-changes"

        # Check 1: Changes directory exists
        if changes_dir.exists():
            details.append("✓ Changes directory exists")
            checks_passed += 1
        else:
            details.append("✗ Changes directory missing")
            recommendations.append("Create change proposals with /agoy.change.propose")
            checks_failed += 1

        # Check 2: Implementation plans exist
        if changes_dir.exists():
            plan_files = list(changes_dir.rglob("**/tasks.md"))
            if len(plan_files) > 0:
                details.append(f"✓ Found {len(plan_files)} implementation plans")
                checks_passed += 1
            else:
                details.append("✗ No implementation plans found")
                recommendations.append("Create implementation plans for changes")
                checks_failed += 1
        else:
            checks_failed += 1

        # Check 3: Technical design complete
        if changes_dir.exists():
            design_files = list(changes_dir.rglob("**/design.md"))
            if len(design_files) > 0:
                details.append(f"✓ Found {len(design_files)} design documents")
                checks_passed += 1
            else:
                details.append("✗ No design documents found")
                recommendations.append("Create technical design documents")
                checks_failed += 1
        else:
            checks_failed += 1

        # Determine status
        if checks_failed == 0:
            status = GateStatus.PASSED
            message = "Planning phase requirements met"
        elif checks_passed >= 2:
            status = GateStatus.WARNING
            message = "Planning phase partially complete"
        else:
            status = GateStatus.FAILED
            message = "Planning phase requirements not met"

        return QualityGateResult(
            gate_name=self.name,
            phase=self.phase,
            status=status,
            message=message,
            checks_passed=checks_passed,
            checks_failed=checks_failed,
            checks_total=checks_total,
            details=details,
            recommendations=recommendations,
        )


class ImplementationPhaseGate(QualityGate):
    """Quality gate for implementation phase"""

    def __init__(self, project_path: Path):
        super().__init__("Implementation Quality", WorkflowPhase.IMPLEMENTATION, project_path)

    def check(self) -> QualityGateResult:
        """Check implementation phase requirements"""
        details = []
        recommendations = []
        checks_passed = 0
        checks_failed = 0
        checks_total = 3

        # Check 1: Code quality standards
        # This is a simplified check - in real implementation would use linters, etc.
        src_dir = self.project_path / "src"
        if src_dir.exists():
            py_files = list(src_dir.rglob("*.py"))
            if len(py_files) > 0:
                details.append(f"✓ Found {len(py_files)} Python files")
                checks_passed += 1
            else:
                details.append("✗ No Python files found")
                recommendations.append("Implement the planned features")
                checks_failed += 1
        else:
            details.append("✗ Source directory missing")
            recommendations.append("Create src/ directory and implement code")
            checks_failed += 1

        # Check 2: Test coverage
        tests_dir = self.project_path / "tests"
        if tests_dir.exists():
            test_files = list(tests_dir.rglob("test_*.py"))
            if len(test_files) > 0:
                details.append(f"✓ Found {len(test_files)} test files")
                checks_passed += 1
            else:
                details.append("✗ No test files found")
                recommendations.append("Write tests for implemented features")
                checks_failed += 1
        else:
            details.append("✗ Tests directory missing")
            recommendations.append("Create tests/ directory and write tests")
            checks_failed += 1

        # Check 3: Documentation updated
        docs_dir = self.project_path / "docs"
        readme_file = self.project_path / "README.md"
        if docs_dir.exists() or readme_file.exists():
            details.append("✓ Documentation exists")
            checks_passed += 1
        else:
            details.append("✗ Documentation missing")
            recommendations.append("Update documentation for new features")
            checks_failed += 1

        # Determine status
        if checks_failed == 0:
            status = GateStatus.PASSED
            message = "Implementation phase requirements met"
        elif checks_passed >= 2:
            status = GateStatus.WARNING
            message = "Implementation phase partially complete"
        else:
            status = GateStatus.FAILED
            message = "Implementation phase requirements not met"

        return QualityGateResult(
            gate_name=self.name,
            phase=self.phase,
            status=status,
            message=message,
            checks_passed=checks_passed,
            checks_failed=checks_failed,
            checks_total=checks_total,
            details=details,
            recommendations=recommendations,
        )


class ValidationPhaseGate(QualityGate):
    """Quality gate for validation phase"""

    def __init__(self, project_path: Path):
        super().__init__("Validation Completeness", WorkflowPhase.VALIDATION, project_path)

    def check(self) -> QualityGateResult:
        """Check validation phase requirements"""
        details = []
        recommendations = []
        checks_passed = 0
        checks_failed = 0
        checks_total = 3

        # Check 1: System validation passed
        validation_results = self.validation_system.validate_all()
        error_count = self.validation_system.get_error_count(validation_results)
        if error_count == 0:
            details.append("✓ System validation passed")
            checks_passed += 1
        else:
            details.append(f"✗ Found {error_count} validation errors")
            recommendations.append("Fix all validation errors")
            checks_failed += 1

        # Check 2: Spec-to-implementation verification
        specs_dir = self.project_path / "agoy-specs"
        src_dir = self.project_path / "src"
        if specs_dir.exists() and src_dir.exists():
            details.append("✓ Both specs and implementation exist")
            checks_passed += 1
        else:
            details.append("✗ Missing specs or implementation")
            recommendations.append("Ensure specifications match implementation")
            checks_failed += 1

        # Check 3: Constitutional compliance verified
        constitutional_errors = [
            r for r in validation_results.get("constitutional", []) if r.is_error
        ]
        if len(constitutional_errors) == 0:
            details.append("✓ Constitutional compliance verified")
            checks_passed += 1
        else:
            details.append(f"✗ Found {len(constitutional_errors)} compliance issues")
            recommendations.append("Fix constitutional compliance violations")
            checks_failed += 1

        # Determine status
        if checks_failed == 0:
            status = GateStatus.PASSED
            message = "Validation phase requirements met"
        elif checks_passed >= 2:
            status = GateStatus.WARNING
            message = "Validation phase partially complete"
        else:
            status = GateStatus.FAILED
            message = "Validation phase requirements not met"

        return QualityGateResult(
            gate_name=self.name,
            phase=self.phase,
            status=status,
            message=message,
            checks_passed=checks_passed,
            checks_failed=checks_failed,
            checks_total=checks_total,
            details=details,
            recommendations=recommendations,
        )


class QualityGateSystem:
    """Automated quality gate system"""

    def __init__(self, project_path: Path):
        """
        Initialize quality gate system

        Args:
            project_path: Path to project root
        """
        self.project_path = project_path
        self.gates: Dict[WorkflowPhase, QualityGate] = {
            WorkflowPhase.CONSTITUTION: ConstitutionPhaseGate(project_path),
            WorkflowPhase.SPECIFICATION: SpecificationPhaseGate(project_path),
            WorkflowPhase.PLANNING: PlanningPhaseGate(project_path),
            WorkflowPhase.IMPLEMENTATION: ImplementationPhaseGate(project_path),
            WorkflowPhase.VALIDATION: ValidationPhaseGate(project_path),
        }

    def check_gate(self, phase: WorkflowPhase) -> QualityGateResult:
        """
        Check quality gate for a specific phase

        Args:
            phase: Workflow phase

        Returns:
            Quality gate result
        """
        gate = self.gates.get(phase)
        if gate is None:
            return QualityGateResult(
                gate_name=f"{phase.value} Gate",
                phase=phase,
                status=GateStatus.SKIPPED,
                message=f"No quality gate defined for {phase.value} phase",
                checks_total=0,
            )

        return gate.check()

    def check_all_gates(self) -> Dict[WorkflowPhase, QualityGateResult]:
        """
        Check all quality gates

        Returns:
            Dictionary of results by phase
        """
        results = {}
        for phase, gate in self.gates.items():
            results[phase] = gate.check()
        return results

    def can_proceed(self, phase: WorkflowPhase) -> bool:
        """
        Check if can proceed from current phase

        Args:
            phase: Current workflow phase

        Returns:
            True if quality gate passed
        """
        result = self.check_gate(phase)
        return result.is_passed or result.status == GateStatus.WARNING

    def generate_report(self, results: Dict[WorkflowPhase, QualityGateResult]) -> str:
        """
        Generate quality gates report

        Args:
            results: Gate results by phase

        Returns:
            Formatted report string
        """
        lines = []
        lines.append("=" * 70)
        lines.append("QUALITY GATES REPORT")
        lines.append("=" * 70)
        lines.append("")

        for phase, result in results.items():
            status_symbol = {
                GateStatus.PASSED: "✅",
                GateStatus.WARNING: "⚠️",
                GateStatus.FAILED: "❌",
                GateStatus.SKIPPED: "⏭️",
                GateStatus.PENDING: "⏳",
            }[result.status]

            lines.append(f"{status_symbol} {result.gate_name} ({phase.value})")
            lines.append(f"   Status: {result.status.upper()}")
            lines.append(f"   Success Rate: {result.success_rate:.1f}%")
            lines.append(f"   Checks: {result.checks_passed}/{result.checks_total} passed")
            lines.append("")

            if result.details:
                lines.append("   Details:")
                for detail in result.details:
                    lines.append(f"     {detail}")
                lines.append("")

            if result.recommendations:
                lines.append("   Recommendations:")
                for rec in result.recommendations:
                    lines.append(f"     • {rec}")
                lines.append("")

        lines.append("=" * 70)
        return "\n".join(lines)
