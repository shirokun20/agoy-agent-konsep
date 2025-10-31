"""
Specification system models.

This module defines Pydantic models for the AGOY specification system,
enabling structured specification management with validation, traceability,
and integration with the workflow engine.
"""

from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator


class SpecificationType(str, Enum):
    """Type of specification document."""

    FEATURE = "feature"
    API = "api"
    DATA = "data"
    ARCHITECTURE = "architecture"
    INTEGRATION = "integration"
    SECURITY = "security"
    PERFORMANCE = "performance"


class RequirementPriority(str, Enum):
    """Requirement priority using MoSCoW method."""

    MUST_HAVE = "must_have"  # Critical requirements
    SHOULD_HAVE = "should_have"  # Important but not critical
    COULD_HAVE = "could_have"  # Desirable but not necessary
    WONT_HAVE = "wont_have"  # Out of scope for now


class SpecificationStatus(str, Enum):
    """Status of a specification document."""

    DRAFT = "draft"
    REVIEW = "review"
    APPROVED = "approved"
    IMPLEMENTED = "implemented"
    ARCHIVED = "archived"


class AcceptanceCriteria(BaseModel):
    """
    Acceptance criteria in BDD (Behavior-Driven Development) format.

    Attributes:
        scenario: Brief description of the scenario being tested
        given: Preconditions or initial context
        when: Action or event that triggers the behavior
        then: Expected outcome or result
        metadata: Additional information about the criteria
    """

    model_config = ConfigDict(use_enum_values=True)

    scenario: str = Field(..., description="Scenario being tested")
    given: str = Field(..., description="Preconditions")
    when: str = Field(..., description="Trigger action")
    then: str = Field(..., description="Expected outcome")
    metadata: Dict[str, Any] = Field(default_factory=dict)

    @field_validator("scenario", "given", "when", "then")
    @classmethod
    def validate_non_empty(cls, v: str) -> str:
        """Ensure critical fields are not empty."""
        if not v or not v.strip():
            raise ValueError("Field cannot be empty")
        return v.strip()

    def to_gherkin(self) -> str:
        """Convert to Gherkin format for BDD testing."""
        return f"""Scenario: {self.scenario}
  Given {self.given}
  When {self.when}
  Then {self.then}"""


class Requirement(BaseModel):
    """
    A single requirement with priority and acceptance criteria.

    Attributes:
        id: Unique identifier for the requirement
        description: What needs to be implemented
        priority: Requirement priority (MoSCoW method)
        rationale: Why this requirement is needed
        acceptance_criteria: List of acceptance criteria for verification
        dependencies: IDs of other requirements this depends on
        metadata: Additional requirement information
    """

    model_config = ConfigDict(use_enum_values=True)

    id: str = Field(..., description="Unique requirement ID")
    description: str = Field(..., description="Requirement description")
    priority: RequirementPriority = Field(
        default=RequirementPriority.SHOULD_HAVE, description="Requirement priority"
    )
    rationale: str = Field(..., description="Why this requirement exists")
    acceptance_criteria: List[AcceptanceCriteria] = Field(
        default_factory=list, description="Acceptance criteria"
    )
    dependencies: List[str] = Field(
        default_factory=list, description="Dependent requirement IDs"
    )
    metadata: Dict[str, Any] = Field(default_factory=dict)

    @field_validator("id")
    @classmethod
    def validate_id_format(cls, v: str) -> str:
        """Validate requirement ID format (e.g., REQ-001, FEAT-API-001)."""
        if not v or not v.strip():
            raise ValueError("Requirement ID cannot be empty")
        v = v.strip().upper()
        if not any(c.isalnum() for c in v):
            raise ValueError("Requirement ID must contain alphanumeric characters")
        return v

    @field_validator("description", "rationale")
    @classmethod
    def validate_non_empty(cls, v: str) -> str:
        """Ensure critical fields are not empty."""
        if not v or not v.strip():
            raise ValueError("Field cannot be empty")
        return v.strip()

    @property
    def is_critical(self) -> bool:
        """Check if requirement is critical (MUST_HAVE)."""
        return self.priority == RequirementPriority.MUST_HAVE

    @property
    def has_acceptance_criteria(self) -> bool:
        """Check if requirement has acceptance criteria defined."""
        return len(self.acceptance_criteria) > 0


