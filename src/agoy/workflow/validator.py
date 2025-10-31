"""
Workflow Validator

Validates workflow transitions and phase prerequisites.
"""

from pathlib import Path
from typing import List, Optional
from pydantic import BaseModel, ConfigDict

from .models import WorkflowPhase


class ValidationError(BaseModel):
    """Represents a validation error"""
    model_config = ConfigDict(use_enum_values=True)
    
    phase: WorkflowPhase
    code: str
    message: str
    severity: str = "error"  # error, warning, info


class ValidationResult(BaseModel):
    """Result of workflow validation"""
    valid: bool
    errors: List[ValidationError] = []
    warnings: List[ValidationError] = []
    
    def add_error(self, phase: WorkflowPhase, code: str, message: str):
        """Add an error"""
        self.errors.append(ValidationError(
            phase=phase,
            code=code,
            message=message,
            severity="error"
        ))
        self.valid = False
    
    def add_warning(self, phase: WorkflowPhase, code: str, message: str):
        """Add a warning"""
        self.warnings.append(ValidationError(
            phase=phase,
            code=code,
            message=message,
            severity="warning"
        ))


class WorkflowValidator:
    """Validates workflow state and transitions"""
    
    def __init__(self, project_path: Path):
        self.project_path = project_path
        
    def validate_transition(
        self,
        from_phase: WorkflowPhase,
        to_phase: WorkflowPhase
    ) -> ValidationResult:
        """Validate if transition between phases is allowed"""
        result = ValidationResult(valid=True)
        
        # Define valid transitions
        valid_transitions = {
            WorkflowPhase.CONSTITUTION: [WorkflowPhase.SPECIFICATION],
            WorkflowPhase.SPECIFICATION: [WorkflowPhase.PLANNING],
            WorkflowPhase.PLANNING: [WorkflowPhase.IMPLEMENTATION, WorkflowPhase.SPECIFICATION],
            WorkflowPhase.IMPLEMENTATION: [WorkflowPhase.VALIDATION, WorkflowPhase.PLANNING],
            WorkflowPhase.VALIDATION: [WorkflowPhase.ARCHIVE, WorkflowPhase.IMPLEMENTATION],
            WorkflowPhase.ARCHIVE: [],  # Final state
        }
        
        if to_phase not in valid_transitions.get(from_phase, []):
            result.add_error(
                from_phase,
                "INVALID_TRANSITION",
                f"Cannot transition from {from_phase.value} to {to_phase.value}"
            )
        
        return result
    
    def validate_phase_prerequisites(self, phase: WorkflowPhase) -> ValidationResult:
        """Validate that prerequisites for entering a phase are met"""
        result = ValidationResult(valid=True)
        
        if phase == WorkflowPhase.CONSTITUTION:
            # Check if project structure exists
            if not self.project_path.exists():
                result.add_error(
                    phase,
                    "PROJECT_NOT_FOUND",
                    f"Project path does not exist: {self.project_path}"
                )
        
        elif phase == WorkflowPhase.SPECIFICATION:
            # Check if constitution exists
            constitution_path = self.project_path / "agoy-constitution.md"
            if not constitution_path.exists():
                result.add_error(
                    phase,
                    "CONSTITUTION_MISSING",
                    "Constitution file not found. Complete constitution phase first."
                )
        
        elif phase == WorkflowPhase.PLANNING:
            # Check if specifications exist
            specs_path = self.project_path / "agoy-specs"
            if not specs_path.exists() or not any(specs_path.iterdir()):
                result.add_error(
                    phase,
                    "SPECIFICATIONS_MISSING",
                    "No specifications found. Complete specification phase first."
                )
        
        elif phase == WorkflowPhase.IMPLEMENTATION:
            # Check if changes directory exists
            changes_path = self.project_path / "agoy-changes"
            if not changes_path.exists():
                result.add_warning(
                    phase,
                    "CHANGES_DIR_MISSING",
                    "Changes directory not found. It will be created."
                )
        
        elif phase == WorkflowPhase.VALIDATION:
            # Check if implementation has been done
            changes_path = self.project_path / "agoy-changes"
            if changes_path.exists():
                active_changes = [d for d in changes_path.iterdir() 
                                if d.is_dir() and d.name != "archive"]
                if not active_changes:
                    result.add_warning(
                        phase,
                        "NO_ACTIVE_CHANGES",
                        "No active changes found to validate."
                    )
        
        elif phase == WorkflowPhase.ARCHIVE:
            # Check if validation is complete
            # This would check validation results when implemented
            pass
        
        return result
    
    def validate_complete_workflow(self) -> ValidationResult:
        """Validate the entire workflow structure"""
        result = ValidationResult(valid=True)
        
        # Check project structure
        if not self.project_path.exists():
            result.add_error(
                WorkflowPhase.CONSTITUTION,
                "PROJECT_NOT_FOUND",
                f"Project path does not exist: {self.project_path}"
            )
            return result
        
        # Check each phase
        for phase in WorkflowPhase:
            phase_result = self.validate_phase_prerequisites(phase)
            result.errors.extend(phase_result.errors)
            result.warnings.extend(phase_result.warnings)
            if not phase_result.valid:
                result.valid = False
        
        return result
