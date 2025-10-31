"""
Unit tests for specification validator.

Tests cover all validation categories: completeness, consistency,
traceability, quality, and best practices.
"""

import pytest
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
from agoy.specifications.validator import (
    SpecificationValidator,
    ValidationIssue,
    ValidationReport,
)


# ===== Fixtures =====


@pytest.fixture
def minimal_spec():
    """Minimal valid specification."""
    return Specification(
        id="SPEC-001",
        title="Test Specification",
        type=SpecificationType.FEATURE,
        summary="Test summary that is long enough to be meaningful",
        authors=["Test Author"],
        requirements=[
            Requirement(
                id="REQ-001",
                description="Test requirement",
                priority=RequirementPriority.MUST_HAVE,
                rationale="Test rationale",
                acceptance_criteria=[
                    AcceptanceCriteria(
                        scenario="Test",
                        given="A",
                        when="B",
                        then="C",
                    )
                ],
            )
        ],
        sections=[
            SpecificationSection(
                title="Section 1",
                content="This is test content with enough words to meet minimum requirements for validation purposes",
            )
        ],
    )


@pytest.fixture
def architecture_spec_with_design():
    """Architecture specification with design document."""
    return Specification(
        id="SPEC-ARCH-001",
        title="System Architecture",
        type=SpecificationType.ARCHITECTURE,
        summary="System architecture specification",
        authors=["Architect"],
        design=DesignDocument(
            architecture_overview="This is a comprehensive microservices architecture using event-driven patterns",
            components=[
                {"name": "API Gateway", "description": "Main entry point"},
            ],
            technology_stack={"Backend": "Python"},
        ),
        requirements=[
            Requirement(
                id="REQ-001",
                description="Scalable architecture",
                rationale="Performance requirements",
                priority=RequirementPriority.MUST_HAVE,
                acceptance_criteria=[
                    AcceptanceCriteria(
                        scenario="Load test",
                        given="System under load",
                        when="1000 requests/sec",
                        then="Response time < 100ms",
                    )
                ],
            )
        ],
        sections=[
            SpecificationSection(
                title="Architecture Overview",
                content="Detailed architecture description with many words to meet validation requirements",
            )
        ],
    )


@pytest.fixture
def default_validator():
    """Default validator configuration."""
    return SpecificationValidator(
        min_requirements=1,
        min_acceptance_criteria=1,
        min_word_count=10,
        require_design_for_architecture=True,
    )


# ===== ValidationIssue Tests =====


class TestValidationIssue:
    """Test ValidationIssue model."""

    def test_create_validation_issue(self):
        """Test creating validation issue."""
        issue = ValidationIssue(
            severity="error",
            category="completeness",
            message="Missing required field",
            field="requirements",
            suggestion="Add at least one requirement",
        )
        assert issue.severity == "error"
        assert issue.category == "completeness"
        assert issue.message == "Missing required field"


# ===== ValidationReport Tests =====


class TestValidationReport:
    """Test ValidationReport model."""

    def test_valid_report(self):
        """Test valid specification report."""
        report = ValidationReport(
            specification_id="SPEC-001",
            is_valid=True,
            errors=[],
            warnings=[],
            info=[],
        )
        assert report.is_valid is True
        assert report.total_issues == 0
        assert report.has_errors is False

    def test_invalid_report_with_errors(self):
        """Test invalid specification report."""
        report = ValidationReport(
            specification_id="SPEC-001",
            is_valid=False,
            errors=[
                ValidationIssue(
                    severity="error",
                    category="completeness",
                    message="Test error",
                )
            ],
            warnings=[],
            info=[],
        )
        assert report.is_valid is False
        assert report.total_issues == 1
        assert report.has_errors is True

    def test_report_to_markdown(self):
        """Test markdown conversion."""
        report = ValidationReport(
            specification_id="SPEC-001",
            is_valid=False,
            errors=[
                ValidationIssue(
                    severity="error",
                    category="completeness",
                    message="Missing requirements",
                    field="requirements",
                    suggestion="Add requirements",
                )
            ],
            warnings=[
                ValidationIssue(
                    severity="warning",
                    category="quality",
                    message="Low coverage",
                )
            ],
        )
        md = report.to_markdown()
        assert "SPEC-001" in md
        assert "❌ INVALID" in md
        assert "Missing requirements" in md
        assert "Low coverage" in md


# ===== Completeness Validation Tests =====


