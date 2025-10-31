"""
Unit tests for SpecificationManager.

Tests specification lifecycle management including CRUD operations,
validation integration, file persistence, and workflow integration.
"""

import json
import pytest
from pathlib import Path

from agoy.specifications.manager import (
    SpecificationManager,
    SpecificationManagerError,
    SpecificationNotFoundError,
    SpecificationExistsError,
    SpecificationValidationError,
)
from agoy.specifications.models import (
    Specification,
    SpecificationType,
    SpecificationStatus,
    Requirement,
    RequirementPriority,
    AcceptanceCriteria,
    SpecificationSection,
    DesignDocument,
)


@pytest.fixture
def temp_project_dir(tmp_path):
    """Create temporary project directory"""
    project_dir = tmp_path / "test_project"
    project_dir.mkdir()
    return project_dir


@pytest.fixture
def manager_with_validation(temp_project_dir):
    """Create specification manager with validation enabled"""
    return SpecificationManager(
        project_root=temp_project_dir,
        auto_validate=True,
    )


@pytest.fixture
def manager(temp_project_dir):
    """Create specification manager with validation disabled for easier testing"""
    return SpecificationManager(
        project_root=temp_project_dir,
        auto_validate=False,
    )


@pytest.fixture
def sample_requirements():
    """Create sample requirements (2 to avoid validation warnings)"""
    return [
        Requirement(
            id="REQ-001",
            description="User must be able to login with username and password",
            priority=RequirementPriority.MUST_HAVE,
            rationale="Authentication is critical for security and user management",
            acceptance_criteria=[
                AcceptanceCriteria(
                    scenario="Successful user login",
                    given="User has valid credentials in the system",
                    when="User submits login form with correct username and password",
                    then="User is authenticated and redirected to dashboard",
                )
            ],
        ),
        Requirement(
            id="REQ-002",
            description="System must log all authentication attempts for security audit",
            priority=RequirementPriority.SHOULD_HAVE,
            rationale="Security audit trail is important for compliance and threat detection",
            acceptance_criteria=[
                AcceptanceCriteria(
                    scenario="Authentication logging",
                    given="User attempts to login",
                    when="Login attempt is processed",
                    then="System logs timestamp, username, IP address, and result",
                )
            ],
        ),
    ]


@pytest.fixture
def sample_section():
    """Create sample section with sufficient word count"""
    return SpecificationSection(
        title="Authentication Flow",
        content="""The authentication system implements industry-standard OAuth 2.0 protocol with JWT tokens for secure user authentication.
        Users authenticate through a secure login form that validates credentials against the database using bcrypt password hashing.
        Upon successful authentication, the system generates a JWT access token valid for 15 minutes and a refresh token valid for 7 days.
        All authentication requests are encrypted using TLS 1.3 protocol to ensure maximum security during transmission.
        The system supports multi-factor authentication using TOTP (Time-based One-Time Password) for enhanced security measures.
        Failed login attempts are logged and monitored for potential security threats, with automatic account lockout after 5 failed attempts.
        Password reset functionality is provided through secure email verification with time-limited reset tokens.
        Session management includes automatic timeout after 30 minutes of inactivity to protect user accounts.""",
    )


class TestSpecificationManagerInit:
    """Test SpecificationManager initialization"""

    def test_init_creates_specs_directory(self, temp_project_dir):
        """Test that initialization creates specs directory"""
        manager = SpecificationManager(project_root=temp_project_dir)
        specs_dir = temp_project_dir / "agoy-specs"
        assert specs_dir.exists()
        assert specs_dir.is_dir()

    def test_init_with_auto_validate_enabled(self, temp_project_dir):
        """Test initialization with auto validation enabled"""
        manager = SpecificationManager(
            project_root=temp_project_dir,
            auto_validate=True,
        )
        assert manager.auto_validate is True

    def test_init_with_auto_validate_disabled(self, temp_project_dir):
        """Test initialization with auto validation disabled"""
        manager = SpecificationManager(
            project_root=temp_project_dir,
            auto_validate=False,
        )
        assert manager.auto_validate is False


