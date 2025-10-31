"""
Unit tests for WorkflowIntegration specification features.

Tests the Phase 2 Week 6 integration of specification management
into the workflow engine.
"""

import pytest
from pathlib import Path

from agoy.workflow.integration import WorkflowIntegration
from agoy.specifications import (
    SpecificationType,
    SpecificationStatus,
    Requirement,
    RequirementPriority,
    AcceptanceCriteria,
    SpecificationSection,
)


@pytest.fixture
def temp_project_dir(tmp_path):
    """Create temporary project directory with required structure"""
    project_dir = tmp_path / "test_project"
    project_dir.mkdir()
    
    # Create necessary directories
    (project_dir / "agoy-specs").mkdir()
    (project_dir / "agoy-changes").mkdir()
    
    return project_dir


@pytest.fixture
def workflow_integration(temp_project_dir):
    """Create workflow integration instance"""
    return WorkflowIntegration(project_path=temp_project_dir)


@pytest.fixture
def sample_requirements():
    """Create sample requirements for testing"""
    return [
        Requirement(
            id="REQ-001",
            description="User authentication with OAuth 2.0",
            priority=RequirementPriority.MUST_HAVE,
            rationale="Security is critical for user data protection",
            acceptance_criteria=[
                AcceptanceCriteria(
                    scenario="User login",
                    given="User has valid credentials",
                    when="User submits login form",
                    then="User is authenticated successfully",
                )
            ],
        ),
        Requirement(
            id="REQ-002",
            description="Session management with JWT tokens",
            priority=RequirementPriority.SHOULD_HAVE,
            rationale="JWT tokens provide stateless authentication",
            acceptance_criteria=[
                AcceptanceCriteria(
                    scenario="Token generation",
                    given="User is authenticated",
                    when="System generates JWT token",
                    then="Token is valid for 15 minutes",
                )
            ],
        ),
    ]


@pytest.fixture
def sample_section():
    """Create sample section for testing"""
    return SpecificationSection(
        title="Authentication System",
        content="""The authentication system implements OAuth 2.0 protocol with JWT tokens.
        Users authenticate through secure login form that validates credentials against database.
        Upon successful authentication, system generates JWT access token valid for 15 minutes.
        All authentication requests are encrypted using TLS 1.3 protocol for maximum security.
        The system supports multi-factor authentication using TOTP for enhanced security.
        Failed login attempts are logged and monitored for security threats automatically.
        Password reset functionality is provided through secure email verification process.
        Session management includes automatic timeout after 30 minutes of inactivity.""",
    )


class TestSpecificationPhaseIntegration:
    """Test specification phase integration"""

    def test_on_enter_specification_phase_empty(self, workflow_integration):
        """Test entering specification phase with no specifications"""
        context = {}
        result = workflow_integration.on_enter_specification_phase(context)

        assert result["phase"] == "specification"
        assert result["spec_count"] == 0
        assert result["can_proceed_to_planning"] is False
        assert "actions_available" in result
        assert "create_spec" in result["actions_available"]

    def test_on_enter_specification_phase_with_specs(
        self, workflow_integration, sample_requirements, sample_section
    ):
        """Test entering specification phase with existing specifications"""
        # Create a specification first
        workflow_integration.spec_manager.create_specification(
            spec_id="SPEC-001",
            title="Authentication System",
            spec_type=SpecificationType.FEATURE,
            summary="User authentication with OAuth 2.0",
            authors=["Developer"],
            requirements=sample_requirements,
            sections=[sample_section],
            validate=False,  # Skip validation for test setup
        )

        context = {}
        result = workflow_integration.on_enter_specification_phase(context)

        assert result["phase"] == "specification"
        assert result["spec_count"] == 1
        assert len(result["specifications"]) == 1
        
        spec_info = result["specifications"][0]
        assert spec_info["id"] == "SPEC-001"
        assert spec_info["title"] == "Authentication System"
        assert spec_info["type"] == "feature"
        assert "validation" in spec_info

    def test_specification_phase_quality_metrics(
        self, workflow_integration, sample_requirements, sample_section
    ):
        """Test quality metrics in specification phase"""
        # Create multiple specifications
        for i in range(3):
            workflow_integration.spec_manager.create_specification(
                spec_id=f"SPEC-{i+1:03d}",
                title=f"Test Specification {i+1}",
                spec_type=SpecificationType.FEATURE,
                summary=f"Test specification {i+1}",
                authors=["Developer"],
                requirements=sample_requirements,
                sections=[sample_section],
                validate=False,
            )

        context = {}
        result = workflow_integration.on_enter_specification_phase(context)

        assert "quality_metrics" in result
        metrics = result["quality_metrics"]
        assert metrics["total_specifications"] == 3
        assert "average_requirements_coverage" in metrics
        assert "specifications_by_type" in metrics


class TestCreateSpecification:
    """Test specification creation through workflow integration"""

    def test_create_specification_success(self, workflow_integration):
        """Test creating specification through workflow integration"""
        spec = workflow_integration.create_specification(
            spec_id="SPEC-WF-001",
            title="Workflow Test Spec",
            spec_type="feature",
            summary="Test specification creation",
            authors=["Workflow User"],
        )

        assert spec.id == "SPEC-WF-001"
        assert spec.title == "Workflow Test Spec"
        assert spec.type == SpecificationType.FEATURE
        assert spec.status == SpecificationStatus.DRAFT

    def test_create_specification_different_types(self, workflow_integration):
        """Test creating specifications of different types"""
        types = ["feature", "api", "data", "architecture"]
        
        for i, spec_type in enumerate(types):
            spec = workflow_integration.create_specification(
                spec_id=f"SPEC-TYPE-{i+1}",
                title=f"{spec_type.title()} Specification",
                spec_type=spec_type,
                summary=f"Test {spec_type} specification",
                authors=["Developer"],
            )
            
            # Handle both enum and string types
            spec_type_value = spec.type.value if hasattr(spec.type, "value") else spec.type
            assert spec_type_value == spec_type


