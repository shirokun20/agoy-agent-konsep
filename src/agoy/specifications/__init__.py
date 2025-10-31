"""
Specification system package.

This package provides comprehensive specification management capabilities
including models, validation, verification, lifecycle management, and integration
with the workflow engine.
"""

from .models import (
    AcceptanceCriteria,
    DesignDocument,
    Requirement,
    RequirementPriority,
    Specification,
    SpecificationSection,
    SpecificationStatus,
    SpecificationType,
)
from .validator import (
    ValidationIssue,
    ValidationReport,
    SpecificationValidator,
)
from .verifier import (
    VerificationIssue,
    VerificationReport,
    CodeElement,
    CodeElementType,
    RequirementCoverage,
    VerificationCategory,
    SpecificationVerifier,
)
from .manager import (
    SpecificationManager,
    SpecificationManagerError,
    SpecificationNotFoundError,
    SpecificationExistsError,
    SpecificationValidationError,
)

__all__ = [
    # Enums
    "SpecificationType",
    "RequirementPriority",
    "SpecificationStatus",
    # Models
    "AcceptanceCriteria",
    "Requirement",
    "SpecificationSection",
    "DesignDocument",
    "Specification",
    # Validation
    "ValidationIssue",
    "ValidationReport",
    "SpecificationValidator",
    # Verification
    "VerificationIssue",
    "VerificationReport",
    "CodeElement",
    "CodeElementType",
    "RequirementCoverage",
    "VerificationCategory",
    "SpecificationVerifier",
    # Management
    "SpecificationManager",
    "SpecificationManagerError",
    "SpecificationNotFoundError",
    "SpecificationExistsError",
    "SpecificationValidationError",
]