class TestCompletenessValidation:
    """Test completeness validation."""

    def test_valid_complete_spec(self, minimal_spec, default_validator):
        """Test validation passes for complete specification."""
        report = default_validator.validate(minimal_spec)
        assert report.is_valid is True
        assert len(report.errors) == 0

    def test_missing_requirements(self, default_validator):
        """Test error when requirements missing."""
        spec = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.FEATURE,
            summary="Test summary",
            authors=["Author"],
            requirements=[],  # Empty requirements
            sections=[
                SpecificationSection(
                    title="Test",
                    content="Enough content here to meet minimum word count requirements",
                )
            ],
        )
        report = default_validator.validate(spec)
        assert report.is_valid is False
        assert any("requirements" in e.message.lower() for e in report.errors)

    def test_critical_requirement_missing_acceptance_criteria(self, default_validator):
        """Test error when critical requirement has no acceptance criteria."""
        spec = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.FEATURE,
            summary="Test summary",
            authors=["Author"],
            requirements=[
                Requirement(
                    id="REQ-001",
                    description="Critical requirement",
                    priority=RequirementPriority.MUST_HAVE,
                    rationale="Must have this",
                    acceptance_criteria=[],  # Missing AC for critical req
                )
            ],
            sections=[
                SpecificationSection(
                    title="Test",
                    content="Enough content here to meet requirements",
                )
            ],
        )
        report = default_validator.validate(spec)
        assert report.is_valid is False
        assert any("acceptance criteria" in e.message.lower() for e in report.errors)

    def test_architecture_spec_missing_design(self, default_validator):
        """Test error when architecture spec missing design document."""
        spec = Specification(
            id="SPEC-001",
            title="Architecture",
            type=SpecificationType.ARCHITECTURE,
            summary="Architecture spec",
            authors=["Author"],
            design=None,  # Missing design document
            requirements=[
                Requirement(
                    id="REQ-001",
                    description="Test",
                    rationale="Test",
                    priority=RequirementPriority.MUST_HAVE,
                    acceptance_criteria=[
                        AcceptanceCriteria(
                            scenario="Test",
                            given="A",
                            when="B",
                            then="C",
                        )
                    ],
                )
            ],
            sections=[
                SpecificationSection(
                    title="Test",
                    content="Content here to meet word count",
                )
            ],
        )
        report = default_validator.validate(spec)
        assert report.is_valid is False
        assert any("design" in e.message.lower() for e in report.errors)

    def test_insufficient_content(self, default_validator):
        """Test error when content too short."""
        spec = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.FEATURE,
            summary="Test",
            authors=["Author"],
            requirements=[
                Requirement(
                    id="REQ-001",
                    description="Test",
                    rationale="Test",
                    priority=RequirementPriority.MUST_HAVE,
                    acceptance_criteria=[
                        AcceptanceCriteria(
                            scenario="Test",
                            given="A",
                            when="B",
                            then="C",
                        )
                    ],
                )
            ],
            sections=[
                SpecificationSection(
                    title="Test",
                    content="Short",  # Too short
                )
            ],
        )
        report = default_validator.validate(spec)
        assert report.is_valid is False
        assert any("word" in e.message.lower() for e in report.errors)

    def test_missing_authors(self, default_validator):
        """Test error when authors missing."""
        spec = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.FEATURE,
            summary="Test",
            authors=[],  # Missing authors
            requirements=[
                Requirement(
                    id="REQ-001",
                    description="Test",
                    rationale="Test",
                    priority=RequirementPriority.MUST_HAVE,
                    acceptance_criteria=[
                        AcceptanceCriteria(
                            scenario="Test",
                            given="A",
                            when="B",
                            then="C",
                        )
                    ],
                )
            ],
            sections=[
                SpecificationSection(
                    title="Test",
                    content="Enough content to meet requirements",
                )
            ],
        )
        report = default_validator.validate(spec)
        assert report.is_valid is False
        assert any("author" in e.message.lower() for e in report.errors)


# ===== Consistency Validation Tests =====


class TestConsistencyValidation:
    """Test consistency validation."""

    def test_duplicate_requirement_ids(self, default_validator):
        """Test error when requirement IDs are duplicated."""
        spec = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.FEATURE,
            summary="Test",
            authors=["Author"],
            requirements=[
                Requirement(
                    id="REQ-001",
                    description="First",
                    rationale="Test",
                    priority=RequirementPriority.MUST_HAVE,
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
                    id="REQ-001",  # Duplicate ID
                    description="Second",
                    rationale="Test",
                    priority=RequirementPriority.SHOULD_HAVE,
                    acceptance_criteria=[
                        AcceptanceCriteria(
                            scenario="Test",
                            given="A",
                            when="B",
                            then="C",
                        )
                    ],
                ),
            ],
            sections=[
                SpecificationSection(
                    title="Test",
                    content="Enough content here",
                )
            ],
        )
        report = default_validator.validate(spec)
        assert report.is_valid is False
        assert any("duplicate" in e.message.lower() for e in report.errors)

    def test_implemented_without_approval(self, default_validator):
        """Test error when spec is implemented but not approved."""
        spec = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.FEATURE,
            summary="Test",
            status=SpecificationStatus.IMPLEMENTED,  # Implemented
            authors=["Author"],
            requirements=[
                Requirement(
                    id="REQ-001",
                    description="Test",
                    rationale="Test",
                    priority=RequirementPriority.MUST_HAVE,
                    acceptance_criteria=[
                        AcceptanceCriteria(
                            scenario="Test",
                            given="A",
                            when="B",
                            then="C",
                        )
                    ],
                )
            ],
            sections=[
                SpecificationSection(
                    title="Test",
                    content="Enough content",
                )
            ],
        )
        report = default_validator.validate(spec)
        assert report.is_valid is False
        assert any("approved" in e.message.lower() for e in report.errors)


