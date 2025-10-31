"""
Change Management Data Models

Pydantic models for change proposals, task tracking, and state management.
Inspired by OpenSpec's change management approach.
"""

from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional

from pydantic import BaseModel, Field, field_validator


class ChangeState(str, Enum):
    """States of a change proposal"""

    PROPOSED = "proposed"
    ACTIVE = "active"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    ARCHIVED = "archived"
    REJECTED = "rejected"
    ON_HOLD = "on_hold"


class ChangeType(str, Enum):
    """Types of changes"""

    FEATURE = "feature"
    BUGFIX = "bugfix"
    REFACTOR = "refactor"
    ARCHITECTURE = "architecture"
    BREAKING = "breaking"
    DOCUMENTATION = "documentation"
    PERFORMANCE = "performance"
    SECURITY = "security"


class ImpactLevel(str, Enum):
    """Impact level of changes"""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class TaskStatus(str, Enum):
    """Status of individual tasks"""

    TODO = "todo"
    IN_PROGRESS = "in_progress"
    BLOCKED = "blocked"
    DONE = "done"
    SKIPPED = "skipped"


class TaskItem(BaseModel):
    """Individual task within a change"""

    id: str = Field(..., description="Unique task identifier")
    title: str = Field(..., min_length=5, max_length=200, description="Task title")
    description: Optional[str] = Field(None, description="Detailed task description")
    status: TaskStatus = Field(default=TaskStatus.TODO, description="Current task status")
    assigned_to: Optional[str] = Field(None, description="Person assigned to this task")
    dependencies: List[str] = Field(default_factory=list, description="Task IDs this depends on")
    estimated_hours: Optional[float] = Field(None, gt=0, description="Estimated hours")
    actual_hours: Optional[float] = Field(None, gt=0, description="Actual hours spent")
    completed_at: Optional[datetime] = Field(None, description="Completion timestamp")
    notes: List[str] = Field(default_factory=list, description="Task notes and updates")

    @field_validator("id")
    @classmethod
    def validate_id(cls, v: str) -> str:
        """Validate task ID format"""
        if not v.replace("-", "").replace("_", "").isalnum():
            raise ValueError("Task ID must be alphanumeric with hyphens/underscores")
        return v.lower()


class BreakingChange(BaseModel):
    """Documentation of a breaking change"""

    what: str = Field(..., description="What is breaking")
    why: str = Field(..., description="Why this breaking change is necessary")
    migration_path: str = Field(..., description="How to migrate from old to new")
    affected_components: List[str] = Field(
        default_factory=list, description="Components affected"
    )
    estimated_migration_effort: Optional[str] = Field(
        None, description="Estimated effort to migrate"
    )


