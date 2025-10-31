"""
Change Validator

Validates change proposals for completeness, consistency, and quality.
"""

from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional

from agoy.changes.models import ChangeProposal, ChangeState, TaskStatus


@dataclass
class ChangeViolation:
    """A validation violation in a change proposal"""

    severity: str  # error, warning, info
    message: str
    field: Optional[str] = None
    suggestion: Optional[str] = None


@dataclass
class ChangeValidationResult:
    """Result of change proposal validation"""

    is_valid: bool
    violations: List[ChangeViolation]
    warnings: List[str]
    suggestions: List[str]

    @property
    def has_errors(self) -> bool:
        """Check if there are any errors"""
        return any(v.severity == "error" for v in self.violations)


class ChangeValidator:
    """
    Validator for change proposals.

    Performs completeness, consistency, and quality checks.
    """

    def __init__(self, change: ChangeProposal) -> None:
        """
        Initialize validator.

        Args:
            change: Change proposal to validate
        """
        self.change = change
        self.violations: List[ChangeViolation] = []
        self.warnings: List[str] = []
        self.suggestions: List[str] = []

    def validate(self) -> ChangeValidationResult:
        """
        Perform comprehensive validation.

        Returns:
            ChangeValidationResult with all findings
        """
        self.violations = []
        self.warnings = []
        self.suggestions = []

        # Run validation checks
        self._validate_required_fields()
        self._validate_content_quality()
        self._validate_breaking_changes()
        self._validate_tasks()
        self._validate_dependencies()
        self._validate_state_consistency()
        self._validate_approval_process()

        return ChangeValidationResult(
            is_valid=not self.has_errors,
            violations=self.violations,
            warnings=self.warnings,
            suggestions=self.suggestions,
        )

    @property
    def has_errors(self) -> bool:
        """Check if there are validation errors"""
        return any(v.severity == "error" for v in self.violations)

    def _validate_required_fields(self) -> None:
        """Validate required fields are present"""
        if not self.change.title.strip():
            self.violations.append(
                ChangeViolation(
                    severity="error",
                    message="Change title cannot be empty",
                    field="title",
                )
            )

        if len(self.change.why) < 50:
            self.violations.append(
                ChangeViolation(
                    severity="error",
                    message=f"'Why' section too short ({len(self.change.why)} chars, minimum 50)",
                    field="why",
                    suggestion="Provide more detailed justification for this change",
                )
            )

        if len(self.change.what) < 50:
            self.violations.append(
                ChangeViolation(
                    severity="error",
                    message=f"'What' section too short ({len(self.change.what)} chars, minimum 50)",
                    field="what",
                    suggestion="Provide more detailed description of the changes",
                )
            )

    def _validate_content_quality(self) -> None:
        """Validate quality of content"""
        # Check for implementation plan
        if self.change.state != ChangeState.PROPOSED and not self.change.how:
            self.violations.append(
                ChangeViolation(
                    severity="warning",
                    message="Active changes should have implementation approach ('how') documented",
                    field="how",
                    suggestion="Add technical implementation details",
                )
            )

        # Check for testing strategy
        if self.change.state == ChangeState.IN_PROGRESS and not self.change.testing_strategy:
            self.warnings.append("In-progress changes should have a testing strategy")
            self.suggestions.append("Document how this change will be tested")

        # Check for rollback plan for high-impact changes
        if (
            self.change.impact_level.value in ["high", "critical"]
            and not self.change.rollback_plan
        ):
            self.warnings.append("High-impact changes should have a rollback plan")
            self.suggestions.append("Document rollback procedure in case issues arise")

    def _validate_breaking_changes(self) -> None:
        """Validate breaking changes documentation"""
        if self.change.has_breaking_changes:
            if len(self.change.breaking_changes) == 0:
                self.violations.append(
                    ChangeViolation(
                        severity="error",
                        message="has_breaking_changes is True but no breaking changes documented",
                        field="breaking_changes",
                    )
                )

            for bc in self.change.breaking_changes:
                if len(bc.migration_path) < 20:
                    self.violations.append(
                        ChangeViolation(
                            severity="warning",
                            message=f"Breaking change '{bc.what}' has insufficient migration path documentation",
                            field="breaking_changes",
                            suggestion="Provide detailed migration instructions",
                        )
                    )

    def _validate_tasks(self) -> None:
        """Validate task list"""
        if self.change.state in [ChangeState.ACTIVE, ChangeState.IN_PROGRESS]:
            if len(self.change.tasks) == 0:
                self.warnings.append("Active changes should have tasks defined")
                self.suggestions.append("Break down the change into actionable tasks")

            # Check for task dependencies that don't exist
            task_ids = {t.id for t in self.change.tasks}
            for task in self.change.tasks:
                for dep_id in task.dependencies:
                    if dep_id not in task_ids:
                        self.violations.append(
                            ChangeViolation(
                                severity="error",
                                message=f"Task '{task.id}' depends on non-existent task '{dep_id}'",
                                field="tasks",
                            )
                        )

            # Check for circular dependencies (simple check)
            for task in self.change.tasks:
                if task.id in task.dependencies:
                    self.violations.append(
                        ChangeViolation(
                            severity="error",
                            message=f"Task '{task.id}' has circular dependency on itself",
                            field="tasks",
                        )
                    )

            # Warn about blocked tasks
            blocked_tasks = [t for t in self.change.tasks if t.status == TaskStatus.BLOCKED]
            if blocked_tasks:
                self.warnings.append(
                    f"{len(blocked_tasks)} task(s) are blocked and may delay completion"
                )

    def _validate_dependencies(self) -> None:
        """Validate change dependencies"""
        # Check for circular dependencies (simple check)
        if self.change.change_id in self.change.depends_on:
            self.violations.append(
                ChangeViolation(
                    severity="error",
                    message="Change cannot depend on itself",
                    field="depends_on",
                )
            )

        # Warn if blocking other changes
        if self.change.blocks and self.change.state not in [
            ChangeState.ACTIVE,
            ChangeState.IN_PROGRESS,
        ]:
            self.warnings.append(
                f"This change blocks {len(self.change.blocks)} other change(s) but is not active"
            )

    def _validate_state_consistency(self) -> None:
        """Validate state is consistent with other fields"""
        # Completed changes should have all tasks done
        if self.change.state == ChangeState.COMPLETED:
            incomplete_tasks = [t for t in self.change.tasks if t.status != TaskStatus.DONE]
            if incomplete_tasks:
                self.violations.append(
                    ChangeViolation(
                        severity="error",
                        message=f"Change marked as completed but has {len(incomplete_tasks)} incomplete task(s)",
                        field="state",
                        suggestion="Complete all tasks before marking change as completed",
                    )
                )

            if not self.change.actual_completion:
                self.warnings.append("Completed change should have actual_completion timestamp")

        # In-progress changes should have progress > 0
        if self.change.state == ChangeState.IN_PROGRESS and self.change.progress_percentage == 0:
            self.warnings.append("In-progress change shows 0% progress")

    def _validate_approval_process(self) -> None:
        """Validate approval requirements"""
        if self.change.approval_required:
            if len(self.change.reviewers) == 0:
                self.warnings.append("Approval required but no reviewers assigned")
                self.suggestions.append("Assign reviewers for this change")

            if (
                self.change.state == ChangeState.COMPLETED
                and len(self.change.approved_by) < len(self.change.reviewers)
            ):
                self.violations.append(
                    ChangeViolation(
                        severity="warning",
                        message="Change completed without all required approvals",
                        field="approved_by",
                    )
                )

    def validate_readiness_for_state(self, target_state: ChangeState) -> ChangeValidationResult:
        """
        Validate if change is ready to transition to target state.

        Args:
            target_state: Target state to transition to

        Returns:
            ChangeValidationResult
        """
        self.violations = []
        self.warnings = []
        self.suggestions = []

        current_state = self.change.state

        # Validate state transitions
        if target_state == ChangeState.ACTIVE:
            if current_state != ChangeState.PROPOSED:
                self.violations.append(
                    ChangeViolation(
                        severity="error",
                        message=f"Cannot transition from {current_state.value} to active",
                    )
                )

        elif target_state == ChangeState.IN_PROGRESS:
            if current_state not in [ChangeState.PROPOSED, ChangeState.ACTIVE]:
                self.violations.append(
                    ChangeViolation(
                        severity="error",
                        message=f"Cannot transition from {current_state.value} to in_progress",
                    )
                )

            if len(self.change.tasks) == 0:
                self.violations.append(
                    ChangeViolation(
                        severity="error",
                        message="Cannot start implementation without tasks defined",
                        suggestion="Break down change into tasks first",
                    )
                )

        elif target_state == ChangeState.COMPLETED:
            if current_state not in [ChangeState.ACTIVE, ChangeState.IN_PROGRESS]:
                self.violations.append(
                    ChangeViolation(
                        severity="error",
                        message=f"Cannot transition from {current_state.value} to completed",
                    )
                )

            # All tasks must be done
            incomplete_tasks = [t for t in self.change.tasks if t.status != TaskStatus.DONE]
            if incomplete_tasks:
                self.violations.append(
                    ChangeViolation(
                        severity="error",
                        message=f"{len(incomplete_tasks)} task(s) still incomplete",
                        suggestion="Complete all tasks before marking as done",
                    )
                )

            # Must have testing strategy
            if not self.change.testing_strategy:
                self.violations.append(
                    ChangeViolation(
                        severity="error",
                        message="Testing strategy required before completion",
                    )
                )

        elif target_state == ChangeState.ARCHIVED:
            if current_state != ChangeState.COMPLETED:
                self.violations.append(
                    ChangeViolation(
                        severity="error",
                        message="Only completed changes can be archived",
                    )
                )

        return ChangeValidationResult(
            is_valid=not self.has_errors,
            violations=self.violations,
            warnings=self.warnings,
            suggestions=self.suggestions,
        )
