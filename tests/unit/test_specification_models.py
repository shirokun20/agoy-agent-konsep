"""
Unit tests for specification models.

Tests cover all models, enums, validators, and properties.
"""

import pytest
from datetime import datetime
from pydantic import ValidationError

from agoy.specifications.models import (
    AcceptanceCriteria,
    DesignDocument,
    Requirement,
    RequirementPriority,
    Specification,
    SpecificationSection,
    SpecificationStatus,
    SpecificationType,
)


# ===== Acceptance Criteria Tests =====


class TestAcceptanceCriteria:
    """Test AcceptanceCriteria model."""

    def test_valid_acceptance_criteria(self):
        """Test creating valid acceptance criteria."""
        ac = AcceptanceCriteria(
            scenario="User login",
            given="user has valid credentials",
            when="user submits login form",
            then="user is redirected to dashboard",
        )
        assert ac.scenario == "User login"
        assert ac.given == "user has valid credentials"
        assert ac.when == "user submits login form"
        assert ac.then == "user is redirected to dashboard"

    def test_acceptance_criteria_validation(self):
        """Test validation of empty fields."""
        with pytest.raises(ValidationError) as exc_info:
            AcceptanceCriteria(
                scenario="",
                given="something",
                when="something",
                then="something",
            )
        assert "Field cannot be empty" in str(exc_info.value)

    def test_acceptance_criteria_strip_whitespace(self):
        """Test that whitespace is stripped."""
        ac = AcceptanceCriteria(
            scenario="  Test  ",
            given="  given  ",
            when="  when  ",
            then="  then  ",
        )
        assert ac.scenario == "Test"
        assert ac.given == "given"
        assert ac.when == "when"
        assert ac.then == "then"

    def test_to_gherkin(self):
        """Test Gherkin format conversion."""
        ac = AcceptanceCriteria(
            scenario="User login",
            given="user has valid credentials",
            when="user submits login form",
            then="user is redirected to dashboard",
        )
        gherkin = ac.to_gherkin()
        assert "Scenario: User login" in gherkin
        assert "Given user has valid credentials" in gherkin
        assert "When user submits login form" in gherkin
        assert "Then user is redirected to dashboard" in gherkin


# ===== Requirement Tests =====


class TestRequirement:
    """Test Requirement model."""

    def test_valid_requirement(self):
        """Test creating valid requirement."""
        req = Requirement(
            id="REQ-001",
            description="User authentication",
            priority=RequirementPriority.MUST_HAVE,
            rationale="Security requirement",
        )
        assert req.id == "REQ-001"
        assert req.description == "User authentication"
        assert req.priority == RequirementPriority.MUST_HAVE
        assert req.rationale == "Security requirement"

    def test_requirement_id_uppercase(self):
        """Test requirement ID is converted to uppercase."""
        req = Requirement(
            id="req-001",
            description="Test",
            rationale="Test",
        )
        assert req.id == "REQ-001"

    def test_requirement_id_validation(self):
        """Test requirement ID validation."""
        with pytest.raises(ValidationError):
            Requirement(
                id="",
                description="Test",
                rationale="Test",
            )

    def test_is_critical_property(self):
        """Test is_critical property."""
        req_critical = Requirement(
            id="REQ-001",
            description="Test",
            priority=RequirementPriority.MUST_HAVE,
            rationale="Test",
        )
        req_not_critical = Requirement(
            id="REQ-002",
            description="Test",
            priority=RequirementPriority.SHOULD_HAVE,
            rationale="Test",
        )
        assert req_critical.is_critical is True
        assert req_not_critical.is_critical is False

    def test_has_acceptance_criteria_property(self):
        """Test has_acceptance_criteria property."""
        req_with_ac = Requirement(
            id="REQ-001",
            description="Test",
            rationale="Test",
            acceptance_criteria=[
                AcceptanceCriteria(
                    scenario="Test",
                    given="A",
                    when="B",
                    then="C",
                )
            ],
        )
        req_without_ac = Requirement(
            id="REQ-002",
            description="Test",
            rationale="Test",
        )
        assert req_with_ac.has_acceptance_criteria is True
        assert req_without_ac.has_acceptance_criteria is False

    def test_requirement_dependencies(self):
        """Test requirement dependencies."""
        req = Requirement(
            id="REQ-002",
            description="Test",
            rationale="Test",
            dependencies=["REQ-001"],
        )
        assert "REQ-001" in req.dependencies


