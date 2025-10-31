"""
Tests for Workflow Integration

Tests the integration between workflow engine and Phase 1 modules.
"""

import pytest
from pathlib import Path

from agoy.workflow import (
    WorkflowEngine,
    WorkflowPhase,
    WorkflowIntegration,
)


class TestWorkflowIntegration:
    """Test workflow integration with Phase 1 modules"""
    
    @pytest.fixture
    def project_path(self, tmp_path):
        """Create a temporary project directory"""
        project = tmp_path / "test_project"
        project.mkdir()
        return project
    
    @pytest.fixture
    def integration(self, project_path):
        """Create a workflow integration instance"""
        return WorkflowIntegration(project_path)
    
    def test_integration_initialization(self, integration, project_path):
        """Test that integration initializes correctly"""
        assert integration.project_path == project_path
        assert integration.constitution_engine is not None
        assert integration.change_manager is not None
        assert integration.project_manager is not None
    
    def test_constitution_phase_handler(self, integration, project_path):
        """Test constitution phase handler"""
        context = {}
        result = integration.on_enter_constitution_phase(context)
        
        assert result["phase"] == "constitution"
        assert "actions_available" in result
        assert "create_constitution" in result["actions_available"]
        assert "prerequisites" in result
        assert result["constitution_exists"] == False  # No constitution yet
    
    def test_constitution_phase_with_existing_file(self, integration, project_path):
        """Test constitution phase handler with existing constitution"""
        # Create a constitution file
        const_file = project_path / "agoy-constitution.yaml"
        const_file.write_text("project_name: Test\ngovernance_model: startup")
        
        context = {}
        result = integration.on_enter_constitution_phase(context)
        
        assert result["constitution_exists"] == True
    
    def test_specification_phase_handler(self, integration, project_path):
        """Test specification phase handler"""
        context = {}
        result = integration.on_enter_specification_phase(context)
        
        assert result["phase"] == "specification"
        assert "actions_available" in result
        assert "create_spec" in result["actions_available"]
        assert result["spec_count"] == 0  # No specs yet
    
    def test_specification_phase_with_specs(self, integration, project_path):
        """Test specification phase handler with existing specs"""
        # Create specs directory and files using SpecificationManager
        from agoy.specifications.manager import SpecificationManager
        from agoy.specifications.models import Specification, SpecificationType, SpecificationSection
        
        manager = SpecificationManager(project_path, auto_validate=False)
        
        # Create two simple specs
        manager.create_specification(
            spec_id="SPEC-001",
            title="Feature 1",
            spec_type=SpecificationType.FEATURE,
            summary="Test feature 1",
            authors=["Test"],
            sections=[SpecificationSection(title="Overview", content="Test content for feature 1 specification")]
        )
        manager.create_specification(
            spec_id="SPEC-002",
            title="Feature 2",
            spec_type=SpecificationType.FEATURE,
            summary="Test feature 2",
            authors=["Test"],
            sections=[SpecificationSection(title="Overview", content="Test content for feature 2 specification")]
        )
        
        context = {}
        result = integration.on_enter_specification_phase(context)
        
        assert result["spec_count"] == 2
        assert len(result["specifications"]) == 2
    
    def test_planning_phase_handler(self, integration):
        """Test planning phase handler"""
        context = {}
        result = integration.on_enter_planning_phase(context)
        
        assert result["phase"] == "planning"
        assert "actions_available" in result
        assert "create_implementation_plan" in result["actions_available"]
    
    def test_implementation_phase_handler(self, integration, project_path):
        """Test implementation phase handler"""
        context = {}
        result = integration.on_enter_implementation_phase(context)
        
        assert result["phase"] == "implementation"
        assert "actions_available" in result
        assert "create_change" in result["actions_available"]
        assert result["active_change_count"] == 0  # No changes yet
    
    def test_implementation_phase_with_changes(self, integration, project_path):
        """Test implementation phase handler with active changes"""
        # Create changes directory with some active changes
        changes_dir = project_path / "agoy-changes" / "active"
        changes_dir.mkdir(parents=True, exist_ok=True)
        (changes_dir / "change1").mkdir()
        (changes_dir / "change2").mkdir()
        
        context = {}
        result = integration.on_enter_implementation_phase(context)
        
        assert result["active_change_count"] == 2
        assert "change1" in result["active_changes"]
        assert "change2" in result["active_changes"]
    
    def test_validation_phase_handler(self, integration):
        """Test validation phase handler"""
        context = {}
        result = integration.on_enter_validation_phase(context)
        
        assert result["phase"] == "validation"
        assert "actions_available" in result
        assert "validate_changes" in result["actions_available"]
    
    def test_archive_phase_handler(self, integration):
        """Test archive phase handler"""
        context = {"validation_passed": True}
        result = integration.on_enter_archive_phase(context)
        
        assert result["phase"] == "archive"
        assert "actions_available" in result
        assert "archive_changes" in result["actions_available"]
    
    def test_get_phase_handler(self, integration):
        """Test getting phase handlers"""
        # Test all phases have handlers
        for phase in WorkflowPhase:
            handler = integration.get_phase_handler(phase)
            assert handler is not None
            assert callable(handler)
    
    def test_create_constitution_helper(self, integration, project_path):
        """Test creating constitution through integration"""
        constitution = integration.create_constitution_for_project(
            project_name="Test Project",
            governance_model="startup",
            programming_languages=["python", "javascript"]
        )
        
        assert constitution is not None
        assert constitution.project_name == "Test Project"
        assert constitution.governance_model.value == "startup"
        
        # Check file was created
        const_file = project_path / "agoy-constitution.yaml"
        assert const_file.exists()
    
    def test_create_change_proposal_helper(self, integration, project_path):
        """Test creating change proposal through integration"""
        # Ensure changes directory exists
        (project_path / "agoy-changes").mkdir(exist_ok=True)
        
        change = integration.create_change_proposal(
            change_id="test-change",
            title="Test Change",
            why="This is a comprehensive explanation of why this change is needed for testing integration functionality.",
            what="This change will test the implementation of the workflow integration module and ensure proper operation.",
            change_type="feature",
            impact_level="medium",
            created_by="test_user"
        )
        
        assert change is not None
        assert change.change_id == "test-change"
        assert change.title == "Test Change"