class ChangeProposal(BaseModel):
    """
    Change proposal model following OpenSpec approach.
    
    Represents a proposed change with full context, justification,
    and implementation plan.
    """

    # Metadata
    change_id: str = Field(..., description="Unique change identifier")
    title: str = Field(..., min_length=10, max_length=200, description="Change title")
    created_at: datetime = Field(default_factory=datetime.now, description="Creation timestamp")
    updated_at: datetime = Field(default_factory=datetime.now, description="Last update timestamp")
    created_by: str = Field(..., description="Change creator")
    state: ChangeState = Field(default=ChangeState.PROPOSED, description="Current state")

    # Classification
    change_type: ChangeType = Field(..., description="Type of change")
    impact_level: ImpactLevel = Field(..., description="Expected impact level")
    affected_specs: List[str] = Field(
        default_factory=list, description="Specification files affected"
    )
    affected_components: List[str] = Field(
        default_factory=list, description="Code components affected"
    )

    # Core content (following OpenSpec structure)
    why: str = Field(
        ..., min_length=50, description="Why this change is needed (problem statement)"
    )
    what: str = Field(
        ..., min_length=50, description="What will change (solution description)"
    )
    how: Optional[str] = Field(None, description="How it will be implemented (technical approach)")

    # Breaking changes
    has_breaking_changes: bool = Field(default=False, description="Whether this includes breaking changes")
    breaking_changes: List[BreakingChange] = Field(
        default_factory=list, description="Breaking changes if any"
    )

    # Implementation planning
    tasks: List[TaskItem] = Field(default_factory=list, description="Implementation tasks")
    estimated_effort: Optional[str] = Field(None, description="Estimated total effort")
    target_completion: Optional[datetime] = Field(None, description="Target completion date")
    actual_completion: Optional[datetime] = Field(None, description="Actual completion date")

    # Dependencies and relationships
    depends_on: List[str] = Field(
        default_factory=list, description="Change IDs this depends on"
    )
    blocks: List[str] = Field(default_factory=list, description="Change IDs this blocks")
    related_changes: List[str] = Field(
        default_factory=list, description="Related change IDs"
    )

    # Approval and review
    reviewers: List[str] = Field(default_factory=list, description="Required reviewers")
    approved_by: List[str] = Field(default_factory=list, description="Who approved this")
    approval_required: bool = Field(default=True, description="Whether approval is required")

    # Additional context
    motivation: Optional[str] = Field(None, description="Additional motivation details")
    alternatives_considered: List[str] = Field(
        default_factory=list, description="Alternative approaches considered"
    )
    risks: List[str] = Field(default_factory=list, description="Identified risks")
    testing_strategy: Optional[str] = Field(None, description="How this will be tested")
    rollback_plan: Optional[str] = Field(None, description="Plan if rollback is needed")

    # Links and references
    references: List[str] = Field(
        default_factory=list, description="Links to related docs, issues, PRs"
    )
    spec_files: List[str] = Field(
        default_factory=list, description="Paths to specification files in agoy-changes/"
    )

    # Tags and categorization
    tags: List[str] = Field(default_factory=list, description="Tags for categorization")
    labels: Dict[str, str] = Field(default_factory=dict, description="Additional labels")

    # Progress tracking
    progress_percentage: float = Field(default=0.0, ge=0, le=100, description="Progress percentage")
    last_activity: Optional[datetime] = Field(None, description="Last activity timestamp")

    @field_validator("change_id")
    @classmethod
    def validate_change_id(cls, v: str) -> str:
        """Validate change ID format"""
        if not v.replace("-", "").replace("_", "").isalnum():
            raise ValueError("Change ID must be alphanumeric with hyphens/underscores")
        return v.lower()

    @field_validator("breaking_changes")
    @classmethod
    def validate_breaking_changes(cls, v: List[BreakingChange], info) -> List[BreakingChange]:
        """Ensure breaking changes list matches has_breaking_changes flag"""
        has_breaking = info.data.get("has_breaking_changes", False)
        if has_breaking and len(v) == 0:
            raise ValueError("has_breaking_changes is True but no breaking changes documented")
        if not has_breaking and len(v) > 0:
            raise ValueError("Breaking changes documented but has_breaking_changes is False")
        return v

    def get_incomplete_tasks(self) -> List[TaskItem]:
        """Get tasks that are not done"""
        return [t for t in self.tasks if t.status != TaskStatus.DONE]

    def get_blocked_tasks(self) -> List[TaskItem]:
        """Get blocked tasks"""
        return [t for t in self.tasks if t.status == TaskStatus.BLOCKED]

    def update_progress(self) -> float:
        """Calculate and update progress percentage based on tasks"""
        if not self.tasks:
            return 0.0
        
        done_count = sum(1 for t in self.tasks if t.status == TaskStatus.DONE)
        self.progress_percentage = (done_count / len(self.tasks)) * 100
        return self.progress_percentage

    def is_ready_for_review(self) -> bool:
        """Check if change is ready for review"""
        return (
            self.state == ChangeState.ACTIVE
            and len(self.get_incomplete_tasks()) == 0
            and self.testing_strategy is not None
        )

    def is_approved(self) -> bool:
        """Check if change has required approvals"""
        if not self.approval_required:
            return True
        return len(self.approved_by) >= len(self.reviewers)

    def can_be_archived(self) -> bool:
        """Check if change can be archived"""
        return (
            self.state == ChangeState.COMPLETED
            and self.is_approved()
            and self.progress_percentage >= 100.0
        )

    def model_dump_yaml(self) -> str:
        """Export change proposal as YAML string"""
        import yaml
        data = self.model_dump(mode="json", exclude_none=True)
        return yaml.dump(data, default_flow_style=False, allow_unicode=True, sort_keys=False)

    @classmethod
    def model_validate_yaml(cls, yaml_str: str) -> "ChangeProposal":
        """Load change proposal from YAML string"""
        import yaml
        data = yaml.safe_load(yaml_str)
        return cls.model_validate(data)


class ChangeLog(BaseModel):
    """Log entry for change activities"""

    timestamp: datetime = Field(default_factory=datetime.now, description="Activity timestamp")
    change_id: str = Field(..., description="Change identifier")
    actor: str = Field(..., description="Who performed the action")
    action: str = Field(..., description="What action was performed")
    old_state: Optional[str] = Field(None, description="Previous state")
    new_state: Optional[str] = Field(None, description="New state")
    details: Optional[str] = Field(None, description="Additional details")
    metadata: Dict[str, str] = Field(default_factory=dict, description="Additional metadata")
