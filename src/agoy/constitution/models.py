"""
Constitutional Framework Data Models

Pydantic models for defining and validating project constitutions,
governance rules, and compliance requirements.
"""

from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional

from pydantic import BaseModel, Field, field_validator


class GovernanceModel(str, Enum):
    """Types of project governance models"""

    DEMOCRATIC = "democratic"
    BENEVOLENT = "benevolent"
    COMMITTEE = "committee"
    TECHNICAL = "technical"
    STARTUP = "startup"
    ENTERPRISE = "enterprise"


class PrincipleCategory(str, Enum):
    """Categories for constitutional principles"""

    ARCHITECTURE = "architecture"
    DEVELOPMENT = "development"
    QUALITY = "quality"
    TESTING = "testing"
    DOCUMENTATION = "documentation"
    SECURITY = "security"
    PERFORMANCE = "performance"
    COLLABORATION = "collaboration"


class ComplianceLevel(str, Enum):
    """Compliance enforcement levels"""

    MANDATORY = "mandatory"  # Must comply, blocking
    RECOMMENDED = "recommended"  # Should comply, warning
    OPTIONAL = "optional"  # Nice to have, informational


class ConstitutionPrinciple(BaseModel):
    """A single constitutional principle"""

    id: str = Field(..., description="Unique principle identifier")
    title: str = Field(..., min_length=5, max_length=200, description="Principle title")
    description: str = Field(..., min_length=10, description="Detailed principle description")
    category: PrincipleCategory = Field(..., description="Principle category")
    compliance_level: ComplianceLevel = Field(
        default=ComplianceLevel.RECOMMENDED, description="Enforcement level"
    )
    rationale: Optional[str] = Field(None, description="Why this principle exists")
    examples: List[str] = Field(default_factory=list, description="Example implementations")
    violations: List[str] = Field(default_factory=list, description="Common violations")

    @field_validator("id")
    @classmethod
    def validate_id(cls, v: str) -> str:
        """Validate principle ID format"""
        if not v.replace("-", "").replace("_", "").isalnum():
            raise ValueError("Principle ID must be alphanumeric with hyphens/underscores")
        return v.lower()


class QualityGate(BaseModel):
    """Quality gate definition for workflow phases"""

    name: str = Field(..., min_length=3, max_length=100, description="Gate name")
    phase: str = Field(..., description="Workflow phase (constitution, specification, etc.)")
    criteria: List[str] = Field(..., min_length=1, description="Pass criteria")
    blocking: bool = Field(default=True, description="Whether failure blocks progress")
    automated: bool = Field(default=False, description="Can be automatically checked")


class ComplianceRule(BaseModel):
    """Compliance rule for automated checking"""

    rule_id: str = Field(..., description="Unique rule identifier")
    principle_ids: List[str] = Field(..., description="Related principle IDs")
    scope: str = Field(..., description="What this rule checks (specs, code, docs, etc.)")
    check_type: str = Field(..., description="Type of check (structural, semantic, format)")
    severity: ComplianceLevel = Field(..., description="Violation severity")
    auto_fix: bool = Field(default=False, description="Can be automatically fixed")
    description: str = Field(..., description="What this rule checks for")


class Constitution(BaseModel):
    """Project constitution model"""

    # Metadata
    project_name: str = Field(..., min_length=1, max_length=200, description="Project name")
    version: str = Field(default="1.0.0", description="Constitution version")
    created_at: datetime = Field(default_factory=datetime.now, description="Creation timestamp")
    updated_at: datetime = Field(default_factory=datetime.now, description="Last update timestamp")

    # Governance
    governance_model: GovernanceModel = Field(
        ..., description="Project governance approach"
    )
    governance_description: str = Field(
        ..., min_length=10, description="How governance works in this project"
    )

    # Core principles
    principles: List[ConstitutionPrinciple] = Field(
        ..., min_length=1, description="Constitutional principles"
    )

    # Quality & Compliance
    quality_gates: List[QualityGate] = Field(
        default_factory=list, description="Quality gates by phase"
    )
    compliance_rules: List[ComplianceRule] = Field(
        default_factory=list, description="Automated compliance rules"
    )

    # Project context
    programming_languages: List[str] = Field(
        default_factory=list, description="Supported programming languages"
    )
    frameworks: List[str] = Field(default_factory=list, description="Used frameworks")
    team_size: Optional[str] = Field(None, description="Team size (small, medium, large)")
    project_type: Optional[str] = Field(
        None, description="Project type (web, mobile, backend, etc.)"
    )

    # Additional metadata
    tags: List[str] = Field(default_factory=list, description="Project tags")
    custom_fields: Dict[str, str] = Field(
        default_factory=dict, description="Custom metadata fields"
    )

    @field_validator("principles")
    @classmethod
    def validate_unique_principle_ids(cls, v: List[ConstitutionPrinciple]) -> List[ConstitutionPrinciple]:
        """Ensure all principle IDs are unique"""
        ids = [p.id for p in v]
        if len(ids) != len(set(ids)):
            raise ValueError("Principle IDs must be unique")
        return v

    @field_validator("quality_gates")
    @classmethod
    def validate_unique_gate_names(cls, v: List[QualityGate]) -> List[QualityGate]:
        """Ensure all quality gate names are unique per phase"""
        phase_gates = {}
        for gate in v:
            key = f"{gate.phase}:{gate.name}"
            if key in phase_gates:
                raise ValueError(f"Duplicate gate name '{gate.name}' in phase '{gate.phase}'")
            phase_gates[key] = gate
        return v

    def get_principle(self, principle_id: str) -> Optional[ConstitutionPrinciple]:
        """Get principle by ID"""
        for principle in self.principles:
            if principle.id == principle_id:
                return principle
        return None

    def get_mandatory_principles(self) -> List[ConstitutionPrinciple]:
        """Get all mandatory principles"""
        return [p for p in self.principles if p.compliance_level == ComplianceLevel.MANDATORY]

    def get_quality_gates_for_phase(self, phase: str) -> List[QualityGate]:
        """Get quality gates for specific phase"""
        return [g for g in self.quality_gates if g.phase == phase]

    def model_dump_yaml(self) -> str:
        """Export constitution as YAML string"""
        import yaml
        # Use 'json' mode to convert Enums to their values
        data = self.model_dump(mode="json", exclude_none=True)
        return yaml.dump(data, default_flow_style=False, allow_unicode=True, sort_keys=False)

    @classmethod
    def model_validate_yaml(cls, yaml_str: str) -> "Constitution":
        """Load constitution from YAML string"""
        import yaml
        data = yaml.safe_load(yaml_str)
        return cls.model_validate(data)


class ConstitutionTemplate(BaseModel):
    """Template for generating constitutions"""

    template_id: str = Field(..., description="Template identifier")
    name: str = Field(..., description="Template name")
    description: str = Field(..., description="Template description")
    governance_model: GovernanceModel = Field(..., description="Default governance model")
    default_principles: List[ConstitutionPrinciple] = Field(
        ..., description="Pre-configured principles"
    )
    default_quality_gates: List[QualityGate] = Field(
        default_factory=list, description="Pre-configured quality gates"
    )
    suitable_for: List[str] = Field(..., description="Suitable for (startup, enterprise, etc.)")
    tags: List[str] = Field(default_factory=list, description="Template tags")