class TestCreateSpecification:
    """Test specification creation"""

    def test_create_specification_success(self, manager, sample_requirements, sample_section):
        """Test creating specification with validation disabled"""
        spec = manager.create_specification(
            spec_id="SPEC-001",
            title="User Authentication",
            spec_type=SpecificationType.FEATURE,
            summary="User authentication feature with OAuth 2.0",
            authors=["John Doe"],
            requirements=sample_requirements,
            sections=[sample_section],
        )

        assert spec.id == "SPEC-001"
        assert spec.title == "User Authentication"
        assert spec.type == SpecificationType.FEATURE
        assert spec.status == SpecificationStatus.DRAFT
        assert len(spec.requirements) == 2
        assert len(spec.authors) == 1

    def test_create_specification_saves_to_file(
        self, manager, sample_requirements, sample_section, temp_project_dir
    ):
        """Test that created specification is saved to file"""
        spec = manager.create_specification(
            spec_id="SPEC-002",
            title="Test Spec",
            spec_type=SpecificationType.API,
            summary="API specification",
            authors=["Jane Doe"],
            requirements=sample_requirements,
            sections=[sample_section],
        )

        spec_file = temp_project_dir / "agoy-specs" / "SPEC-002" / "spec.json"
        assert spec_file.exists()

        # Verify file content
        with open(spec_file, "r") as f:
            data = json.load(f)
        assert data["id"] == "SPEC-002"
        assert data["title"] == "Test Spec"

    def test_create_specification_that_already_exists(self, manager, sample_requirements, sample_section):
        """Test creating specification that already exists"""
        # Create first specification
        manager.create_specification(
            spec_id="SPEC-003",
            title="Existing Spec",
            spec_type=SpecificationType.FEATURE,
            summary="Already exists",
            authors=["Test"],
            requirements=sample_requirements,
            sections=[sample_section],
        )

        # Try to create duplicate
        with pytest.raises(SpecificationExistsError):
            manager.create_specification(
                spec_id="SPEC-003",
                title="Duplicate",
                spec_type=SpecificationType.FEATURE,
                summary="Should fail",
                authors=["Test"],
                requirements=sample_requirements,
                sections=[sample_section],
            )

    def test_create_specification_with_design_document(
        self, manager, sample_requirements, sample_section
    ):
        """Test creating specification with design document"""
        design = DesignDocument(
            architecture_overview="System uses microservices architecture with event-driven communication pattern",
            components=[
                {"name": "API Gateway", "responsibility": "Route requests"},
                {"name": "Auth Service", "responsibility": "Handle authentication"},
            ],
            data_flow="User → Gateway → Services → Database",
            technology_stack={"backend": "Python", "database": "PostgreSQL"},
        )

        spec = manager.create_specification(
            spec_id="SPEC-004",
            title="Architecture Spec",
            spec_type=SpecificationType.ARCHITECTURE,
            summary="System architecture",
            authors=["Architect"],
            requirements=sample_requirements,
            sections=[sample_section],
            design=design,
        )

        assert spec.design is not None
        assert len(spec.design.components) == 2


class TestGetSpecification:
    """Test specification retrieval"""

    def test_get_existing_specification(self, manager, sample_requirements, sample_section):
        """Test retrieving existing specification"""
        # Create specification
        created_spec = manager.create_specification(
            spec_id="SPEC-005",
            title="Get Test",
            spec_type=SpecificationType.FEATURE,
            summary="Testing get operation",
            authors=["Tester"],
            requirements=sample_requirements,
            sections=[sample_section],
        )

        # Retrieve specification
        retrieved_spec = manager.get_specification("SPEC-005")

        assert retrieved_spec.id == created_spec.id
        assert retrieved_spec.title == created_spec.title
        assert len(retrieved_spec.requirements) == len(created_spec.requirements)

    def test_get_nonexistent_specification(self, manager):
        """Test retrieving specification that doesn't exist"""
        with pytest.raises(SpecificationNotFoundError):
            manager.get_specification("NONEXISTENT")


class TestUpdateSpecification:
    """Test specification updates"""

    def test_update_specification_title(self, manager, sample_requirements, sample_section):
        """Test updating specification title"""
        # Create specification
        manager.create_specification(
            spec_id="SPEC-006",
            title="Original Title",
            spec_type=SpecificationType.FEATURE,
            summary="Update test",
            authors=["Author"],
            requirements=sample_requirements,
            sections=[sample_section],
        )

        # Update title
        updated_spec = manager.update_specification(
            spec_id="SPEC-006",
            updates={"title": "Updated Title"},
        )

        assert updated_spec.title == "Updated Title"

        # Verify persistence
        retrieved_spec = manager.get_specification("SPEC-006")
        assert retrieved_spec.title == "Updated Title"

    def test_update_nonexistent_specification(self, manager):
        """Test updating specification that doesn't exist"""
        with pytest.raises(SpecificationNotFoundError):
            manager.update_specification(
                spec_id="NONEXISTENT",
                updates={"title": "New Title"},
            )