# ===== Specification Section Tests =====


class TestSpecificationSection:
    """Test SpecificationSection model."""

    def test_valid_section(self):
        """Test creating valid section."""
        section = SpecificationSection(
            title="Introduction",
            content="This is the introduction section.",
        )
        assert section.title == "Introduction"
        assert section.content == "This is the introduction section."

    def test_section_title_validation(self):
        """Test section title cannot be empty."""
        with pytest.raises(ValidationError):
            SpecificationSection(title="", content="Test")

    def test_word_count_property(self):
        """Test word count calculation."""
        section = SpecificationSection(
            title="Test",
            content="One two three four five",
        )
        assert section.word_count == 5

    def test_nested_subsections(self):
        """Test nested subsections."""
        parent = SpecificationSection(
            title="Parent",
            content="Parent content",
            subsections=[
                SpecificationSection(
                    title="Child 1",
                    content="Child 1 content",
                ),
                SpecificationSection(
                    title="Child 2",
                    content="Child 2 content",
                ),
            ],
        )
        assert len(parent.subsections) == 2
        assert parent.subsections[0].title == "Child 1"

    def test_to_markdown(self):
        """Test markdown conversion."""
        section = SpecificationSection(
            title="Test Section",
            content="Test content",
        )
        md = section.to_markdown(level=2)
        assert "## Test Section" in md
        assert "Test content" in md


# ===== Design Document Tests =====


class TestDesignDocument:
    """Test DesignDocument model."""

    def test_valid_design_document(self):
        """Test creating valid design document."""
        design = DesignDocument(
            architecture_overview="Microservices architecture with REST APIs and message queues",
            components=[
                {"name": "API Gateway", "description": "Entry point for all requests"},
                {"name": "Auth Service", "description": "Handles authentication"},
            ],
            technology_stack={
                "Backend": "Python/FastAPI",
                "Database": "PostgreSQL",
                "Cache": "Redis",
            },
        )
        assert len(design.architecture_overview) > 50
        assert len(design.components) == 2
        assert design.technology_stack["Backend"] == "Python/FastAPI"

    def test_architecture_overview_validation(self):
        """Test architecture overview minimum length."""
        with pytest.raises(ValidationError) as exc_info:
            DesignDocument(
                architecture_overview="Too short",
            )
        assert "at least 50 characters" in str(exc_info.value)


# ===== Specification Tests =====


