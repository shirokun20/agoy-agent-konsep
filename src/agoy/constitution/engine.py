"""
Constitutional Engine

Core engine for managing project constitutions, including creation,
validation, and compliance checking.
"""

import json
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import yaml
from pydantic import ValidationError

from agoy.constitution.models import (
    ComplianceLevel,
    ComplianceRule,
    Constitution,
    ConstitutionPrinciple,
    ConstitutionTemplate,
    GovernanceModel,
    PrincipleCategory,
    QualityGate,
)
from agoy.exceptions import GenerationError, ValidationError as AgoyValidationError


class ConstitutionalEngine:
    """
    Engine for managing project constitutions.

    Handles constitution creation, loading, validation, and updates.
    """

    CONSTITUTION_FILENAME = "agoy-constitution.yaml"

    def __init__(self, project_path: Optional[Path] = None) -> None:
        """
        Initialize constitutional engine.

        Args:
            project_path: Path to project root (optional)
        """
        self.project_path = project_path
        self.constitution: Optional[Constitution] = None
        self.templates: Dict[str, ConstitutionTemplate] = {}

    def create_constitution(
        self,
        project_name: str,
        governance_model: GovernanceModel,
        programming_languages: List[str],
        template_id: Optional[str] = None,
        custom_principles: Optional[List[ConstitutionPrinciple]] = None,
    ) -> Constitution:
        """
        Create a new project constitution.

        Args:
            project_name: Name of the project
            governance_model: Governance model to use
            programming_languages: List of programming languages
            template_id: Optional template to base constitution on
            custom_principles: Optional custom principles to add

        Returns:
            New Constitution instance

        Raises:
            GenerationError: If constitution creation fails
        """
        try:
            # Start with template if provided
            if template_id and template_id in self.templates:
                template = self.templates[template_id]
                principles = template.default_principles.copy()
                quality_gates = template.default_quality_gates.copy()
            else:
                principles = self._get_default_principles(governance_model)
                quality_gates = self._get_default_quality_gates()

            # Add custom principles if provided
            if custom_principles:
                principles.extend(custom_principles)

            # Create constitution
            constitution = Constitution(
                project_name=project_name,
                governance_model=governance_model,
                governance_description=self._get_governance_description(governance_model),
                principles=principles,
                quality_gates=quality_gates,
                compliance_rules=self._get_default_compliance_rules(),
                programming_languages=programming_languages,
            )

            self.constitution = constitution
            return constitution

        except ValidationError as e:
            raise GenerationError(f"Failed to create constitution: {e}") from e

    def load_constitution(self, constitution_path: Optional[Path] = None) -> Constitution:
        """
        Load constitution from file.

        Args:
            constitution_path: Path to constitution file (uses project path if not provided)

        Returns:
            Loaded Constitution instance

        Raises:
            AgoyValidationError: If constitution file is invalid
            FileNotFoundError: If constitution file doesn't exist
        """
        # Determine file path
        if constitution_path is None:
            if self.project_path is None:
                raise ValueError("No project path set and no constitution path provided")
            constitution_path = self.project_path / self.CONSTITUTION_FILENAME

        if not constitution_path.exists():
            raise FileNotFoundError(f"Constitution not found: {constitution_path}")

        try:
            # Load YAML content
            with open(constitution_path, "r", encoding="utf-8") as f:
                yaml_content = f.read()

            # Parse and validate
            self.constitution = Constitution.model_validate_yaml(yaml_content)
            return self.constitution

        except ValidationError as e:
            raise AgoyValidationError(f"Invalid constitution file: {e}") from e
        except yaml.YAMLError as e:
            raise AgoyValidationError(f"Invalid YAML syntax: {e}") from e

    def save_constitution(
        self, constitution: Optional[Constitution] = None, output_path: Optional[Path] = None
    ) -> Path:
        """
        Save constitution to file.

        Args:
            constitution: Constitution to save (uses loaded constitution if not provided)
            output_path: Where to save (uses project path if not provided)

        Returns:
            Path where constitution was saved

        Raises:
            ValueError: If no constitution to save
        """
        # Determine constitution to save
        const_to_save = constitution or self.constitution
        if const_to_save is None:
            raise ValueError("No constitution to save")

        # Determine output path
        if output_path is None:
            if self.project_path is None:
                raise ValueError("No project path set and no output path provided")
            output_path = self.project_path / self.CONSTITUTION_FILENAME

        # Ensure parent directory exists
        output_path.parent.mkdir(parents=True, exist_ok=True)

        # Save as YAML
        yaml_content = const_to_save.model_dump_yaml()
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(yaml_content)

        return output_path

    def validate_constitution(
        self, constitution: Optional[Constitution] = None
    ) -> Tuple[bool, List[str]]:
        """
        Validate constitution for completeness and consistency.

        Args:
            constitution: Constitution to validate (uses loaded if not provided)

        Returns:
            Tuple of (is_valid, list_of_issues)
        """
        const_to_check = constitution or self.constitution
        if const_to_check is None:
            return False, ["No constitution loaded"]

        issues = []

        # Check for mandatory principles
        mandatory = const_to_check.get_mandatory_principles()
        if not mandatory:
            issues.append("No mandatory principles defined")

        # Check principle completeness
        for principle in const_to_check.principles:
            if not principle.description:
                issues.append(f"Principle '{principle.id}' lacks description")
            if not principle.rationale:
                issues.append(f"Principle '{principle.id}' lacks rationale")

        # Check quality gates coverage
        required_phases = ["constitution", "specification", "planning", "implementation"]
        covered_phases = {gate.phase for gate in const_to_check.quality_gates}
        missing_phases = set(required_phases) - covered_phases
        if missing_phases:
            issues.append(f"Missing quality gates for phases: {', '.join(missing_phases)}")

        # Check compliance rules reference valid principles
        principle_ids = {p.id for p in const_to_check.principles}
        for rule in const_to_check.compliance_rules:
            for pid in rule.principle_ids:
                if pid not in principle_ids:
                    issues.append(f"Compliance rule '{rule.rule_id}' references unknown principle '{pid}'")

        return len(issues) == 0, issues

    def add_principle(
        self, principle: ConstitutionPrinciple, constitution: Optional[Constitution] = None
    ) -> Constitution:
        """
        Add a new principle to constitution.

        Args:
            principle: Principle to add
            constitution: Constitution to update (uses loaded if not provided)

        Returns:
            Updated constitution

        Raises:
            ValueError: If principle ID already exists
        """
        const_to_update = constitution or self.constitution
        if const_to_update is None:
            raise ValueError("No constitution loaded")

        # Check for duplicate ID
        if const_to_update.get_principle(principle.id) is not None:
            raise ValueError(f"Principle with ID '{principle.id}' already exists")

        # Add principle
        const_to_update.principles.append(principle)
        return const_to_update

    def update_principle(
        self, principle_id: str, updates: Dict, constitution: Optional[Constitution] = None
    ) -> Constitution:
        """
        Update an existing principle.

        Args:
            principle_id: ID of principle to update
            updates: Dictionary of field updates
            constitution: Constitution to update (uses loaded if not provided)

        Returns:
            Updated constitution

        Raises:
            ValueError: If principle not found
        """
        const_to_update = constitution or self.constitution
        if const_to_update is None:
            raise ValueError("No constitution loaded")

        # Find principle
        principle = const_to_update.get_principle(principle_id)
        if principle is None:
            raise ValueError(f"Principle '{principle_id}' not found")

        # Apply updates
        for key, value in updates.items():
            if hasattr(principle, key):
                setattr(principle, key, value)

        return const_to_update

    def _get_default_principles(self, governance: GovernanceModel) -> List[ConstitutionPrinciple]:
        """Get default principles based on governance model"""
        # Base principles for all models
        principles = [
            ConstitutionPrinciple(
                id="spec-first",
                title="Specification-First Development",
                description="All features must begin with a comprehensive specification before implementation.",
                category=PrincipleCategory.DEVELOPMENT,
                compliance_level=ComplianceLevel.MANDATORY,
                rationale="Ensures clear requirements and prevents scope creep",
                examples=[
                    "Write feature spec before coding",
                    "Define acceptance criteria upfront",
                    "Review specs with stakeholders",
                ],
                violations=[
                    "Starting implementation without spec",
                    "Incomplete acceptance criteria",
                    "Skipping spec review",
                ],
            ),
            ConstitutionPrinciple(
                id="test-driven",
                title="Test-Driven Development",
                description="Tests must be written before implementation code.",
                category=PrincipleCategory.TESTING,
                compliance_level=ComplianceLevel.RECOMMENDED,
                rationale="Ensures code quality and prevents regressions",
                examples=[
                    "Write unit tests first",
                    "Define test cases in spec",
                    "Maintain test coverage above 80%",
                ],
            ),
        ]

        # Add governance-specific principles
        if governance == GovernanceModel.STARTUP:
            principles.append(
                ConstitutionPrinciple(
                    id="move-fast",
                    title="Move Fast with Stable Infra",
                    description="Prioritize speed while maintaining infrastructure stability.",
                    category=PrincipleCategory.DEVELOPMENT,
                    compliance_level=ComplianceLevel.RECOMMENDED,
                    rationale="Balance innovation with reliability",
                )
            )
        elif governance == GovernanceModel.ENTERPRISE:
            principles.append(
                ConstitutionPrinciple(
                    id="security-first",
                    title="Security-First Approach",
                    description="Security considerations must be addressed in every feature.",
                    category=PrincipleCategory.SECURITY,
                    compliance_level=ComplianceLevel.MANDATORY,
                    rationale="Protect sensitive data and prevent vulnerabilities",
                )
            )

        return principles

    def _get_default_quality_gates(self) -> List[QualityGate]:
        """Get default quality gates"""
        return [
            QualityGate(
                name="Principles Defined",
                phase="constitution",
                criteria=["At least 3 principles defined", "All principles have descriptions"],
                blocking=True,
                automated=True,
            ),
            QualityGate(
                name="Requirements Complete",
                phase="specification",
                criteria=["All requirements documented", "Acceptance criteria defined"],
                blocking=True,
                automated=False,
            ),
            QualityGate(
                name="Design Reviewed",
                phase="planning",
                criteria=["Technical design complete", "Architecture approved"],
                blocking=True,
                automated=False,
            ),
            QualityGate(
                name="Tests Pass",
                phase="implementation",
                criteria=["All tests passing", "Coverage above threshold"],
                blocking=True,
                automated=True,
            ),
        ]

    def _get_default_compliance_rules(self) -> List[ComplianceRule]:
        """Get default compliance rules"""
        return [
            ComplianceRule(
                rule_id="spec-exists",
                principle_ids=["spec-first"],
                scope="specifications",
                check_type="structural",
                severity=ComplianceLevel.MANDATORY,
                auto_fix=False,
                description="Check that specification file exists for each feature",
            ),
            ComplianceRule(
                rule_id="test-coverage",
                principle_ids=["test-driven"],
                scope="code",
                check_type="semantic",
                severity=ComplianceLevel.RECOMMENDED,
                auto_fix=False,
                description="Verify test coverage meets minimum threshold",
            ),
        ]

    def get_language_best_practices(self, language: str) -> List[str]:
        """
        Get language-specific best practices from constitution.
        
        Args:
            language: Programming language
            
        Returns:
            List of best practices
        """
        if not self.constitution:
            return []
            
        # Basic language-specific practices
        practices = {
            'python': [
                'Use type hints for better code clarity',
                'Follow PEP 8 style guidelines',
                'Write comprehensive docstrings',
                'Use virtual environments',
                'Implement proper error handling'
            ],
            'javascript': [
                'Use ESLint for code quality',
                'Implement proper async/await patterns',
                'Use TypeScript for large projects',
                'Follow Airbnb style guide',
                'Implement proper error boundaries'
            ],
            'typescript': [
                'Use strict type checking',
                'Implement proper interfaces',
                'Use utility types effectively',
                'Follow Angular style guide',
                'Implement proper generics'
            ],
            'java': [
                'Follow Spring Boot best practices',
                'Use proper exception handling',
                'Implement comprehensive logging',
                'Use dependency injection',
                'Follow SOLID principles'
            ],
            'go': [
                'Follow effective Go guidelines',
                'Use proper error handling',
                'Implement comprehensive testing',
                'Use goroutines appropriately',
                'Follow Go naming conventions'
            ]
        }
        
        return practices.get(language.lower(), [
            'Follow language-specific best practices',
            'Implement proper error handling',
            'Write comprehensive tests',
            'Use appropriate design patterns',
            'Maintain code documentation'
        ])

    def _get_governance_description(self, governance: GovernanceModel) -> str:
        """Get description for governance model"""
        descriptions = {
            GovernanceModel.DEMOCRATIC: "Decisions made through team consensus and voting",
            GovernanceModel.BENEVOLENT: "Decisions made by project maintainer with community input",
            GovernanceModel.COMMITTEE: "Decisions made by elected technical committee",
            GovernanceModel.TECHNICAL: "Decisions made based on technical merit and best practices",
            GovernanceModel.STARTUP: "Fast-paced decision making with founder/CTO oversight",
            GovernanceModel.ENTERPRISE: "Structured governance with multiple approval layers",
        }
        return descriptions.get(governance, "Custom governance model")