# ===== Traceability Validation Tests =====


class TestTraceabilityValidation:
    """Test traceability validation."""

    def test_missing_dependency(self, default_validator):
        """Test warning when requirement depends on non-existent requirement."""
        spec = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.FEATURE,
            summary="Test",
            authors=["Author"],
            requirements=[
                Requirement(
                    id="REQ-001",
                    description="Test",
                    rationale="Test",
                    dependencies=["REQ-999"],  # Non-existent dependency
                    priority=RequirementPriority.MUST_HAVE,
                    acceptance_criteria=[
                        AcceptanceCriteria(
                            scenario="Test",
                            given="A",
                            when="B",
                            then="C",
                        )
                    ],
                )
            ],
            sections=[
                SpecificationSection(
                    title="Test",
                    content="Enough content",
                )
            ],
        )
        report = default_validator.validate(spec)
        assert any("non-existent" in w.message.lower() for w in report.warnings)

    def test_self_dependency(self, default_validator):
        """Test warning when requirement depends on itself."""
        spec = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.FEATURE,
            summary="Test",
            authors=["Author"],
            requirements=[
                Requirement(
                    id="REQ-001",
                    description="Test",
                    rationale="Test",
                    dependencies=["REQ-001"],  # Self-dependency
                    priority=RequirementPriority.MUST_HAVE,
                    acceptance_criteria=[
                        AcceptanceCriteria(
                            scenario="Test",
                            given="A",
                            when="B",
                            then="C",
                        )
                    ],
                )
            ],
            sections=[
                SpecificationSection(
                    title="Test",
                    content="Enough content",
                )
            ],
        )
        report = default_validator.validate(spec)
        assert any("itself" in w.message.lower() for w in report.warnings)

    def test_circular_dependency(self, default_validator):
        """Test warning for circular dependencies."""
        spec = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.FEATURE,
            summary="Test",
            authors=["Author"],
            requirements=[
                Requirement(
                    id="REQ-001",
                    description="First",
                    rationale="Test",
                    dependencies=["REQ-002"],
                    priority=RequirementPriority.MUST_HAVE,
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
                    description="Second",
                    rationale="Test",
                    dependencies=["REQ-001"],  # Circular dependency
                    priority=RequirementPriority.SHOULD_HAVE,
                    acceptance_criteria=[
                        AcceptanceCriteria(
                            scenario="Test",
                            given="A",
                            when="B",
                            then="C",
                        )
                    ],
                ),
            ],
            sections=[
                SpecificationSection(
                    title="Test",
                    content="Enough content",
                )
            ],
        )
        report = default_validator.validate(spec)
        assert any("circular" in w.message.lower() for w in report.warnings)


# ===== Quality Validation Tests =====


class TestQualityValidation:
    """Test quality validation."""

    def test_low_requirements_coverage(self, default_validator):
        """Test warning when requirements coverage is low."""
        spec = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.FEATURE,
            summary="Test",
            authors=["Author"],
            requirements=[
                Requirement(
                    id="REQ-001",
                    description="With AC",
                    rationale="Test",
                    priority=RequirementPriority.MUST_HAVE,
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
                    description="Without AC",
                    rationale="Test",
                    # No acceptance criteria - lowers coverage
                ),
                Requirement(
                    id="REQ-003",
                    description="Without AC 2",
                    rationale="Test",
                ),
            ],
            sections=[
                SpecificationSection(
                    title="Test",
                    content="Enough content",
                )
            ],
        )
        report = default_validator.validate(spec)
        # Coverage is 33.3%, should trigger warning
        assert any("coverage" in w.message.lower() for w in report.warnings)

    def test_missing_rationale(self, default_validator):
        """Test that empty rationale is caught by Pydantic validation."""
        # Empty rationale is caught at model level by Pydantic, not validator level
        with pytest.raises(ValidationError) as exc_info:
            Requirement(
                id="REQ-001",
                description="Test",
                rationale="  ",  # Empty rationale - Pydantic will reject this
                priority=RequirementPriority.MUST_HAVE,
                acceptance_criteria=[
                    AcceptanceCriteria(
                        scenario="Test",
                        given="A",
                        when="B",
                        then="C",
                    )
                ],
            )
        assert "cannot be empty" in str(exc_info.value)