class SpecificationSection(BaseModel):
    """
    A section within a specification document.

    Attributes:
        title: Section title
        content: Section content in markdown
        subsections: Nested subsections
        metadata: Additional section information
    """

    model_config = ConfigDict(use_enum_values=True)

    title: str = Field(..., description="Section title")
    content: str = Field(default="", description="Section content (markdown)")
    subsections: List["SpecificationSection"] = Field(
        default_factory=list, description="Nested subsections"
    )
    metadata: Dict[str, Any] = Field(default_factory=dict)

    @field_validator("title")
    @classmethod
    def validate_title(cls, v: str) -> str:
        """Validate section title."""
        if not v or not v.strip():
            raise ValueError("Section title cannot be empty")
        return v.strip()

    @property
    def word_count(self) -> int:
        """Calculate word count of section content."""
        return len(self.content.split())

    def to_markdown(self, level: int = 2) -> str:
        """
        Convert section to markdown format.

        Args:
            level: Heading level (2 for ##, 3 for ###, etc.)

        Returns:
            Markdown formatted section
        """
        md_lines = [f"{'#' * level} {self.title}", "", self.content]

        if self.subsections:
            for subsection in self.subsections:
                md_lines.append("")
                md_lines.append(subsection.to_markdown(level + 1))

        return "\n".join(md_lines)


class DesignDocument(BaseModel):
    """
    Design documentation for architectural specifications.

    Attributes:
        architecture_overview: High-level architecture description
        components: List of system components
        data_flow: Description of data flow between components
        technology_stack: Technologies and frameworks used
        design_decisions: Key design decisions and rationale
        diagrams: Paths to architecture diagrams
        metadata: Additional design information
    """

    model_config = ConfigDict(use_enum_values=True)

    architecture_overview: str = Field(
        ..., description="High-level architecture description"
    )
    components: List[Dict[str, Any]] = Field(
        default_factory=list, description="System components"
    )
    data_flow: str = Field(default="", description="Data flow description")
    technology_stack: Dict[str, str] = Field(
        default_factory=dict, description="Technologies and frameworks"
    )
    design_decisions: List[Dict[str, str]] = Field(
        default_factory=list, description="Design decisions with rationale"
    )
    diagrams: List[str] = Field(default_factory=list, description="Diagram file paths")
    metadata: Dict[str, Any] = Field(default_factory=dict)

    @field_validator("architecture_overview")
    @classmethod
    def validate_overview(cls, v: str) -> str:
        """Validate architecture overview."""
        if not v or not v.strip():
            raise ValueError("Architecture overview cannot be empty")
        if len(v.strip()) < 50:
            raise ValueError(
                "Architecture overview should be at least 50 characters"
            )
        return v.strip()


