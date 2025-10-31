"""
Tests for Workflow Engine

Tests the workflow state machine, transitions, and validations.
"""

import pytest
from pathlib import Path
from datetime import datetime

from agoy.workflow import (
    AgoyWorkflow,
    WorkflowEngine,
    WorkflowPhase,
    WorkflowContext,
    WorkflowValidator,
)


class TestWorkflowPhases:
    """Test workflow phase definitions"""
    
    def test_workflow_phases_exist(self):
        """Test that all expected phases are defined"""
        expected_phases = {
            "constitution",
            "specification", 
            "planning",
            "implementation",
            "validation",
            "archive"
        }
        actual_phases = {phase.value for phase in WorkflowPhase}
        assert actual_phases == expected_phases


class TestAgoyWorkflow:
    """Test the AgoyWorkflow state machine"""
    
    @pytest.fixture
    def context(self, tmp_path):
        """Create a workflow context"""
        return WorkflowContext(project_path=str(tmp_path))
    
    @pytest.fixture
    def workflow(self, context):
        """Create a workflow instance"""
        return AgoyWorkflow(context)
    
    def test_initial_state(self, workflow):
        """Test that workflow starts in constitution phase"""
        assert workflow.current_state.id == "constitution"
        assert workflow.get_current_phase() == WorkflowPhase.CONSTITUTION
    
    def test_constitution_to_specification_transition(self, workflow):
        """Test transition from constitution to specification"""
        workflow.start_specification()
        assert workflow.current_state.id == "specification"
        assert workflow.get_current_phase() == WorkflowPhase.SPECIFICATION
    
    def test_full_forward_workflow(self, workflow):
        """Test complete workflow progression"""
        # Start in constitution
        assert workflow.get_current_phase() == WorkflowPhase.CONSTITUTION
        
        # Progress through all phases
        workflow.start_specification()
        assert workflow.get_current_phase() == WorkflowPhase.SPECIFICATION
        
        workflow.start_planning()
        assert workflow.get_current_phase() == WorkflowPhase.PLANNING
        
        workflow.start_implementation()
        assert workflow.get_current_phase() == WorkflowPhase.IMPLEMENTATION
        
        workflow.start_validation()
        assert workflow.get_current_phase() == WorkflowPhase.VALIDATION
        
        workflow.complete()
        assert workflow.get_current_phase() == WorkflowPhase.ARCHIVE
    
    def test_backward_transitions(self, workflow):
        """Test that we can go back to previous phases"""
        # Move to planning phase
        workflow.start_specification()
        workflow.start_planning()
        assert workflow.get_current_phase() == WorkflowPhase.PLANNING
        
        # Go back to specification
        workflow.revise_specification()
        assert workflow.get_current_phase() == WorkflowPhase.SPECIFICATION
        
        # Move forward again
        workflow.start_planning()
        workflow.start_implementation()
        assert workflow.get_current_phase() == WorkflowPhase.IMPLEMENTATION
        
        # Go back to planning
        workflow.revise_planning()
        assert workflow.get_current_phase() == WorkflowPhase.PLANNING
    
    def test_state_tracking(self, workflow):
        """Test that states are tracked correctly"""
        workflow.start_specification()
        
        # Check that state was created
        spec_state = workflow.get_state(WorkflowPhase.SPECIFICATION)
        assert spec_state is not None
        assert spec_state.phase == WorkflowPhase.SPECIFICATION
        assert isinstance(spec_state.started_at, datetime)
    
    def test_progress_tracking(self, workflow):
        """Test progress tracking within phases"""
        workflow.start_specification()
        
        # Update progress
        workflow.update_progress(
            WorkflowPhase.SPECIFICATION,
            progress=0.5,
            tasks_completed=5,
            tasks_total=10
        )
        
        # Check progress
        spec_state = workflow.get_state(WorkflowPhase.SPECIFICATION)
        assert spec_state.progress == 0.5
        assert spec_state.tasks_completed == 5
        assert spec_state.tasks_total == 10
    
    def test_transition_history(self, workflow):
        """Test that transitions are recorded"""
        workflow.start_specification()
        workflow.start_planning()
        
        # Should have 2 transitions recorded
        assert len(workflow.transitions_history) >= 2
        
        # Last transition should be to planning
        last_transition = workflow.transitions_history[-1]
        assert last_transition.to_phase == WorkflowPhase.PLANNING
    
    def test_workflow_report(self, workflow):
        """Test generating workflow report"""
        workflow.start_specification()
        workflow.update_progress(WorkflowPhase.SPECIFICATION, 0.75)
        
        report = workflow.generate_report()
        
        assert report.current_phase == WorkflowPhase.SPECIFICATION
        assert report.overall_progress > 0
        assert isinstance(report.started_at, datetime)
        assert len(report.transitions) > 0


