"""
AGOY Agent v3.0 - State Management System

This module provides workflow phase tracking, state transitions,
progress monitoring, and checkpoint validation.
"""

from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional

from pydantic import BaseModel, Field

from .models import ProjectContext, WorkflowPhase


class CheckpointStatus(str, Enum):
    """Status of a checkpoint"""
    
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    SKIPPED = "skipped"


class Checkpoint(BaseModel):
    """A validation checkpoint in the workflow"""
    
    checkpoint_id: str = Field(..., description="Unique checkpoint identifier")
    name: str = Field(..., description="Checkpoint name")
    phase: WorkflowPhase = Field(..., description="Workflow phase this checkpoint belongs to")
    description: str = Field(..., description="What this checkpoint validates")
    required: bool = Field(default=True, description="Whether this checkpoint is required")
    status: CheckpointStatus = Field(default=CheckpointStatus.PENDING, description="Current status")
    completed_at: Optional[datetime] = Field(None, description="When checkpoint was completed")
    validation_message: Optional[str] = Field(None, description="Validation result message")
    automated: bool = Field(default=False, description="Whether this checkpoint can be automated")


class PhaseTransition(BaseModel):
    """Record of a phase transition"""
    
    from_phase: WorkflowPhase = Field(..., description="Phase transitioned from")
    to_phase: WorkflowPhase = Field(..., description="Phase transitioned to")
    transitioned_at: datetime = Field(default_factory=datetime.now, description="When transition occurred")
    triggered_by: str = Field(..., description="Who/what triggered the transition")
    reason: Optional[str] = Field(None, description="Reason for transition")
    checkpoints_passed: List[str] = Field(default_factory=list, description="Checkpoints passed before transition")