class Specification(BaseModel):
    """
    Main specification document.

    Attributes:
        id: Unique specification identifier
        title: Specification title
        version: Document version
        type: Specification type
        status: Current status
        summary: Brief summary of what this specifies
        requirements: List of requirements
        sections: Document sections
        design: Design documentation (for architecture specs)
        related_specs: IDs of related specifications
        created_at: Creation timestamp
        updated_at: Last update timestamp
        authors: List of specification authors
        reviewers: List of reviewers
        metadata: Additional specification information
    """

    model_config = ConfigDict(use_enum_values=True)

    id: str = Field(..., description="Unique specification ID")
    title: str = Field(..., description="Specification title")
    version: str = Field(default="1.0.0", description="Document version")
    type: SpecificationType = Field(..., description="Specification type")
    status: SpecificationStatus = Field(
        default=SpecificationStatus.DRAFT, description="Current status"
    )
    summary: str = Field(..., description="Brief summary")
    requirements: List[Requirement] = Field(
        default_factory=list, description="Requirements"
    )
    sections: List[SpecificationSection] = Field(
        default_factory=list, description="Document sections"
    )
    design: Optional[DesignDocument] = Field(
        None, description="Design documentation"
    )
    related_specs: List[str] = Field(
        default_factory=list, description="Related specification IDs"
    )
    created_at: datetime = Field(
        default_factory=datetime.now, description="Creation timestamp"
    )
    updated_at: datetime = Field(
        default_factory=datetime.now, description="Last update timestamp"
    )
    authors: List[str] = Field(default_factory=list, description="Authors")
    reviewers: List[str] = Field(default_factory=list, description="Reviewers")
    metadata: Dict[str, Any] = Field(default_factory=dict)

    @field_validator("id")
    @classmethod
    def validate_id_format(cls, v: str) -> str:
        """Validate specification ID format."""
        if not v or not v.strip():
            raise ValueError("Specification ID cannot be empty")
        v = v.strip().upper()
        if not any(c.isalnum() for c in v):
            raise ValueError("Specification ID must contain alphanumeric characters")
        return v

    @field_validator("title", "summary")
    @classmethod
    def validate_non_empty(cls, v: str) -> str:
        """Ensure critical fields are not empty."""
        if not v or not v.strip():
            raise ValueError("Field cannot be empty")
        return v.strip()

    @field_validator("version")
    @classmethod
    def validate_version_format(cls, v: str) -> str:
        """Validate semantic version format (x.y.z)."""
        parts = v.split(".")
        if len(parts) != 3:
            raise ValueError("Version must be in format x.y.z")
        if not all(part.isdigit() for part in parts):
            raise ValueError("Version parts must be numeric")
        return v

    @property
    def is_approved(self) -> bool:
        """Check if specification is approved."""
        return self.status == SpecificationStatus.APPROVED

    @property
    def is_implemented(self) -> bool:
        """Check if specification is implemented."""
        return self.status == SpecificationStatus.IMPLEMENTED

    @property
    def critical_requirements(self) -> List[Requirement]:
        """Get all critical (MUST_HAVE) requirements."""
        return [r for r in self.requirements if r.is_critical]

    @property
    def requirements_coverage(self) -> float:
        """Calculate requirements coverage (% with acceptance criteria)."""
        if not self.requirements:
            return 0.0
        with_criteria = sum(1 for r in self.requirements if r.has_acceptance_criteria)
        return (with_criteria / len(self.requirements)) * 100

    @property
    def total_word_count(self) -> int:
        """Calculate total word count of all sections."""
        return sum(section.word_count for section in self.sections)

    def get_requirement_by_id(self, req_id: str) -> Optional[Requirement]:
        """
        Get requirement by ID.

        Args:
            req_id: Requirement ID to search for

        Returns:
            Requirement if found, None otherwise
        """
        req_id = req_id.strip().upper()
        for req in self.requirements:
            if req.id == req_id:
                return req
        return None

    def to_markdown(self) -> str:
        """
        Convert specification to markdown format.

        Returns:
            Complete specification as markdown
        """
        lines = [
            f"# {self.title}",
            "",
            f"**ID:** {self.id}  ",
            f"**Version:** {self.version}  ",
            f"**Type:** {self.type}  ",
            f"**Status:** {self.status}  ",
            f"**Created:** {self.created_at.strftime('%Y-%m-%d')}  ",
            f"**Updated:** {self.updated_at.strftime('%Y-%m-%d')}  ",
            "",
            "## Summary",
            "",
            self.summary,
            "",
        ]

        # Requirements section
        if self.requirements:
            lines.extend(["## Requirements", ""])
            for req in self.requirements:
                lines.append(f"### {req.id}: {req.description}")
                lines.append(f"**Priority:** {req.priority}  ")
                lines.append(f"**Rationale:** {req.rationale}")
                if req.acceptance_criteria:
                    lines.append("")
                    lines.append("**Acceptance Criteria:**")
                    for i, ac in enumerate(req.acceptance_criteria, 1):
                        lines.append(f"\n{i}. {ac.scenario}")
                        lines.append(f"   - Given: {ac.given}")
                        lines.append(f"   - When: {ac.when}")
                        lines.append(f"   - Then: {ac.then}")
                lines.append("")

        # Document sections
        for section in self.sections:
            lines.append(section.to_markdown())
            lines.append("")

        # Design documentation
        if self.design:
            lines.extend([
                "## Architecture & Design",
                "",
                "### Overview",
                "",
                self.design.architecture_overview,
                "",
            ])

            if self.design.components:
                lines.append("### Components")
                lines.append("")
                for comp in self.design.components:
                    lines.append(f"- **{comp.get('name', 'Unknown')}**: {comp.get('description', '')}")
                lines.append("")

            if self.design.technology_stack:
                lines.append("### Technology Stack")
                lines.append("")
                for key, value in self.design.technology_stack.items():
                    lines.append(f"- **{key}**: {value}")
                lines.append("")

        return "\n".join(lines)
