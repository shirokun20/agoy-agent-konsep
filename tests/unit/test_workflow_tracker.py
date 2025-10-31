"""
Unit tests for workflow progress tracking.
"""

import pytest
from datetime import datetime, timedelta

from src.agoy.workflow.tracker import WorkflowTracker, PhaseProgress
from src.agoy.workflow.models import WorkflowPhase


class TestPhaseProgress:
    """Tests for PhaseProgress class"""
    
    def test_phase_progress_initialization(self):
        """Test PhaseProgress initialization"""
        progress = PhaseProgress(phase=WorkflowPhase.CONSTITUTION)
        
        assert progress.phase == WorkflowPhase.CONSTITUTION
        assert progress.progress == 0.0
        assert progress.tasks_completed == 0
        assert progress.tasks_total == 0
        assert progress.started_at is None
        assert progress.completed_at is None
    
    def test_phase_progress_with_values(self):
        """Test PhaseProgress with custom values"""
        progress = PhaseProgress(
            phase=WorkflowPhase.SPECIFICATION,
            progress=0.5,
            tasks_completed=5,
            tasks_total=10
        )
        
        assert progress.progress == 0.5
        assert progress.tasks_completed == 5
        assert progress.tasks_total == 10
    
    def test_phase_progress_validation_progress_range(self):
        """Test that progress must be between 0.0 and 1.0"""
        with pytest.raises(ValueError, match="Progress must be between 0.0 and 1.0"):
            PhaseProgress(phase=WorkflowPhase.PLANNING, progress=1.5)
        
        with pytest.raises(ValueError, match="Progress must be between 0.0 and 1.0"):
            PhaseProgress(phase=WorkflowPhase.PLANNING, progress=-0.1)
    
    def test_phase_progress_validation_task_counts(self):
        """Test task count validation"""
        with pytest.raises(ValueError, match="Task counts cannot be negative"):
            PhaseProgress(
                phase=WorkflowPhase.IMPLEMENTATION,
                tasks_completed=-1
            )
        
        with pytest.raises(ValueError, match="Completed tasks cannot exceed total tasks"):
            PhaseProgress(
                phase=WorkflowPhase.VALIDATION,
                tasks_completed=10,
                tasks_total=5
            )
    
    def test_is_started_property(self):
        """Test is_started property"""
        progress = PhaseProgress(phase=WorkflowPhase.CONSTITUTION)
        assert not progress.is_started
        
        progress.started_at = datetime.now()
        assert progress.is_started
    
    def test_is_completed_property(self):
        """Test is_completed property"""
        progress = PhaseProgress(phase=WorkflowPhase.CONSTITUTION)
        assert not progress.is_completed
        
        progress.completed_at = datetime.now()
        assert progress.is_completed
    
    def test_duration_seconds_not_started(self):
        """Test duration calculation when not started"""
        progress = PhaseProgress(phase=WorkflowPhase.CONSTITUTION)
        assert progress.duration_seconds is None
    
    def test_duration_seconds_in_progress(self):
        """Test duration calculation for in-progress phase"""
        progress = PhaseProgress(phase=WorkflowPhase.SPECIFICATION)
        progress.started_at = datetime.now() - timedelta(seconds=100)
        
        duration = progress.duration_seconds
        assert duration is not None
        assert 99 <= duration <= 101  # Allow small variance
    
    def test_duration_seconds_completed(self):
        """Test duration calculation for completed phase"""
        start_time = datetime.now() - timedelta(seconds=200)
        end_time = start_time + timedelta(seconds=150)
        
        progress = PhaseProgress(phase=WorkflowPhase.PLANNING)
        progress.started_at = start_time
        progress.completed_at = end_time
        
        assert progress.duration_seconds == 150
    
    def test_task_progress_property(self):
        """Test task-based progress calculation"""
        progress = PhaseProgress(
            phase=WorkflowPhase.IMPLEMENTATION,
            tasks_completed=7,
            tasks_total=10
        )
        assert progress.task_progress == 0.7
    
    def test_task_progress_no_tasks(self):
        """Test task progress when no tasks defined"""
        progress = PhaseProgress(phase=WorkflowPhase.VALIDATION)
        assert progress.task_progress == 0.0