class TestWorkflowEngineWithIntegration:
    """Test workflow engine with integration enabled"""
    
    @pytest.fixture
    def project_path(self, tmp_path):
        """Create a temporary project directory"""
        project = tmp_path / "test_project"
        project.mkdir()
        return project
    
    @pytest.fixture
    def engine(self, project_path):
        """Create a workflow engine"""
        return WorkflowEngine(project_path)
    
    def test_initialize_with_integration(self, engine):
        """Test initializing workflow with integration"""
        workflow = engine.initialize(with_integration=True)
        
        assert workflow is not None
        assert workflow.integration is not None
        assert isinstance(workflow.integration, WorkflowIntegration)
    
    def test_initialize_without_integration(self, engine):
        """Test initializing workflow without integration"""
        workflow = engine.initialize(with_integration=False)
        
        assert workflow is not None
        assert workflow.integration is None
    
    def test_phase_transition_calls_integration(self, engine, project_path):
        """Test that phase transitions call integration handlers"""
        workflow = engine.initialize(with_integration=True)
        
        # Transition to specification phase
        workflow.start_specification()
        
        # Check that integration info was stored in context
        assert "specification_info" in workflow.context.metadata
        spec_info = workflow.context.metadata["specification_info"]
        assert spec_info["phase"] == "specification"
        assert "actions_available" in spec_info
    
    def test_multiple_phase_transitions_with_integration(self, engine):
        """Test multiple phase transitions with integration"""
        workflow = engine.initialize(with_integration=True)
        
        # Progress through multiple phases
        workflow.start_specification()
        workflow.start_planning()
        workflow.start_implementation()
        
        # Check that all phase info is stored
        assert "specification_info" in workflow.context.metadata
        assert "planning_info" in workflow.context.metadata
        assert "implementation_info" in workflow.context.metadata
        
        # Verify we're in implementation phase
        assert workflow.get_current_phase() == WorkflowPhase.IMPLEMENTATION
        
        # Check implementation info
        impl_info = workflow.context.metadata["implementation_info"]
        assert impl_info["phase"] == "implementation"
        assert impl_info["active_change_count"] == 0  # No changes created yet


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
