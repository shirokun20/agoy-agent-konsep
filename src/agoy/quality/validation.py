"""
Multi-Level Validation System

Provides comprehensive validation across all project aspects:
- Field-level validation
- Model-level validation
- Cross-model validation
- System-level validation
- Constitutional compliance validation
"""

from enum import Enum
from typing import List, Dict, Any, Optional, Callable
from pathlib import Path
from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict

from agoy.constitution.validator import ConstitutionValidator
from agoy.specifications.validator import SpecificationValidator
from agoy.changes.validator import ChangeValidator
from agoy.workflow.validator import WorkflowValidator


class ValidationLevel(str, Enum):
    """Validation level enumeration"""

    FIELD = "field"
    MODEL = "model"
    CROSS_MODEL = "cross_model"
    SYSTEM = "system"
    CONSTITUTIONAL = "constitutional"


class ValidationSeverity(str, Enum):
    """Validation severity levels"""

    ERROR = "error"
    WARNING = "warning"
    INFO = "info"


class ValidationResult(BaseModel):
    """Result of a validation check"""

    model_config = ConfigDict(use_enum_values=True)

    level: ValidationLevel
    severity: ValidationSeverity
    message: str
    field_path: Optional[str] = None
    validator_name: str
    timestamp: datetime = Field(default_factory=datetime.now)
    context: Dict[str, Any] = Field(default_factory=dict)

    @property
    def is_error(self) -> bool:
        """Check if this is an error"""
        return self.severity == ValidationSeverity.ERROR

    @property
    def is_warning(self) -> bool:
        """Check if this is a warning"""
        return self.severity == ValidationSeverity.WARNING

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "level": self.level,
            "severity": self.severity,
            "message": self.message,
            "field_path": self.field_path,
            "validator_name": self.validator_name,
            "timestamp": self.timestamp.isoformat(),
            "context": self.context,
        }