# ===== Best Practices Validation Tests =====


class TestBestPracticesValidation:
    """Test best practices validation."""

    def test_missing_reviewers_for_non_draft(self, default_validator):
        """Test info when reviewers missing for non-draft spec."""
        spec = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.FEATURE,
            summary="Test",
            status=SpecificationStatus.REVIEW,
            authors=["Author"],
            reviewers=[],  # No reviewers for spec in review
            requirements=[
                Requirement(
                    id="REQ-001",
                    description="Test",
                    rationale="Test",
                    priority=RequirementPriority.MUST_HAVE,
                    acceptance_criteria=[
                        AcceptanceCriteria(
                            scenario="Test",
                            given="A",
                            when="B",
                            then="C",
                        )
                    ],
                )
            ],
            sections=[
                SpecificationSection(
                    title="Test",
                    content="Enough content",
                )
            ],
        )
        report = default_validator.validate(spec)
        assert any("reviewer" in i.message.lower() for i in report.info)

    def test_empty_sections_warning(self, default_validator):
        """Test info when sections are empty."""
        spec = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.FEATURE,
            summary="Test",
            authors=["Author"],
            requirements=[
                Requirement(
                    id="REQ-001",
                    description="Test",
                    rationale="Test",
                    priority=RequirementPriority.MUST_HAVE,
                    acceptance_criteria=[
                        AcceptanceCriteria(
                            scenario="Test",
                            given="A",
                            when="B",
                            then="C",
                        )
                    ],
                )
            ],
            sections=[
                SpecificationSection(
                    title="Empty Section",
                    content="  ",  # Empty content
                ),
                SpecificationSection(
                    title="Content Section",
                    content="This has enough content",
                ),
            ],
        )
        report = default_validator.validate(spec)
        assert any("empty section" in i.message.lower() for i in report.info)

    def test_too_many_must_haves(self, default_validator):
        """Test info when too many requirements are MUST_HAVE."""
        spec = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.FEATURE,
            summary="Test",
            authors=["Author"],
            requirements=[
                Requirement(
                    id=f"REQ-{i:03d}",
                    description=f"Requirement {i}",
                    rationale="Test",
                    priority=RequirementPriority.MUST_HAVE,  # All MUST_HAVE
                    acceptance_criteria=[
                        AcceptanceCriteria(
                            scenario="Test",
                            given="A",
                            when="B",
                            then="C",
                        )
                    ],
                )
                for i in range(1, 6)  # 5 requirements, all MUST_HAVE
            ],
            sections=[
                SpecificationSection(
                    title="Test",
                    content="Enough content here for validation",
                )
            ],
        )
        report = default_validator.validate(spec)
        # Over 50% MUST_HAVE should trigger info
        assert any("MUST_HAVE" in i.message for i in report.info)


# ===== Validator Configuration Tests =====


class TestValidatorConfiguration:
    """Test validator configuration options."""

    def test_custom_minimum_requirements(self):
        """Test custom minimum requirements configuration."""
        validator = SpecificationValidator(min_requirements=5)
        spec = Specification(
            id="SPEC-001",
            title="Test",
            type=SpecificationType.FEATURE,
            summary="Test",
            authors=["Author"],
            requirements=[
                Requirement(
                    id="REQ-001",
                    description="Test",
                    rationale="Test",
                    priority=RequirementPriority.MUST_HAVE,
                    acceptance_criteria=[
                        AcceptanceCriteria(
                            scenario="Test",
                            given="A",
                            when="B",
                            then="C",
                        )
                    ],
                )
            ],
            sections=[
                SpecificationSection(
                    title="Test",
                    content="Enough content",
                )
            ],
        )
        report = validator.validate(spec)
        assert report.is_valid is False
        assert any("5" in e.message for e in report.errors)

    def test_disable_design_requirement_for_architecture(self):
        """Test disabling design requirement for architecture specs."""
        validator = SpecificationValidator(
            require_design_for_architecture=False
        )
        spec = Specification(
            id="SPEC-001",
            title="Architecture",
            type=SpecificationType.ARCHITECTURE,
            summary="Architecture spec",
            authors=["Author"],
            design=None,  # No design document, but validation disabled
            requirements=[
                Requirement(
                    id="REQ-001",
                    description="Test",
                    rationale="Test",
                    priority=RequirementPriority.MUST_HAVE,
                    acceptance_criteria=[
                        AcceptanceCriteria(
                            scenario="Test",
                            given="A",
                            when="B",
                            then="C",
                        )
                    ],
                )
            ],
            sections=[
                SpecificationSection(
                    title="Test",
                    content="Enough content",
                )
            ],
        )
        report = validator.validate(spec)
        # Should not have design-related errors
        assert not any("design" in e.message.lower() for e in report.errors)
