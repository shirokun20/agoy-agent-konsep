"""
Specification validation system.

This module provides comprehensive validation for specifications including
completeness checks, consistency validation, constitutional compliance,
and requirement traceability.
"""

from typing import Dict, List, Optional, Set

from pydantic import BaseModel, ConfigDict, Field

from .models import (
    Requirement,
    RequirementPriority,
    Specification,
    SpecificationStatus,
    SpecificationType,
)


class ValidationIssue(BaseModel):
    """
    A validation issue found during specification validation.

    Attributes:
        severity: Issue severity (error, warning, info)
        category: Issue category (completeness, consistency, quality, constitutional)
        message: Human-readable issue description
        field: Field or location where issue was found
        suggestion: Suggested fix for the issue
    """

    model_config = ConfigDict(use_enum_values=True)

    severity: str = Field(..., description="Severity level")
    category: str = Field(..., description="Issue category")
    message: str = Field(..., description="Issue description")
    field: Optional[str] = Field(None, description="Affected field")
    suggestion: Optional[str] = Field(None, description="Suggested fix")


class ValidationReport(BaseModel):
    """
    Validation report containing all issues found.

    Attributes:
        specification_id: ID of validated specification
        is_valid: Whether specification passed validation
        errors: List of error-level issues (block approval)
        warnings: List of warning-level issues (review recommended)
        info: List of informational issues (suggestions)
        summary: Validation summary statistics
    """

    model_config = ConfigDict(use_enum_values=True)

    specification_id: str
    is_valid: bool
    errors: List[ValidationIssue] = Field(default_factory=list)
    warnings: List[ValidationIssue] = Field(default_factory=list)
    info: List[ValidationIssue] = Field(default_factory=list)
    summary: Dict[str, int] = Field(default_factory=dict)

    @property
    def total_issues(self) -> int:
        """Total number of validation issues."""
        return len(self.errors) + len(self.warnings) + len(self.info)

    @property
    def has_errors(self) -> bool:
        """Check if report has error-level issues."""
        return len(self.errors) > 0

    def to_markdown(self) -> str:
        """
        Convert validation report to markdown format.

        Returns:
            Markdown formatted report
        """
        lines = [
            f"# Validation Report: {self.specification_id}",
            "",
            f"**Status:** {'✅ VALID' if self.is_valid else '❌ INVALID'}",
            f"**Errors:** {len(self.errors)}",
            f"**Warnings:** {len(self.warnings)}",
            f"**Info:** {len(self.info)}",
            "",
        ]

        if self.errors:
            lines.extend(["## ❌ Errors", ""])
            for i, issue in enumerate(self.errors, 1):
                lines.append(f"{i}. **{issue.category}**: {issue.message}")
                if issue.field:
                    lines.append(f"   - Field: `{issue.field}`")
                if issue.suggestion:
                    lines.append(f"   - Suggestion: {issue.suggestion}")
                lines.append("")

        if self.warnings:
            lines.extend(["## ⚠️ Warnings", ""])
            for i, issue in enumerate(self.warnings, 1):
                lines.append(f"{i}. **{issue.category}**: {issue.message}")
                if issue.field:
                    lines.append(f"   - Field: `{issue.field}`")
                if issue.suggestion:
                    lines.append(f"   - Suggestion: {issue.suggestion}")
                lines.append("")

        if self.info:
            lines.extend(["## ℹ️ Information", ""])
            for i, issue in enumerate(self.info, 1):
                lines.append(f"{i}. **{issue.category}**: {issue.message}")
                if issue.suggestion:
                    lines.append(f"   - Suggestion: {issue.suggestion}")
                lines.append("")

        return "\n".join(lines)