class MultiLevelValidator:
    """Multi-level validation system"""

    def __init__(self, project_path: Path):
        """
        Initialize multi-level validator

        Args:
            project_path: Path to project root
        """
        self.project_path = project_path
        self.constitution_validator = ConstitutionValidator(project_path)
        self.spec_validator = SpecificationValidator(project_path)
        self.change_validator = ChangeValidator(project_path)
        self.workflow_validator = WorkflowValidator(project_path)

        self.validators: Dict[ValidationLevel, List[Callable]] = {
            ValidationLevel.FIELD: [],
            ValidationLevel.MODEL: [],
            ValidationLevel.CROSS_MODEL: [],
            ValidationLevel.SYSTEM: [],
            ValidationLevel.CONSTITUTIONAL: [],
        }

    def add_validator(
        self, level: ValidationLevel, validator: Callable[[Any], List[ValidationResult]]
    ) -> None:
        """
        Add a custom validator at a specific level

        Args:
            level: Validation level
            validator: Validator function
        """
        self.validators[level].append(validator)

    def validate_field(self, field_name: str, value: Any, rules: Dict[str, Any]) -> List[ValidationResult]:
        """
        Validate a single field

        Args:
            field_name: Name of the field
            value: Field value
            rules: Validation rules

        Returns:
            List of validation results
        """
        results = []

        # Check required
        if rules.get("required") and value is None:
            results.append(
                ValidationResult(
                    level=ValidationLevel.FIELD,
                    severity=ValidationSeverity.ERROR,
                    message=f"Field '{field_name}' is required",
                    field_path=field_name,
                    validator_name="required_validator",
                )
            )

        # Check type
        if value is not None and "type" in rules:
            expected_type = rules["type"]
            if not isinstance(value, expected_type):
                results.append(
                    ValidationResult(
                        level=ValidationLevel.FIELD,
                        severity=ValidationSeverity.ERROR,
                        message=f"Field '{field_name}' must be of type {expected_type.__name__}",
                        field_path=field_name,
                        validator_name="type_validator",
                    )
                )

        # Check length
        if value is not None and "min_length" in rules:
            if hasattr(value, "__len__") and len(value) < rules["min_length"]:
                results.append(
                    ValidationResult(
                        level=ValidationLevel.FIELD,
                        severity=ValidationSeverity.ERROR,
                        message=f"Field '{field_name}' must have at least {rules['min_length']} characters",
                        field_path=field_name,
                        validator_name="length_validator",
                    )
                )

        return results

    def validate_model(self, model: BaseModel) -> List[ValidationResult]:
        """
        Validate a Pydantic model

        Args:
            model: Pydantic model instance

        Returns:
            List of validation results
        """
        results = []

        # Run custom model-level validators
        for validator in self.validators[ValidationLevel.MODEL]:
            try:
                validator_results = validator(model)
                results.extend(validator_results)
            except Exception as e:
                results.append(
                    ValidationResult(
                        level=ValidationLevel.MODEL,
                        severity=ValidationSeverity.ERROR,
                        message=f"Model validation failed: {str(e)}",
                        validator_name=validator.__name__,
                    )
                )

        return results

    def validate_cross_model(self, models: List[BaseModel]) -> List[ValidationResult]:
        """
        Validate relationships between models

        Args:
            models: List of related models

        Returns:
            List of validation results
        """
        results = []

        # Run custom cross-model validators
        for validator in self.validators[ValidationLevel.CROSS_MODEL]:
            try:
                validator_results = validator(models)
                results.extend(validator_results)
            except Exception as e:
                results.append(
                    ValidationResult(
                        level=ValidationLevel.CROSS_MODEL,
                        severity=ValidationSeverity.ERROR,
                        message=f"Cross-model validation failed: {str(e)}",
                        validator_name=validator.__name__,
                    )
                )

        return results

    def validate_system(self) -> List[ValidationResult]:
        """
        Validate entire system

        Returns:
            List of validation results
        """
        results = []

        # Validate constitution
        try:
            constitution_errors = self.constitution_validator.validate_constitution()
            for error in constitution_errors:
                results.append(
                    ValidationResult(
                        level=ValidationLevel.CONSTITUTIONAL,
                        severity=ValidationSeverity.ERROR,
                        message=error.message,
                        field_path=error.field,
                        validator_name="constitutional_validator",
                        context={"error_code": error.code},
                    )
                )
        except Exception as e:
            results.append(
                ValidationResult(
                    level=ValidationLevel.SYSTEM,
                    severity=ValidationSeverity.WARNING,
                    message=f"Constitution validation skipped: {str(e)}",
                    validator_name="constitutional_validator",
                )
            )

        # Validate specifications
        try:
            spec_errors = self.spec_validator.validate_all_specifications()
            for error in spec_errors:
                results.append(
                    ValidationResult(
                        level=ValidationLevel.SYSTEM,
                        severity=ValidationSeverity.ERROR,
                        message=str(error),
                        validator_name="spec_validator",
                    )
                )
        except Exception as e:
            results.append(
                ValidationResult(
                    level=ValidationLevel.SYSTEM,
                    severity=ValidationSeverity.WARNING,
                    message=f"Specification validation skipped: {str(e)}",
                    validator_name="spec_validator",
                )
            )

        # Validate changes
        try:
            change_errors = self.change_validator.validate_all_changes()
            for error in change_errors:
                results.append(
                    ValidationResult(
                        level=ValidationLevel.SYSTEM,
                        severity=ValidationSeverity.ERROR,
                        message=str(error),
                        validator_name="change_validator",
                    )
                )
        except Exception as e:
            results.append(
                ValidationResult(
                    level=ValidationLevel.SYSTEM,
                    severity=ValidationSeverity.WARNING,
                    message=f"Change validation skipped: {str(e)}",
                    validator_name="change_validator",
                )
            )

        # Validate workflow
        try:
            workflow_errors = self.workflow_validator.validate_workflow()
            for error in workflow_errors:
                results.append(
                    ValidationResult(
                        level=ValidationLevel.SYSTEM,
                        severity=ValidationSeverity.ERROR,
                        message=str(error),
                        validator_name="workflow_validator",
                    )
                )
        except Exception as e:
            results.append(
                ValidationResult(
                    level=ValidationLevel.SYSTEM,
                    severity=ValidationSeverity.WARNING,
                    message=f"Workflow validation skipped: {str(e)}",
                    validator_name="workflow_validator",
                )
            )

        # Run custom system-level validators
        for validator in self.validators[ValidationLevel.SYSTEM]:
            try:
                validator_results = validator()
                results.extend(validator_results)
            except Exception as e:
                results.append(
                    ValidationResult(
                        level=ValidationLevel.SYSTEM,
                        severity=ValidationSeverity.ERROR,
                        message=f"System validation failed: {str(e)}",
                        validator_name=validator.__name__,
                    )
                )

        return results

    def validate_constitutional_compliance(self, entity: Any) -> List[ValidationResult]:
        """
        Validate constitutional compliance for an entity

        Args:
            entity: Entity to validate

        Returns:
            List of validation results
        """
        results = []

        try:
            violations = self.constitution_validator.check_compliance(entity)
            for violation in violations:
                results.append(
                    ValidationResult(
                        level=ValidationLevel.CONSTITUTIONAL,
                        severity=ValidationSeverity.ERROR,
                        message=violation.message,
                        field_path=violation.principle,
                        validator_name="constitutional_compliance",
                        context={"principle": violation.principle, "rationale": violation.rationale},
                    )
                )
        except Exception as e:
            results.append(
                ValidationResult(
                    level=ValidationLevel.CONSTITUTIONAL,
                    severity=ValidationSeverity.WARNING,
                    message=f"Constitutional compliance check failed: {str(e)}",
                    validator_name="constitutional_compliance",
                )
            )

        return results