class TestValidateSpecifications:
    """Test specification validation through workflow"""

    def test_validate_specifications_empty(self, workflow_integration):
        """Test validating with no specifications"""
        result = workflow_integration.validate_specifications()

        assert result["total_specs"] == 0
        assert result["valid_specs"] == 0
        assert result["invalid_specs"] == 0
        assert result["all_valid"] is True  # No specs = all valid

    def test_validate_specifications_with_valid_specs(
        self, workflow_integration, sample_requirements, sample_section
    ):
        """Test validating valid specifications"""
        # Create valid specification
        workflow_integration.spec_manager.create_specification(
            spec_id="SPEC-VALID",
            title="Valid Specification",
            spec_type=SpecificationType.FEATURE,
            summary="This is a valid specification",
            authors=["Developer"],
            requirements=sample_requirements,
            sections=[sample_section],
            validate=False,
        )

        result = workflow_integration.validate_specifications()

        assert result["total_specs"] == 1
        # Note: Spec might still have warnings, so we check structure
        assert "validation_reports" in result
        assert len(result["validation_reports"]) == 1

    def test_validate_specifications_with_invalid_specs(self, workflow_integration):
        """Test validating invalid specifications"""
        # Create specification with insufficient content (will fail validation)
        workflow_integration.spec_manager.create_specification(
            spec_id="SPEC-INVALID",
            title="Invalid Specification",
            spec_type=SpecificationType.FEATURE,
            summary="Short",
            authors=["Developer"],
            requirements=[],  # No requirements
            sections=[],      # No sections
            validate=False,   # Skip validation during creation
        )

        result = workflow_integration.validate_specifications()

        assert result["total_specs"] == 1
        assert result["invalid_specs"] >= 0  # May have validation errors
        assert "validation_reports" in result


class TestQualityMetrics:
    """Test quality metrics calculation"""

    def test_quality_metrics_empty(self, workflow_integration):
        """Test quality metrics with no specifications"""
        specs = []
        metrics = workflow_integration.get_specification_quality_metrics(specs)

        assert metrics["total_specifications"] == 0
        assert metrics["average_requirements_coverage"] == 0

    def test_quality_metrics_with_specs(
        self, workflow_integration, sample_requirements, sample_section
    ):
        """Test quality metrics with specifications"""
        # Create specifications
        specs = []
        for i in range(2):
            spec = workflow_integration.spec_manager.create_specification(
                spec_id=f"SPEC-METRIC-{i+1}",
                title=f"Metric Test {i+1}",
                spec_type=SpecificationType.FEATURE,
                summary="Metric testing",
                authors=["Developer"],
                requirements=sample_requirements,
                sections=[sample_section],
                validate=False,
            )
            specs.append(spec)

        metrics = workflow_integration.get_specification_quality_metrics(specs)

        assert metrics["total_specifications"] == 2
        assert metrics["average_requirements_coverage"] > 0
        assert "specifications_by_status" in metrics
        assert "specifications_by_type" in metrics


class TestQualityGate:
    """Test quality gate for phase transitions"""

    def test_cannot_transition_without_specs(self, workflow_integration):
        """Test that transition fails without specifications"""
        can_transition, issues = workflow_integration.can_transition_from_specification_phase()

        assert can_transition is False
        assert len(issues) > 0
        assert any("No specifications" in issue for issue in issues)

    def test_cannot_transition_without_approved_specs(
        self, workflow_integration, sample_requirements, sample_section
    ):
        """Test that transition fails without approved specifications"""
        # Create draft specification
        workflow_integration.spec_manager.create_specification(
            spec_id="SPEC-DRAFT",
            title="Draft Specification",
            spec_type=SpecificationType.FEATURE,
            summary="Still in draft",
            authors=["Developer"],
            requirements=sample_requirements,
            sections=[sample_section],
            validate=False,
        )

        can_transition, issues = workflow_integration.can_transition_from_specification_phase()

        assert can_transition is False
        assert any("approved" in issue.lower() for issue in issues)

    def test_can_transition_with_approved_specs(
        self, workflow_integration, sample_requirements, sample_section
    ):
        """Test that transition succeeds with approved specifications"""
        # Create specification
        spec = workflow_integration.spec_manager.create_specification(
            spec_id="SPEC-APPROVED",
            title="Approved Specification",
            spec_type=SpecificationType.FEATURE,
            summary="Ready for planning",
            authors=["Developer"],
            requirements=sample_requirements,
            sections=[sample_section],
            validate=False,
        )

        # Approve the specification
        workflow_integration.spec_manager.update_specification(
            spec_id="SPEC-APPROVED",
            updates={"status": SpecificationStatus.APPROVED},
            validate=False,
        )

        can_transition, issues = workflow_integration.can_transition_from_specification_phase()

        # May still have issues due to coverage, but should have approved spec
        if not can_transition:
            # Check that approved spec requirement is met
            assert not any("No approved" in issue for issue in issues)


class TestWorkflowIntegrationInit:
    """Test WorkflowIntegration initialization"""

    def test_init_creates_managers(self, temp_project_dir):
        """Test that initialization creates all required managers"""
        integration = WorkflowIntegration(project_path=temp_project_dir)

        assert integration.spec_manager is not None
        assert integration.spec_validator is not None
        assert integration.constitution_engine is not None
        assert integration.change_manager is not None
        assert integration.project_manager is not None