class SpecificationValidator:
    """
    Comprehensive specification validator.

    Validates specifications for completeness, consistency, quality,
    and constitutional compliance.
    """

    def __init__(
        self,
        min_requirements: int = 1,
        min_acceptance_criteria: int = 1,
        min_word_count: int = 100,
        require_design_for_architecture: bool = True,
        constitutional_compliance: bool = False,
    ):
        """
        Initialize validator with configuration.

        Args:
            min_requirements: Minimum number of requirements
            min_acceptance_criteria: Minimum acceptance criteria per requirement
            min_word_count: Minimum total word count
            require_design_for_architecture: Require design doc for architecture specs
            constitutional_compliance: Enable constitutional compliance checking
        """
        self.min_requirements = min_requirements
        self.min_acceptance_criteria = min_acceptance_criteria
        self.min_word_count = min_word_count
        self.require_design_for_architecture = require_design_for_architecture
        self.constitutional_compliance = constitutional_compliance

    def validate(self, spec: Specification) -> ValidationReport:
        """
        Validate a specification.

        Args:
            spec: Specification to validate

        Returns:
            Validation report with all issues found
        """
        errors: List[ValidationIssue] = []
        warnings: List[ValidationIssue] = []
        info: List[ValidationIssue] = []

        # Run all validation checks
        errors.extend(self._validate_completeness(spec))
        errors.extend(self._validate_consistency(spec))
        warnings.extend(self._validate_quality(spec))
        warnings.extend(self._validate_traceability(spec))
        info.extend(self._validate_best_practices(spec))

        # Check constitutional compliance if enabled
        if self.constitutional_compliance:
            warnings.extend(self._validate_constitutional_compliance(spec))

        # Create summary
        summary = {
            "total_requirements": len(spec.requirements),
            "critical_requirements": len(spec.critical_requirements),
            "requirements_with_ac": sum(
                1 for r in spec.requirements if r.has_acceptance_criteria
            ),
            "coverage_percent": int(spec.requirements_coverage),
            "word_count": spec.total_word_count,
            "sections": len(spec.sections),
        }

        return ValidationReport(
            specification_id=spec.id,
            is_valid=len(errors) == 0,
            errors=errors,
            warnings=warnings,
            info=info,
            summary=summary,
        )

    def _validate_completeness(self, spec: Specification) -> List[ValidationIssue]:
        """Validate specification completeness."""
        issues = []

        # Check minimum requirements
        if len(spec.requirements) < self.min_requirements:
            issues.append(
                ValidationIssue(
                    severity="error",
                    category="completeness",
                    message=f"Specification has {len(spec.requirements)} requirements but minimum is {self.min_requirements}",
                    field="requirements",
                    suggestion=f"Add at least {self.min_requirements - len(spec.requirements)} more requirement(s)",
                )
            )

        # Check critical requirements have acceptance criteria
        for req in spec.critical_requirements:
            if not req.has_acceptance_criteria:
                issues.append(
                    ValidationIssue(
                        severity="error",
                        category="completeness",
                        message=f"Critical requirement {req.id} missing acceptance criteria",
                        field=f"requirements.{req.id}.acceptance_criteria",
                        suggestion="Add at least one acceptance criteria to verify this critical requirement",
                    )
                )

        # Check design documentation for architecture specs
        if self.require_design_for_architecture:
            if (
                spec.type == SpecificationType.ARCHITECTURE
                and spec.design is None
            ):
                issues.append(
                    ValidationIssue(
                        severity="error",
                        category="completeness",
                        message="Architecture specification missing design documentation",
                        field="design",
                        suggestion="Add DesignDocument with architecture overview, components, and technology stack",
                    )
                )

        # Check minimum content
        if spec.total_word_count < self.min_word_count:
            issues.append(
                ValidationIssue(
                    severity="error",
                    category="completeness",
                    message=f"Specification has {spec.total_word_count} words but minimum is {self.min_word_count}",
                    field="sections",
                    suggestion=f"Add approximately {self.min_word_count - spec.total_word_count} more words of content",
                )
            )

        # Check authors and reviewers
        if not spec.authors:
            issues.append(
                ValidationIssue(
                    severity="error",
                    category="completeness",
                    message="Specification missing authors",
                    field="authors",
                    suggestion="Add at least one author to track accountability",
                )
            )

        return issues

    def _validate_consistency(self, spec: Specification) -> List[ValidationIssue]:
        """Validate specification internal consistency."""
        issues = []

        # Check for duplicate requirement IDs
        req_ids = [r.id for r in spec.requirements]
        duplicates = set([rid for rid in req_ids if req_ids.count(rid) > 1])
        if duplicates:
            issues.append(
                ValidationIssue(
                    severity="error",
                    category="consistency",
                    message=f"Duplicate requirement IDs found: {', '.join(duplicates)}",
                    field="requirements",
                    suggestion="Ensure all requirement IDs are unique",
                )
            )

        # Check related specs exist (basic check - would need cross-spec validation)
        if spec.related_specs:
            issues.append(
                ValidationIssue(
                    severity="warning",
                    category="consistency",
                    message=f"Specification references {len(spec.related_specs)} related specs - verify they exist",
                    field="related_specs",
                    suggestion="Ensure all referenced specification IDs are valid",
                )
            )

        # Check status consistency
        if spec.status == SpecificationStatus.IMPLEMENTED and not spec.is_approved:
            issues.append(
                ValidationIssue(
                    severity="error",
                    category="consistency",
                    message="Specification marked as IMPLEMENTED but not APPROVED",
                    field="status",
                    suggestion="Specifications must be approved before implementation",
                )
            )

        return issues

    def _validate_traceability(self, spec: Specification) -> List[ValidationIssue]:
        """Validate requirement traceability."""
        issues = []

        # Build requirement ID set
        req_ids = {r.id for r in spec.requirements}

        # Check for circular dependencies and missing dependencies
        for req in spec.requirements:
            # Check dependencies exist
            for dep_id in req.dependencies:
                if dep_id not in req_ids:
                    issues.append(
                        ValidationIssue(
                            severity="warning",
                            category="traceability",
                            message=f"Requirement {req.id} depends on non-existent requirement {dep_id}",
                            field=f"requirements.{req.id}.dependencies",
                            suggestion=f"Add requirement {dep_id} or remove from dependencies",
                        )
                    )

            # Check for self-dependency
            if req.id in req.dependencies:
                issues.append(
                    ValidationIssue(
                        severity="warning",
                        category="traceability",
                        message=f"Requirement {req.id} depends on itself",
                        field=f"requirements.{req.id}.dependencies",
                        suggestion="Remove self-dependency",
                    )
                )

        # Check for circular dependencies (basic check)
        circular = self._detect_circular_dependencies(spec.requirements)
        if circular:
            issues.append(
                ValidationIssue(
                    severity="warning",
                    category="traceability",
                    message=f"Potential circular dependencies detected: {' -> '.join(circular)}",
                    field="requirements",
                    suggestion="Review requirement dependencies to remove cycles",
                )
            )

        return issues

    def _validate_quality(self, spec: Specification) -> List[ValidationIssue]:
        """Validate specification quality metrics."""
        issues = []

        # Check requirements coverage
        coverage = spec.requirements_coverage
        if coverage < 80:
            issues.append(
                ValidationIssue(
                    severity="warning",
                    category="quality",
                    message=f"Requirements coverage is {coverage:.1f}% (target: 80%)",
                    field="requirements",
                    suggestion="Add acceptance criteria to more requirements",
                )
            )

        # Check for requirements without rationale
        missing_rationale = [r.id for r in spec.requirements if not r.rationale.strip()]
        if missing_rationale:
            issues.append(
                ValidationIssue(
                    severity="warning",
                    category="quality",
                    message=f"Requirements missing rationale: {', '.join(missing_rationale)}",
                    field="requirements",
                    suggestion="Add rationale to explain why these requirements exist",
                )
            )

        return issues

    def _validate_best_practices(self, spec: Specification) -> List[ValidationIssue]:
        """Validate against best practices."""
        info = []

        # Check for reviewers
        if not spec.reviewers and spec.status != SpecificationStatus.DRAFT:
            info.append(
                ValidationIssue(
                    severity="info",
                    category="best_practices",
                    message="Specification has no reviewers assigned",
                    field="reviewers",
                    suggestion="Assign reviewers for quality assurance",
                )
            )

        # Check for empty sections
        empty_sections = [s.title for s in spec.sections if not s.content.strip()]
        if empty_sections:
            info.append(
                ValidationIssue(
                    severity="info",
                    category="best_practices",
                    message=f"Empty sections found: {', '.join(empty_sections)}",
                    field="sections",
                    suggestion="Add content to sections or remove them",
                )
            )

        # Check requirement distribution
        priority_counts = {}
        for req in spec.requirements:
            priority_counts[req.priority] = priority_counts.get(req.priority, 0) + 1

        if priority_counts.get(RequirementPriority.MUST_HAVE, 0) > len(
            spec.requirements
        ) * 0.5:
            info.append(
                ValidationIssue(
                    severity="info",
                    category="best_practices",
                    message="Over 50% of requirements are MUST_HAVE - consider prioritization",
                    field="requirements",
                    suggestion="Review if all MUST_HAVE requirements are truly critical",
                )
            )

        return info

    def _validate_constitutional_compliance(
        self, spec: Specification
    ) -> List[ValidationIssue]:
        """Validate constitutional compliance (placeholder for integration)."""
        warnings = []

        # This is a placeholder - would integrate with constitutional framework
        # For now, just check basic compliance markers
        if "constitutional_compliance" not in spec.metadata:
            warnings.append(
                ValidationIssue(
                    severity="warning",
                    category="constitutional",
                    message="Specification not checked for constitutional compliance",
                    field="metadata",
                    suggestion="Add constitutional_compliance marker after validation",
                )
            )

        return warnings

    def _detect_circular_dependencies(
        self, requirements: List[Requirement]
    ) -> Optional[List[str]]:
        """
        Detect circular dependencies in requirements.

        Args:
            requirements: List of requirements to check

        Returns:
            List of requirement IDs forming a cycle, or None if no cycle
        """
        # Build adjacency list
        graph: Dict[str, List[str]] = {}
        for req in requirements:
            graph[req.id] = req.dependencies

        # DFS to detect cycles
        visited: Set[str] = set()
        rec_stack: Set[str] = set()

        def dfs(node: str, path: List[str]) -> Optional[List[str]]:
            visited.add(node)
            rec_stack.add(node)
            path.append(node)

            for neighbor in graph.get(node, []):
                if neighbor not in visited:
                    result = dfs(neighbor, path.copy())
                    if result:
                        return result
                elif neighbor in rec_stack:
                    # Found cycle
                    cycle_start = path.index(neighbor)
                    return path[cycle_start:] + [neighbor]

            rec_stack.remove(node)
            return None

        for req_id in graph:
            if req_id not in visited:
                cycle = dfs(req_id, [])
                if cycle:
                    return cycle

        return None