class TestWorkflowTracker:
    """Tests for WorkflowTracker class"""
    
    def test_tracker_initialization(self):
        """Test WorkflowTracker initialization"""
        tracker = WorkflowTracker()
        
        # Should initialize progress for all phases
        assert len(tracker.phase_progress) == len(WorkflowPhase)
        
        for phase in WorkflowPhase:
            assert phase in tracker.phase_progress
            assert tracker.phase_progress[phase].phase == phase
    
    def test_set_phase_progress(self):
        """Test setting phase progress"""
        tracker = WorkflowTracker()
        
        tracker.set_phase_progress(
            WorkflowPhase.CONSTITUTION,
            progress=0.5,
            tasks_completed=3,
            tasks_total=6
        )
        
        progress = tracker.get_phase_progress(WorkflowPhase.CONSTITUTION)
        assert progress.progress == 0.5
        assert progress.tasks_completed == 3
        assert progress.tasks_total == 6
    
    def test_set_phase_progress_auto_complete(self):
        """Test that phase auto-completes at 100%"""
        tracker = WorkflowTracker()
        
        tracker.set_phase_progress(WorkflowPhase.SPECIFICATION, progress=1.0)
        
        progress = tracker.get_phase_progress(WorkflowPhase.SPECIFICATION)
        assert progress.is_completed
        assert progress.completed_at is not None
    
    def test_get_phase_progress_creates_if_missing(self):
        """Test that get_phase_progress creates progress if missing"""
        tracker = WorkflowTracker()
        tracker.phase_progress.clear()  # Clear all
        
        progress = tracker.get_phase_progress(WorkflowPhase.PLANNING)
        assert progress is not None
        assert progress.phase == WorkflowPhase.PLANNING
    
    def test_start_phase(self):
        """Test starting a phase"""
        tracker = WorkflowTracker()
        
        tracker.start_phase(WorkflowPhase.IMPLEMENTATION)
        
        progress = tracker.get_phase_progress(WorkflowPhase.IMPLEMENTATION)
        assert progress.is_started
        assert progress.started_at is not None
    
    def test_start_phase_idempotent(self):
        """Test that starting a phase multiple times keeps first timestamp"""
        tracker = WorkflowTracker()
        
        tracker.start_phase(WorkflowPhase.VALIDATION)
        first_start = tracker.get_phase_progress(WorkflowPhase.VALIDATION).started_at
        
        # Try to start again
        tracker.start_phase(WorkflowPhase.VALIDATION)
        second_start = tracker.get_phase_progress(WorkflowPhase.VALIDATION).started_at
        
        assert first_start == second_start
    
    def test_complete_phase(self):
        """Test completing a phase"""
        tracker = WorkflowTracker()
        
        tracker.complete_phase(WorkflowPhase.ARCHIVE)
        
        progress = tracker.get_phase_progress(WorkflowPhase.ARCHIVE)
        assert progress.is_completed
        assert progress.completed_at is not None
        assert progress.progress == 1.0
    
    def test_complete_phase_idempotent(self):
        """Test that completing a phase multiple times keeps first timestamp"""
        tracker = WorkflowTracker()
        
        tracker.complete_phase(WorkflowPhase.CONSTITUTION)
        first_complete = tracker.get_phase_progress(WorkflowPhase.CONSTITUTION).completed_at
        
        # Try to complete again
        tracker.complete_phase(WorkflowPhase.CONSTITUTION)
        second_complete = tracker.get_phase_progress(WorkflowPhase.CONSTITUTION).completed_at
        
        assert first_complete == second_complete
    
    def test_calculate_overall_progress_empty(self):
        """Test overall progress calculation with no progress"""
        tracker = WorkflowTracker()
        
        overall = tracker.calculate_overall_progress()
        assert overall == 0.0
    
    def test_calculate_overall_progress_partial(self):
        """Test overall progress calculation with partial progress"""
        tracker = WorkflowTracker()
        
        # Constitution: 100% (weight 0.20)
        tracker.set_phase_progress(WorkflowPhase.CONSTITUTION, 1.0)
        # Specification: 50% (weight 0.20)
        tracker.set_phase_progress(WorkflowPhase.SPECIFICATION, 0.5)
        # Planning: 0% (weight 0.15)
        # Implementation: 0% (weight 0.30)
        # Validation: 0% (weight 0.10)
        # Archive: 0% (weight 0.05)
        
        overall = tracker.calculate_overall_progress()
        expected = (1.0 * 0.20) + (0.5 * 0.20)
        assert abs(overall - expected) < 0.001
    
    def test_calculate_overall_progress_complete(self):
        """Test overall progress at 100%"""
        tracker = WorkflowTracker()
        
        for phase in WorkflowPhase:
            tracker.set_phase_progress(phase, 1.0)
        
        overall = tracker.calculate_overall_progress()
        assert abs(overall - 1.0) < 0.001
    
    def test_get_progress_summary(self):
        """Test progress summary generation"""
        tracker = WorkflowTracker()
        
        tracker.set_phase_progress(WorkflowPhase.CONSTITUTION, 1.0, 10, 10)
        tracker.complete_phase(WorkflowPhase.CONSTITUTION)
        tracker.set_phase_progress(WorkflowPhase.SPECIFICATION, 0.5, 5, 10)
        tracker.start_phase(WorkflowPhase.SPECIFICATION)
        
        summary = tracker.get_progress_summary()
        
        assert "Overall Progress:" in summary
        assert "Phase Progress:" in summary
        assert "constitution" in summary
        assert "specification" in summary
        assert "✓" in summary  # Completed marker
        assert "●" in summary  # Started marker
        assert "○" in summary  # Not started marker
    
    def test_get_progress_bar_empty(self):
        """Test progress bar at 0%"""
        tracker = WorkflowTracker()
        
        bar = tracker.get_progress_bar(width=10)
        assert "░░░░░░░░░░" in bar
        assert "0.0%" in bar
    
    def test_get_progress_bar_partial(self):
        """Test progress bar at 50%"""
        tracker = WorkflowTracker()
        
        for phase in WorkflowPhase:
            tracker.set_phase_progress(phase, 0.5)
        
        bar = tracker.get_progress_bar(width=10)
        assert "█████" in bar  # 50% filled
        assert "50.0%" in bar
    
    def test_get_progress_bar_complete(self):
        """Test progress bar at 100%"""
        tracker = WorkflowTracker()
        
        for phase in WorkflowPhase:
            tracker.set_phase_progress(phase, 1.0)
        
        bar = tracker.get_progress_bar(width=10)
        assert "██████████" in bar
        assert "100.0%" in bar
    
    def test_format_duration_seconds(self):
        """Test duration formatting for seconds"""
        result = WorkflowTracker._format_duration(45)
        assert result == "45s"
    
    def test_format_duration_minutes(self):
        """Test duration formatting for minutes"""
        result = WorkflowTracker._format_duration(180)  # 3 minutes
        assert result == "3.0m"
    
    def test_format_duration_hours(self):
        """Test duration formatting for hours"""
        result = WorkflowTracker._format_duration(7200)  # 2 hours
        assert result == "2.0h"
    
    def test_estimate_remaining_time_no_data(self):
        """Test time estimation with no completed phases"""
        tracker = WorkflowTracker()
        
        estimate = tracker.estimate_remaining_time(WorkflowPhase.CONSTITUTION)
        assert estimate is None
    
    def test_estimate_remaining_time_with_data(self):
        """Test time estimation with completed phases"""
        tracker = WorkflowTracker()
        
        # Complete constitution phase (took 100 seconds)
        const_progress = tracker.get_phase_progress(WorkflowPhase.CONSTITUTION)
        const_progress.started_at = datetime.now() - timedelta(seconds=100)
        tracker.complete_phase(WorkflowPhase.CONSTITUTION)
        
        # Complete specification phase (took 150 seconds)
        spec_progress = tracker.get_phase_progress(WorkflowPhase.SPECIFICATION)
        spec_progress.started_at = datetime.now() - timedelta(seconds=150)
        tracker.complete_phase(WorkflowPhase.SPECIFICATION)
        
        # Estimate remaining time from planning phase
        estimate = tracker.estimate_remaining_time(WorkflowPhase.PLANNING)
        
        # Average = (100 + 150) / 2 = 125 seconds per phase
        # Remaining phases: planning, implementation, validation, archive = 4 phases
        # Expected = 125 * 4 = 500 seconds
        assert estimate is not None
        assert abs(estimate - 500) < 10  # Allow small variance


