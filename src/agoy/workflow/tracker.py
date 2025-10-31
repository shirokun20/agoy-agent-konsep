"""
Workflow progress tracking module.

This module provides functionality to track progress within each workflow phase,
including task completion, time tracking, and overall workflow progress calculation.
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, Optional

from .models import WorkflowPhase


@dataclass
class PhaseProgress:
    """
    Tracks progress for a single workflow phase.
    
    Attributes:
        phase: The workflow phase being tracked
        progress: Progress percentage (0.0 to 1.0)
        tasks_completed: Number of completed tasks in this phase
        tasks_total: Total number of tasks in this phase
        started_at: Timestamp when phase was started
        completed_at: Timestamp when phase was completed
    """
    phase: WorkflowPhase
    progress: float = 0.0
    tasks_completed: int = 0
    tasks_total: int = 0
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    
    def __post_init__(self):
        """Validate progress value."""
        if not 0.0 <= self.progress <= 1.0:
            raise ValueError(f"Progress must be between 0.0 and 1.0, got {self.progress}")
        if self.tasks_completed < 0 or self.tasks_total < 0:
            raise ValueError("Task counts cannot be negative")
        if self.tasks_completed > self.tasks_total:
            raise ValueError("Completed tasks cannot exceed total tasks")
    
    @property
    def is_started(self) -> bool:
        """Check if phase has been started."""
        return self.started_at is not None
    
    @property
    def is_completed(self) -> bool:
        """Check if phase has been completed."""
        return self.completed_at is not None
    
    @property
    def duration_seconds(self) -> Optional[float]:
        """Calculate phase duration in seconds."""
        if not self.started_at:
            return None
        end_time = self.completed_at or datetime.now()
        return (end_time - self.started_at).total_seconds()
    
    @property
    def task_progress(self) -> float:
        """Calculate task-based progress (0.0 to 1.0)."""
        if self.tasks_total == 0:
            return 0.0
        return self.tasks_completed / self.tasks_total


@dataclass
class WorkflowTracker:
    """
    Tracks progress across all workflow phases.
    
    This class maintains progress information for each phase and provides
    methods to calculate overall workflow progress.
    
    Attributes:
        phase_progress: Dictionary mapping phases to their progress
    """
    phase_progress: Dict[WorkflowPhase, PhaseProgress] = field(default_factory=dict)
    
    def __post_init__(self):
        """Initialize progress tracking for all phases."""
        for phase in WorkflowPhase:
            if phase not in self.phase_progress:
                self.phase_progress[phase] = PhaseProgress(phase=phase)
    
    def set_phase_progress(
        self,
        phase: WorkflowPhase,
        progress: float,
        tasks_completed: int = 0,
        tasks_total: int = 0
    ) -> None:
        """
        Update progress for a specific phase.
        
        Args:
            phase: The workflow phase to update
            progress: Progress percentage (0.0 to 1.0)
            tasks_completed: Number of completed tasks
            tasks_total: Total number of tasks
        """
        if phase not in self.phase_progress:
            self.phase_progress[phase] = PhaseProgress(phase=phase)
        
        phase_prog = self.phase_progress[phase]
        phase_prog.progress = progress
        phase_prog.tasks_completed = tasks_completed
        phase_prog.tasks_total = tasks_total
        
        # Auto-complete phase if progress reaches 1.0
        if progress >= 1.0 and not phase_prog.is_completed:
            self.complete_phase(phase)
    
    def get_phase_progress(self, phase: WorkflowPhase) -> PhaseProgress:
        """
        Get progress for a specific phase.
        
        Args:
            phase: The workflow phase to query
            
        Returns:
            PhaseProgress object for the specified phase
        """
        if phase not in self.phase_progress:
            self.phase_progress[phase] = PhaseProgress(phase=phase)
        return self.phase_progress[phase]
    
    def start_phase(self, phase: WorkflowPhase) -> None:
        """
        Mark a phase as started.
        
        Args:
            phase: The workflow phase to start
        """
        phase_prog = self.get_phase_progress(phase)
        if not phase_prog.is_started:
            phase_prog.started_at = datetime.now()
    
    def complete_phase(self, phase: WorkflowPhase) -> None:
        """
        Mark a phase as completed.
        
        Args:
            phase: The workflow phase to complete
        """
        phase_prog = self.get_phase_progress(phase)
        if not phase_prog.is_completed:
            phase_prog.completed_at = datetime.now()
            phase_prog.progress = 1.0
    
    def calculate_overall_progress(self) -> float:
        """
        Calculate overall workflow progress using weighted average.
        
        Phase weights:
        - Constitution: 20%
        - Specification: 20%
        - Planning: 15%
        - Implementation: 30%
        - Validation: 10%
        - Archive: 5%
        
        Returns:
            Overall progress as a value between 0.0 and 1.0
        """
        weights = {
            WorkflowPhase.CONSTITUTION: 0.20,
            WorkflowPhase.SPECIFICATION: 0.20,
            WorkflowPhase.PLANNING: 0.15,
            WorkflowPhase.IMPLEMENTATION: 0.30,
            WorkflowPhase.VALIDATION: 0.10,
            WorkflowPhase.ARCHIVE: 0.05,
        }
        
        total_progress = 0.0
        for phase, weight in weights.items():
            phase_prog = self.get_phase_progress(phase)
            total_progress += phase_prog.progress * weight
        
        return total_progress
    
    def get_progress_summary(self) -> str:
        """
        Generate a human-readable progress summary.
        
        Returns:
            Formatted string with progress information
        """
        overall = self.calculate_overall_progress()
        lines = [
            f"Overall Progress: {overall * 100:.1f}%",
            "",
            "Phase Progress:",
        ]
        
        for phase in WorkflowPhase:
            phase_prog = self.get_phase_progress(phase)
            status = "✓" if phase_prog.is_completed else "●" if phase_prog.is_started else "○"
            
            lines.append(
                f"  {status} {phase.value}: {phase_prog.progress * 100:.1f}% "
                f"({phase_prog.tasks_completed}/{phase_prog.tasks_total} tasks)"
            )
            
            if phase_prog.duration_seconds:
                duration_str = self._format_duration(phase_prog.duration_seconds)
                lines.append(f"     Duration: {duration_str}")
        
        return "\n".join(lines)
    
    def get_progress_bar(self, width: int = 50) -> str:
        """
        Generate a visual progress bar.
        
        Args:
            width: Width of the progress bar in characters
            
        Returns:
            ASCII progress bar representation
        """
        overall = self.calculate_overall_progress()
        filled = int(overall * width)
        empty = width - filled
        
        bar = "█" * filled + "░" * empty
        percentage = overall * 100
        
        return f"[{bar}] {percentage:.1f}%"
    
    @staticmethod
    def _format_duration(seconds: float) -> str:
        """
        Format duration in human-readable format.
        
        Args:
            seconds: Duration in seconds
            
        Returns:
            Formatted duration string
        """
        if seconds < 60:
            return f"{seconds:.0f}s"
        elif seconds < 3600:
            minutes = seconds / 60
            return f"{minutes:.1f}m"
        else:
            hours = seconds / 3600
            return f"{hours:.1f}h"
    
    def estimate_remaining_time(self, current_phase: WorkflowPhase) -> Optional[float]:
        """
        Estimate remaining time based on completed phases.
        
        Args:
            current_phase: The current workflow phase
            
        Returns:
            Estimated remaining time in seconds, or None if insufficient data
        """
        # Collect durations of completed phases
        completed_phases = []
        for phase in WorkflowPhase:
            phase_prog = self.get_phase_progress(phase)
            if phase_prog.is_completed and phase_prog.duration_seconds:
                completed_phases.append((phase, phase_prog.duration_seconds))
        
        if not completed_phases:
            return None
        
        # Calculate average time per phase
        total_time = sum(duration for _, duration in completed_phases)
        avg_time_per_phase = total_time / len(completed_phases)
        
        # Count remaining phases
        remaining_phases = 0
        found_current = False
        for phase in WorkflowPhase:
            if phase == current_phase:
                found_current = True
            if found_current:
                phase_prog = self.get_phase_progress(phase)
                if not phase_prog.is_completed:
                    remaining_phases += 1
        
        return avg_time_per_phase * remaining_phases