class TestWorkflowValidator:
    """Test workflow validation"""
    
    @pytest.fixture
    def tmp_project(self, tmp_path):
        """Create a temporary project directory"""
        return tmp_path / "test_project"
    
    @pytest.fixture
    def validator(self, tmp_project):
        """Create a validator instance"""
        return WorkflowValidator(tmp_project)
    
    def test_valid_transition(self, validator):
        """Test validation of valid transitions"""
        result = validator.validate_transition(
            WorkflowPhase.CONSTITUTION,
            WorkflowPhase.SPECIFICATION
        )
        assert result.valid is True
        assert len(result.errors) == 0
    
    def test_invalid_transition(self, validator):
        """Test validation of invalid transitions"""
        result = validator.validate_transition(
            WorkflowPhase.CONSTITUTION,
            WorkflowPhase.IMPLEMENTATION  # Can't skip phases
        )
        assert result.valid is False
        assert len(result.errors) > 0
    
    def test_backward_transition_validation(self, validator):
        """Test that backward transitions are validated"""
        # Planning can go back to specification
        result = validator.validate_transition(
            WorkflowPhase.PLANNING,
            WorkflowPhase.SPECIFICATION
        )
        assert result.valid is True
    
    def test_prerequisite_validation_missing_project(self, validator, tmp_project):
        """Test validation when project doesn't exist"""
        # Project doesn't exist yet
        result = validator.validate_phase_prerequisites(WorkflowPhase.CONSTITUTION)
        assert result.valid is False
        assert any("PROJECT_NOT_FOUND" in err.code for err in result.errors)
    
    def test_prerequisite_validation_missing_constitution(self, validator, tmp_project):
        """Test validation when constitution is missing"""
        # Create project but no constitution
        tmp_project.mkdir(parents=True)
        
        result = validator.validate_phase_prerequisites(WorkflowPhase.SPECIFICATION)
        assert result.valid is False
        assert any("CONSTITUTION_MISSING" in err.code for err in result.errors)
    
    def test_prerequisite_validation_with_constitution(self, validator, tmp_project):
        """Test validation when constitution exists"""
        # Create project with constitution
        tmp_project.mkdir(parents=True)
        constitution_file = tmp_project / "agoy-constitution.md"
        constitution_file.write_text("# Constitution")
        
        result = validator.validate_phase_prerequisites(WorkflowPhase.SPECIFICATION)
        assert result.valid is True
        assert len(result.errors) == 0


class TestWorkflowEngine:
    """Test the WorkflowEngine"""
    
    @pytest.fixture
    def engine(self, tmp_path):
        """Create a workflow engine"""
        project_path = tmp_path / "test_project"
        project_path.mkdir(parents=True)
        return WorkflowEngine(project_path)
    
    def test_initialize_workflow(self, engine):
        """Test initializing a new workflow"""
        workflow = engine.initialize()
        
        assert isinstance(workflow, AgoyWorkflow)
        assert workflow.get_current_phase() == WorkflowPhase.CONSTITUTION
        assert engine.workflow is workflow
    
    def test_workflow_context(self, engine):
        """Test that workflow has correct context"""
        workflow = engine.initialize()
        
        assert workflow.context.project_path == str(engine.project_path)
        assert workflow.context.current_phase == WorkflowPhase.CONSTITUTION


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