class StateManager:
    """
    Manages workflow state and phase transitions.
    
    Tracks checkpoints, validates transitions, and monitors progress.
    """
    
    # Default checkpoints for each phase
    DEFAULT_CHECKPOINTS = {
        WorkflowPhase.INITIALIZATION: [
            Checkpoint(
                checkpoint_id="init-structure",
                name="Project Structure Created",
                phase=WorkflowPhase.INITIALIZATION,
                description="Project directory structure is properly initialized",
                required=True,
                automated=True,
            ),
            Checkpoint(
                checkpoint_id="init-constitution",
                name="Constitution Defined",
                phase=WorkflowPhase.INITIALIZATION,
                description="Project constitution has been created",
                required=True,
            ),
            Checkpoint(
                checkpoint_id="init-context",
                name="Project Context Documented",
                phase=WorkflowPhase.INITIALIZATION,
                description="Project context is fully documented in agoy-project.md",
                required=True,
            ),
        ],
        WorkflowPhase.SPECIFICATION: [
            Checkpoint(
                checkpoint_id="spec-requirements",
                name="Requirements Defined",
                phase=WorkflowPhase.SPECIFICATION,
                description="All requirements are documented in specifications",
                required=True,
            ),
            Checkpoint(
                checkpoint_id="spec-acceptance",
                name="Acceptance Criteria Defined",
                phase=WorkflowPhase.SPECIFICATION,
                description="Clear acceptance criteria for all requirements",
                required=True,
            ),
            Checkpoint(
                checkpoint_id="spec-review",
                name="Specifications Reviewed",
                phase=WorkflowPhase.SPECIFICATION,
                description="Specifications have been reviewed and approved",
                required=True,
            ),
        ],
        WorkflowPhase.DESIGN: [
            Checkpoint(
                checkpoint_id="design-architecture",
                name="Architecture Designed",
                phase=WorkflowPhase.DESIGN,
                description="System architecture is documented",
                required=True,
            ),
            Checkpoint(
                checkpoint_id="design-components",
                name="Components Defined",
                phase=WorkflowPhase.DESIGN,
                description="All components and their interactions are defined",
                required=True,
            ),
            Checkpoint(
                checkpoint_id="design-review",
                name="Design Reviewed",
                phase=WorkflowPhase.DESIGN,
                description="Design has been reviewed and approved",
                required=True,
            ),
        ],
        WorkflowPhase.IMPLEMENTATION: [
            Checkpoint(
                checkpoint_id="impl-code",
                name="Code Implemented",
                phase=WorkflowPhase.IMPLEMENTATION,
                description="All required functionality is implemented",
                required=True,
            ),
            Checkpoint(
                checkpoint_id="impl-tests",
                name="Tests Written",
                phase=WorkflowPhase.IMPLEMENTATION,
                description="Unit and integration tests are written",
                required=True,
            ),
            Checkpoint(
                checkpoint_id="impl-docs",
                name="Code Documented",
                phase=WorkflowPhase.IMPLEMENTATION,
                description="Code is properly documented",
                required=True,
            ),
        ],
        WorkflowPhase.TESTING: [
            Checkpoint(
                checkpoint_id="test-unit",
                name="Unit Tests Pass",
                phase=WorkflowPhase.TESTING,
                description="All unit tests pass successfully",
                required=True,
                automated=True,
            ),
            Checkpoint(
                checkpoint_id="test-integration",
                name="Integration Tests Pass",
                phase=WorkflowPhase.TESTING,
                description="All integration tests pass successfully",
                required=True,
                automated=True,
            ),
            Checkpoint(
                checkpoint_id="test-coverage",
                name="Coverage Goals Met",
                phase=WorkflowPhase.TESTING,
                description="Test coverage meets project requirements",
                required=True,
                automated=True,
            ),
        ],
        WorkflowPhase.REVIEW: [
            Checkpoint(
                checkpoint_id="review-code",
                name="Code Review Complete",
                phase=WorkflowPhase.REVIEW,
                description="Code has been reviewed by team members",
                required=True,
            ),
            Checkpoint(
                checkpoint_id="review-quality",
                name="Quality Standards Met",
                phase=WorkflowPhase.REVIEW,
                description="Code meets all quality standards",
                required=True,
            ),
            Checkpoint(
                checkpoint_id="review-security",
                name="Security Review Complete",
                phase=WorkflowPhase.REVIEW,
                description="Security implications have been reviewed",
                required=True,
            ),
        ],
        WorkflowPhase.DEPLOYMENT: [
            Checkpoint(
                checkpoint_id="deploy-staging",
                name="Deployed to Staging",
                phase=WorkflowPhase.DEPLOYMENT,
                description="Successfully deployed to staging environment",
                required=True,
            ),
            Checkpoint(
                checkpoint_id="deploy-validation",
                name="Staging Validated",
                phase=WorkflowPhase.DEPLOYMENT,
                description="Staging deployment validated successfully",
                required=True,
            ),
            Checkpoint(
                checkpoint_id="deploy-production",
                name="Deployed to Production",
                phase=WorkflowPhase.DEPLOYMENT,
                description="Successfully deployed to production",
                required=True,
            ),
        ],
        WorkflowPhase.MAINTENANCE: [
            Checkpoint(
                checkpoint_id="maint-monitoring",
                name="Monitoring Active",
                phase=WorkflowPhase.MAINTENANCE,
                description="System monitoring is active and alerting",
                required=True,
                automated=True,
            ),
            Checkpoint(
                checkpoint_id="maint-docs",
                name="Documentation Updated",
                phase=WorkflowPhase.MAINTENANCE,
                description="All documentation is up to date",
                required=True,
            ),
        ],
    }
    
    def __init__(self):
        """Initialize state manager"""
        self.checkpoints: Dict[WorkflowPhase, List[Checkpoint]] = {}
        self.transitions: List[PhaseTransition] = []
        self._initialize_checkpoints()
    
    def _initialize_checkpoints(self):
        """Initialize default checkpoints for all phases"""
        for phase, checkpoints in self.DEFAULT_CHECKPOINTS.items():
            self.checkpoints[phase] = [cp.model_copy() for cp in checkpoints]
    
    def get_phase_checkpoints(self, phase: WorkflowPhase) -> List[Checkpoint]:
        """
        Get checkpoints for a specific phase.
        
        Args:
            phase: Workflow phase
            
        Returns:
            List of checkpoints for the phase
        """
        return self.checkpoints.get(phase, [])
    
    def get_required_checkpoints(self, phase: WorkflowPhase) -> List[Checkpoint]:
        """
        Get required checkpoints for a phase.
        
        Args:
            phase: Workflow phase
            
        Returns:
            List of required checkpoints
        """
        return [cp for cp in self.get_phase_checkpoints(phase) if cp.required]
    
    def complete_checkpoint(
        self,
        phase: WorkflowPhase,
        checkpoint_id: str,
        validation_message: Optional[str] = None
    ) -> bool:
        """
        Mark a checkpoint as completed.
        
        Args:
            phase: Workflow phase
            checkpoint_id: Checkpoint identifier
            validation_message: Optional validation message
            
        Returns:
            True if checkpoint was completed, False if not found
        """
        checkpoints = self.get_phase_checkpoints(phase)
        for checkpoint in checkpoints:
            if checkpoint.checkpoint_id == checkpoint_id:
                checkpoint.status = CheckpointStatus.COMPLETED
                checkpoint.completed_at = datetime.now()
                checkpoint.validation_message = validation_message
                return True
        return False
    
    def fail_checkpoint(
        self,
        phase: WorkflowPhase,
        checkpoint_id: str,
        reason: str
    ) -> bool:
        """
        Mark a checkpoint as failed.
        
        Args:
            phase: Workflow phase
            checkpoint_id: Checkpoint identifier
            reason: Failure reason
            
        Returns:
            True if checkpoint was marked as failed, False if not found
        """
        checkpoints = self.get_phase_checkpoints(phase)
        for checkpoint in checkpoints:
            if checkpoint.checkpoint_id == checkpoint_id:
                checkpoint.status = CheckpointStatus.FAILED
                checkpoint.validation_message = reason
                return True
        return False
    
    def are_required_checkpoints_complete(self, phase: WorkflowPhase) -> tuple[bool, List[str]]:
        """
        Check if all required checkpoints are complete for a phase.
        
        Args:
            phase: Workflow phase to check
            
        Returns:
            Tuple of (all_complete, list of incomplete checkpoint names)
        """
        incomplete = []
        required = self.get_required_checkpoints(phase)
        
        for checkpoint in required:
            if checkpoint.status != CheckpointStatus.COMPLETED:
                incomplete.append(checkpoint.name)
        
        return len(incomplete) == 0, incomplete
    
    def can_transition_to_phase(
        self,
        current_phase: WorkflowPhase,
        target_phase: WorkflowPhase
    ) -> tuple[bool, str]:
        """
        Check if transition to target phase is allowed.
        
        Args:
            current_phase: Current workflow phase
            target_phase: Target workflow phase
            
        Returns:
            Tuple of (can_transition, reason message)
        """
        # Check if not going backwards
        phase_order = list(WorkflowPhase)
        current_idx = phase_order.index(current_phase)
        target_idx = phase_order.index(target_phase)
        
        if target_idx <= current_idx:
            return False, f"Cannot go backwards from {current_phase.value} to {target_phase.value}"
        
        # Check if all required checkpoints are complete
        all_complete, incomplete = self.are_required_checkpoints_complete(current_phase)
        if not all_complete:
            incomplete_str = ", ".join(incomplete)
            return False, f"Required checkpoints not complete: {incomplete_str}"
        
        return True, "Transition allowed"
    
    def record_transition(
        self,
        from_phase: WorkflowPhase,
        to_phase: WorkflowPhase,
        triggered_by: str,
        reason: Optional[str] = None
    ) -> PhaseTransition:
        """
        Record a phase transition.
        
        Args:
            from_phase: Phase transitioned from
            to_phase: Phase transitioned to
            triggered_by: Who/what triggered the transition
            reason: Optional reason for transition
            
        Returns:
            PhaseTransition record
        """
        # Get completed checkpoints
        completed = [
            cp.checkpoint_id
            for cp in self.get_phase_checkpoints(from_phase)
            if cp.status == CheckpointStatus.COMPLETED
        ]
        
        transition = PhaseTransition(
            from_phase=from_phase,
            to_phase=to_phase,
            triggered_by=triggered_by,
            reason=reason,
            checkpoints_passed=completed,
        )
        
        self.transitions.append(transition)
        return transition
    
    def get_phase_progress(self, phase: WorkflowPhase) -> dict:
        """
        Get progress information for a phase.
        
        Args:
            phase: Workflow phase
            
        Returns:
            Dictionary with progress information
        """
        checkpoints = self.get_phase_checkpoints(phase)
        total = len(checkpoints)
        completed = sum(1 for cp in checkpoints if cp.status == CheckpointStatus.COMPLETED)
        failed = sum(1 for cp in checkpoints if cp.status == CheckpointStatus.FAILED)
        
        return {
            'phase': phase.value,
            'total_checkpoints': total,
            'completed': completed,
            'failed': failed,
            'progress_percentage': (completed / total * 100) if total > 0 else 0,
            'all_complete': completed == total,
        }
    
    def get_overall_progress(self, current_phase: WorkflowPhase) -> dict:
        """
        Get overall workflow progress.
        
        Args:
            current_phase: Current workflow phase
            
        Returns:
            Dictionary with overall progress
        """
        phase_order = list(WorkflowPhase)
        current_idx = phase_order.index(current_phase)
        
        # Count completed phases
        completed_phases = current_idx
        
        # Get current phase progress
        current_progress = self.get_phase_progress(current_phase)
        
        # Calculate overall progress
        phase_weight = 100 / len(phase_order)
        overall = (completed_phases * phase_weight) + (current_progress['progress_percentage'] * phase_weight / 100)
        
        return {
            'current_phase': current_phase.value,
            'completed_phases': completed_phases,
            'total_phases': len(phase_order),
            'current_phase_progress': current_progress['progress_percentage'],
            'overall_progress': overall,
            'phases_remaining': len(phase_order) - completed_phases - 1,
        }