class TestWorkflowTrackerIntegration:
    """Integration tests with workflow engine"""
    
    def test_tracker_with_workflow_progress(self):
        """Test tracker integration with workflow progress updates"""
        tracker = WorkflowTracker()
        
        # Simulate workflow progression
        tracker.start_phase(WorkflowPhase.CONSTITUTION)
        tracker.set_phase_progress(WorkflowPhase.CONSTITUTION, 0.5, 5, 10)
        tracker.set_phase_progress(WorkflowPhase.CONSTITUTION, 1.0, 10, 10)
        
        # Verify phase is completed
        progress = tracker.get_phase_progress(WorkflowPhase.CONSTITUTION)
        assert progress.is_completed
        assert progress.progress == 1.0
        
        # Check overall progress
        overall = tracker.calculate_overall_progress()
        assert overall == 0.20  # Constitution weight
    
    def test_full_workflow_tracking(self):
        """Test tracking through all workflow phases"""
        tracker = WorkflowTracker()
        
        phases = [
            WorkflowPhase.CONSTITUTION,
            WorkflowPhase.SPECIFICATION,
            WorkflowPhase.PLANNING,
            WorkflowPhase.IMPLEMENTATION,
            WorkflowPhase.VALIDATION,
            WorkflowPhase.ARCHIVE,
        ]
        
        for i, phase in enumerate(phases):
            tracker.start_phase(phase)
            tracker.set_phase_progress(phase, 1.0, 10, 10)
            
            # Check incremental progress
            overall = tracker.calculate_overall_progress()
            assert overall > 0.0
            
            if i == len(phases) - 1:
                # Last phase should complete workflow
                assert abs(overall - 1.0) < 0.001
        
        # Verify all phases completed
        for phase in phases:
            progress = tracker.get_phase_progress(phase)
            assert progress.is_completed