class TestDeleteSpecification:
    """Test specification deletion"""

    def test_delete_specification_with_archive(self, manager, sample_requirements, sample_section):
        """Test deleting specification with archival"""
        manager.create_specification(
            spec_id="SPEC-008",
            title="Delete Test",
            spec_type=SpecificationType.FEATURE,
            summary="Deletion test",
            authors=["Author"],
            requirements=sample_requirements,
            sections=[sample_section],
        )

        result = manager.delete_specification("SPEC-008", archive=True)
        assert result is True

        # Specification should still exist but be archived
        spec = manager.get_specification("SPEC-008")
        assert spec.status == SpecificationStatus.ARCHIVED

    def test_delete_nonexistent_specification(self, manager):
        """Test deleting specification that doesn't exist"""
        with pytest.raises(SpecificationNotFoundError):
            manager.delete_specification("NONEXISTENT")


class TestListSpecifications:
    """Test specification listing"""

    def test_list_all_specifications(self, manager, sample_requirements, sample_section):
        """Test listing all specifications"""
        # Create multiple specifications
        for i in range(3):
            manager.create_specification(
                spec_id=f"SPEC-{10+i}",
                title=f"Spec {i}",
                spec_type=SpecificationType.FEATURE,
                summary=f"Summary {i}",
                authors=["Author"],
                requirements=sample_requirements,
                sections=[sample_section],
            )

        specs = manager.list_specifications()
        assert len(specs) == 3

    def test_list_specifications_by_type(self, manager, sample_requirements, sample_section):
        """Test listing specifications filtered by type"""
        manager.create_specification(
            spec_id="SPEC-13",
            title="Feature Spec",
            spec_type=SpecificationType.FEATURE,
            summary="Feature",
            authors=["Author"],
            requirements=sample_requirements,
            sections=[sample_section],
        )
        manager.create_specification(
            spec_id="SPEC-14",
            title="API Spec",
            spec_type=SpecificationType.API,
            summary="API",
            authors=["Author"],
            requirements=sample_requirements,
            sections=[sample_section],
        )

        feature_specs = manager.list_specifications(spec_type=SpecificationType.FEATURE)
        assert len(feature_specs) == 1
        assert feature_specs[0].type == SpecificationType.FEATURE


class TestSearchSpecifications:
    """Test specification search"""

    def test_search_by_title(self, manager, sample_requirements, sample_section):
        """Test searching specifications by title"""
        manager.create_specification(
            spec_id="SPEC-16",
            title="Authentication System",
            spec_type=SpecificationType.FEATURE,
            summary="Auth feature",
            authors=["Author"],
            requirements=sample_requirements,
            sections=[sample_section],
        )

        results = manager.search_specifications("Authentication")
        assert len(results) == 1
        assert results[0].id == "SPEC-16"


class TestStatistics:
    """Test specification statistics"""

    def test_get_statistics_empty(self, manager):
        """Test getting statistics with no specifications"""
        stats = manager.get_statistics()
        assert stats["total"] == 0
        assert stats["total_requirements"] == 0

    def test_get_statistics_with_specifications(self, manager, sample_requirements, sample_section):
        """Test getting statistics with specifications"""
        for i in range(2):
            manager.create_specification(
                spec_id=f"SPEC-{19+i}",
                title=f"Stats Test {i}",
                spec_type=SpecificationType.FEATURE,
                summary="Statistics",
                authors=["Author A"],
                requirements=sample_requirements,
                sections=[sample_section],
            )

        stats = manager.get_statistics()
        assert stats["total"] == 2
        assert stats["total_requirements"] == 4  # 2 specs * 2 requirements each


class TestWorkflowIntegration:
    """Test workflow integration"""

    def test_integrate_with_workflow_specification_phase(
        self, manager, sample_requirements, sample_section
    ):
        """Test workflow integration in specification phase"""
        manager.create_specification(
            spec_id="SPEC-21",
            title="Workflow Test",
            spec_type=SpecificationType.FEATURE,
            summary="Integration",
            authors=["Author"],
            requirements=sample_requirements,
            sections=[sample_section],
        )

        result = manager.integrate_with_workflow("SPEC-21", "specification")
        assert result is True

        spec = manager.get_specification("SPEC-21")
        assert spec.status == SpecificationStatus.REVIEW