class TestSpecification:
    """Test Specification model."""

    def test_valid_specification(self):
        """Test creating valid specification."""
        spec = Specification(
            id="SPEC-001",
            title="User Authentication",
            type=SpecificationType.FEATURE,
            summary="Implement user authentication system",
        )
        assert spec.id == "SPEC-001"
        assert spec.title == "User Authentication"
        assert spec.type == SpecificationType.FEATURE
        assert spec.summary == "Implement user authentication system"

    def test_specification_id_uppercase(self):
        """Test specification ID is converted to uppercase."""
        spec = Specification(
            id="spec-001",
            title="Test",
            type=SpecificationType.API,
            summary="Test summary",
        )
        assert spec.id == "SPEC-001"

    def test_specification_id_validation(self):
        """Test specification ID validation."""
        with pytest.raises(ValidationError):
            Specification(
                id="",
                title="Test",
                type=SpecificationType.API,
                summary="Test",
            )

    def test_version_validation(self):
        """Test version format validation."""
        with pytest.raises(ValidationError) as exc_info:
            Specification(
                id="SPEC-001",
                title="Test",
                type=SpecificationType.API,
                summary="Test",
                version="1.0",  # Invalid: needs x.y.z
            )
        assert "format x.y.z" in str(exc_info.value)

    def test_default_values(self):
        """Test default values are set correctly."""
        spec = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.API,
            summary="Test",
        )
        assert spec.version == "1.0.0"
        assert spec.status == SpecificationStatus.DRAFT
        assert isinstance(spec.created_at, datetime)
        assert isinstance(spec.updated_at, datetime)

    def test_is_approved_property(self):
        """Test is_approved property."""
        spec_approved = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.API,
            summary="Test",
            status=SpecificationStatus.APPROVED,
        )
        spec_draft = Specification(
            id="SPEC-002",
            title="Test",
            type=SpecificationType.API,
            summary="Test",
            status=SpecificationStatus.DRAFT,
        )
        assert spec_approved.is_approved is True
        assert spec_draft.is_approved is False

    def test_is_implemented_property(self):
        """Test is_implemented property."""
        spec = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.API,
            summary="Test",
            status=SpecificationStatus.IMPLEMENTED,
        )
        assert spec.is_implemented is True

    def test_critical_requirements_property(self):
        """Test critical_requirements property."""
        spec = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.API,
            summary="Test",
            requirements=[
                Requirement(
                    id="REQ-001",
                    description="Critical",
                    priority=RequirementPriority.MUST_HAVE,
                    rationale="Test",
                ),
                Requirement(
                    id="REQ-002",
                    description="Not critical",
                    priority=RequirementPriority.SHOULD_HAVE,
                    rationale="Test",
                ),
            ],
        )
        assert len(spec.critical_requirements) == 1
        assert spec.critical_requirements[0].id == "REQ-001"

    def test_requirements_coverage_property(self):
        """Test requirements_coverage property."""
        spec = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.API,
            summary="Test",
            requirements=[
                Requirement(
                    id="REQ-001",
                    description="Test",
                    rationale="Test",
                    acceptance_criteria=[
                        AcceptanceCriteria(
                            scenario="Test",
                            given="A",
                            when="B",
                            then="C",
                        )
                    ],
                ),
                Requirement(
                    id="REQ-002",
                    description="Test",
                    rationale="Test",
                ),
            ],
        )
        assert spec.requirements_coverage == 50.0

    def test_total_word_count_property(self):
        """Test total_word_count property."""
        spec = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.API,
            summary="Test",
            sections=[
                SpecificationSection(
                    title="Section 1",
                    content="One two three four five",
                ),
                SpecificationSection(
                    title="Section 2",
                    content="Six seven eight",
                ),
            ],
        )
        assert spec.total_word_count == 8

    def test_get_requirement_by_id(self):
        """Test getting requirement by ID."""
        req1 = Requirement(
            id="REQ-001",
            description="Test",
            rationale="Test",
        )
        req2 = Requirement(
            id="REQ-002",
            description="Test",
            rationale="Test",
        )
        spec = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.API,
            summary="Test",
            requirements=[req1, req2],
        )

        found = spec.get_requirement_by_id("REQ-001")
        assert found is not None
        assert found.id == "REQ-001"

        not_found = spec.get_requirement_by_id("REQ-999")
        assert not_found is None

    def test_to_markdown(self):
        """Test markdown conversion."""
        spec = Specification(
            id="SPEC-001",
            title="Test Specification",
            type=SpecificationType.API,
            summary="Test summary",
            requirements=[
                Requirement(
                    id="REQ-001",
                    description="Test requirement",
                    priority=RequirementPriority.MUST_HAVE,
                    rationale="Test rationale",
                    acceptance_criteria=[
                        AcceptanceCriteria(
                            scenario="Test scenario",
                            given="Given condition",
                            when="When action",
                            then="Then result",
                        )
                    ],
                )
            ],
            sections=[
                SpecificationSection(
                    title="Introduction",
                    content="Test content",
                )
            ],
        )

        md = spec.to_markdown()
        assert "# Test Specification" in md
        assert "**ID:** SPEC-001" in md
        assert "## Requirements" in md
        assert "REQ-001" in md
        assert "## Introduction" in md


# ===== Enum Tests =====


@pytest.mark.parametrize(
    "enum_value,expected",
    [
        (SpecificationType.FEATURE, "feature"),
        (SpecificationType.API, "api"),
        (SpecificationType.DATA, "data"),
        (RequirementPriority.MUST_HAVE, "must_have"),
        (RequirementPriority.SHOULD_HAVE, "should_have"),
        (SpecificationStatus.DRAFT, "draft"),
        (SpecificationStatus.APPROVED, "approved"),
    ],
)
def test_enum_values(enum_value, expected):
    """Test enum values are correct."""
    assert enum_value == expected