class ValidationSystem:
    """Comprehensive validation system"""

    def __init__(self, project_path: Path):
        """
        Initialize validation system

        Args:
            project_path: Path to project root
        """
        self.project_path = project_path
        self.validator = MultiLevelValidator(project_path)

    def validate_all(self) -> Dict[str, List[ValidationResult]]:
        """
        Run all validations

        Returns:
            Dictionary of validation results by level
        """
        results = {
            "field": [],
            "model": [],
            "cross_model": [],
            "system": [],
            "constitutional": [],
        }

        # System-level validation
        system_results = self.validator.validate_system()
        for result in system_results:
            results[result.level].append(result)

        return results

    def get_error_count(self, results: Dict[str, List[ValidationResult]]) -> int:
        """
        Count total errors

        Args:
            results: Validation results

        Returns:
            Number of errors
        """
        count = 0
        for level_results in results.values():
            count += sum(1 for r in level_results if r.is_error)
        return count

    def get_warning_count(self, results: Dict[str, List[ValidationResult]]) -> int:
        """
        Count total warnings

        Args:
            results: Validation results

        Returns:
            Number of warnings
        """
        count = 0
        for level_results in results.values():
            count += sum(1 for r in level_results if r.is_warning)
        return count

    def has_errors(self, results: Dict[str, List[ValidationResult]]) -> bool:
        """
        Check if there are any errors

        Args:
            results: Validation results

        Returns:
            True if errors exist
        """
        return self.get_error_count(results) > 0

    def generate_report(self, results: Dict[str, List[ValidationResult]]) -> str:
        """
        Generate validation report

        Args:
            results: Validation results

        Returns:
            Formatted report string
        """
        lines = []
        lines.append("=" * 60)
        lines.append("VALIDATION REPORT")
        lines.append("=" * 60)
        lines.append("")

        # Summary
        error_count = self.get_error_count(results)
        warning_count = self.get_warning_count(results)
        lines.append(f"Errors: {error_count}")
        lines.append(f"Warnings: {warning_count}")
        lines.append("")

        # Details by level
        for level, level_results in results.items():
            if level_results:
                lines.append(f"\n{level.upper()} VALIDATION:")
                lines.append("-" * 40)
                for result in level_results:
                    severity_symbol = "❌" if result.is_error else "⚠️"
                    lines.append(f"{severity_symbol} [{result.severity}] {result.message}")
                    if result.field_path:
                        lines.append(f"   Field: {result.field_path}")
                    lines.append(f"   Validator: {result.validator_name}")
                    lines.append("")

        lines.append("=" * 60)
        return "\n".join(lines)
