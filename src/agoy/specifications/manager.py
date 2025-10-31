"""
AGOY Specification Manager Module

Provides comprehensive specification lifecycle management including:
- CRUD operations for specifications
- Template-based specification creation
- File system persistence
- Validation integration
- Workflow integration
- Version control
- Search and query capabilities

Part of Phase 2 Week 6: Enhanced Specifications
"""

import json
from pathlib import Path
from typing import List, Optional, Dict, Any
from datetime import datetime
from pydantic import ValidationError

from ..specifications.models import (
    Specification,
    SpecificationType,
    SpecificationStatus,
    Requirement,
    SpecificationSection,
    DesignDocument,
)
from ..specifications.validator import SpecificationValidator, ValidationReport
from ..exceptions import AgoyError


class SpecificationManagerError(AgoyError):
    """Base exception for specification manager errors"""
    pass


class SpecificationNotFoundError(SpecificationManagerError):
    """Raised when specification is not found"""
    pass


class SpecificationExistsError(SpecificationManagerError):
    """Raised when specification already exists"""
    pass


class SpecificationValidationError(SpecificationManagerError):
    """Raised when specification validation fails"""
    pass


class SpecificationManager:
    """
    Manages specification lifecycle including creation, reading, updating,
    deleting, and integration with workflow system.
    """

    def __init__(
        self,
        project_root: Path,
        validator: Optional[SpecificationValidator] = None,
        auto_validate: bool = True,
    ):
        """
        Initialize specification manager.

        Args:
            project_root: Root directory of the project
            validator: Specification validator instance (default: create new)
            auto_validate: Automatically validate before saving (default: True)
        """
        self.project_root = Path(project_root)
        self.specs_dir = self.project_root / "agoy-specs"
        self.validator = validator or SpecificationValidator()
        self.auto_validate = auto_validate

        # Ensure specs directory exists
        self.specs_dir.mkdir(parents=True, exist_ok=True)

    def create_specification(
        self,
        spec_id: str,
        title: str,
        spec_type: SpecificationType,
        summary: str,
        authors: List[str],
        requirements: Optional[List[Requirement]] = None,
        sections: Optional[List[SpecificationSection]] = None,
        design: Optional[DesignDocument] = None,
        version: str = "1.0.0",
        validate: Optional[bool] = None,
    ) -> Specification:
        """
        Create a new specification.

        Args:
            spec_id: Unique specification identifier
            title: Specification title
            spec_type: Type of specification
            summary: Brief summary
            authors: List of authors
            requirements: Optional list of requirements
            sections: Optional list of sections
            design: Optional design document
            version: Specification version (default: 1.0.0)
            validate: Override auto_validate setting

        Returns:
            Created specification instance

        Raises:
            SpecificationExistsError: If specification already exists
            SpecificationValidationError: If validation fails
        """
        # Check if specification already exists
        spec_path = self._get_spec_path(spec_id)
        if spec_path.exists():
            raise SpecificationExistsError(
                f"Specification '{spec_id}' already exists at {spec_path}"
            )

        # Create specification
        try:
            spec = Specification(
                id=spec_id,
                title=title,
                version=version,
                type=spec_type,
                status=SpecificationStatus.DRAFT,
                summary=summary,
                requirements=requirements or [],
                sections=sections or [],
                design=design,
                authors=authors,
                reviewers=[],
                related_specs=[],
            )
        except ValidationError as e:
            raise SpecificationValidationError(
                f"Failed to create specification: {str(e)}"
            ) from e

        # Validate if required
        should_validate = validate if validate is not None else self.auto_validate
        if should_validate:
            validation_report = self.validator.validate(spec)
            if not validation_report.is_valid:
                raise SpecificationValidationError(
                    f"Specification validation failed:\n{validation_report.to_markdown()}"
                )

        # Save specification
        self.save_specification(spec)

        return spec

    def get_specification(self, spec_id: str) -> Specification:
        """
        Load specification from file.

        Args:
            spec_id: Specification identifier

        Returns:
            Specification instance

        Raises:
            SpecificationNotFoundError: If specification not found
        """
        spec_path = self._get_spec_path(spec_id)
        if not spec_path.exists():
            raise SpecificationNotFoundError(
                f"Specification '{spec_id}' not found at {spec_path}"
            )

        # Read specification file
        try:
            with open(spec_path, "r", encoding="utf-8") as f:
                spec_data = json.load(f)

            # Convert to Specification model
            spec = Specification.model_validate(spec_data)
            return spec

        except (json.JSONDecodeError, ValidationError) as e:
            raise SpecificationManagerError(
                f"Failed to load specification '{spec_id}': {str(e)}"
            ) from e

    def update_specification(
        self,
        spec_id: str,
        updates: Dict[str, Any],
        validate: Optional[bool] = None,
    ) -> Specification:
        """
        Update an existing specification.

        Args:
            spec_id: Specification identifier
            updates: Dictionary of fields to update
            validate: Override auto_validate setting

        Returns:
            Updated specification instance

        Raises:
            SpecificationNotFoundError: If specification not found
            SpecificationValidationError: If validation fails
        """
        # Load existing specification
        spec = self.get_specification(spec_id)

        # Update fields
        spec_dict = spec.model_dump()
        spec_dict.update(updates)

        # Update timestamp
        spec_dict["updated_at"] = datetime.now()

        # Create updated specification
        try:
            updated_spec = Specification.model_validate(spec_dict)
        except ValidationError as e:
            raise SpecificationValidationError(
                f"Failed to update specification: {str(e)}"
            ) from e

        # Validate if required
        should_validate = validate if validate is not None else self.auto_validate
        if should_validate:
            validation_report = self.validator.validate(updated_spec)
            if not validation_report.is_valid:
                raise SpecificationValidationError(
                    f"Specification validation failed:\n{validation_report.to_markdown()}"
                )

        # Save updated specification
        self.save_specification(updated_spec)

        return updated_spec

    def delete_specification(self, spec_id: str, archive: bool = True) -> bool:
        """
        Delete or archive a specification.

        Args:
            spec_id: Specification identifier
            archive: If True, move to archive instead of deleting (default: True)

        Returns:
            True if deleted/archived successfully

        Raises:
            SpecificationNotFoundError: If specification not found
        """
        spec_path = self._get_spec_path(spec_id)
        if not spec_path.exists():
            raise SpecificationNotFoundError(
                f"Specification '{spec_id}' not found at {spec_path}"
            )

        if archive:
            # Load spec and update status
            spec = self.get_specification(spec_id)
            spec.status = SpecificationStatus.ARCHIVED
            spec.updated_at = datetime.now()
            self.save_specification(spec)
        else:
            # Delete file
            spec_path.unlink()

        return True

    def save_specification(self, spec: Specification) -> Path:
        """
        Save specification to file.

        Args:
            spec: Specification instance to save

        Returns:
            Path to saved specification file
        """
        spec_path = self._get_spec_path(spec.id)

        # Ensure parent directory exists
        spec_path.parent.mkdir(parents=True, exist_ok=True)

        # Save as JSON
        with open(spec_path, "w", encoding="utf-8") as f:
            json.dump(
                spec.model_dump(mode="json"),
                f,
                indent=2,
                ensure_ascii=False,
            )

        return spec_path

    def list_specifications(
        self,
        spec_type: Optional[SpecificationType] = None,
        status: Optional[SpecificationStatus] = None,
    ) -> List[Specification]:
        """
        List all specifications with optional filtering.

        Args:
            spec_type: Filter by specification type
            status: Filter by specification status

        Returns:
            List of specification instances
        """
        specifications = []

        # Find all spec.json files
        for spec_file in self.specs_dir.rglob("spec.json"):
            try:
                with open(spec_file, "r", encoding="utf-8") as f:
                    spec_data = json.load(f)
                spec = Specification.model_validate(spec_data)

                # Apply filters
                if spec_type and spec.type != spec_type:
                    continue
                if status and spec.status != status:
                    continue

                specifications.append(spec)

            except (json.JSONDecodeError, ValidationError):
                # Skip invalid specifications
                continue

        return specifications

    def search_specifications(
        self,
        query: str,
        fields: Optional[List[str]] = None,
    ) -> List[Specification]:
        """
        Search specifications by text query.

        Args:
            query: Search query string
            fields: Fields to search in (default: title, summary, requirements)

        Returns:
            List of matching specification instances
        """
        fields = fields or ["title", "summary"]
        query_lower = query.lower()
        results = []

        for spec in self.list_specifications():
            # Search in specified fields
            matches = False

            if "title" in fields and query_lower in spec.title.lower():
                matches = True
            if "summary" in fields and query_lower in spec.summary.lower():
                matches = True
            if "requirements" in fields:
                for req in spec.requirements:
                    if query_lower in req.description.lower():
                        matches = True
                        break

            if matches:
                results.append(spec)

        return results

    def validate_specification(
        self,
        spec: Specification,
        strict: bool = False,
    ) -> ValidationReport:
        """
        Validate a specification.

        Args:
            spec: Specification to validate
            strict: Use strict validation (fail on warnings)

        Returns:
            Validation report
        """
        report = self.validator.validate(spec)

        if strict and (report.warnings or not report.is_valid):
            raise SpecificationValidationError(
                f"Strict validation failed:\n{report.to_markdown()}"
            )

        return report

    def export_to_markdown(self, spec_id: str, output_path: Optional[Path] = None) -> Path:
        """
        Export specification to markdown format.

        Args:
            spec_id: Specification identifier
            output_path: Optional output path (default: same dir as spec)

        Returns:
            Path to exported markdown file

        Raises:
            SpecificationNotFoundError: If specification not found
        """
        spec = self.get_specification(spec_id)

        # Determine output path
        if output_path is None:
            spec_path = self._get_spec_path(spec_id)
            output_path = spec_path.parent / "spec.md"

        # Export to markdown
        markdown_content = spec.to_markdown()

        # Write to file
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(markdown_content)

        return output_path

    def get_statistics(self) -> Dict[str, Any]:
        """
        Get specification statistics.

        Returns:
            Dictionary with statistics (counts by type, status, etc.)
        """
        specs = self.list_specifications()

        stats = {
            "total": len(specs),
            "by_type": {},
            "by_status": {},
            "by_author": {},
            "total_requirements": 0,
            "total_word_count": 0,
            "average_coverage": 0,
        }

        coverage_sum = 0

        for spec in specs:
            # Count by type
            spec_type = spec.type.value if hasattr(spec.type, "value") else spec.type
            stats["by_type"][spec_type] = stats["by_type"].get(spec_type, 0) + 1

            # Count by status
            spec_status = spec.status.value if hasattr(spec.status, "value") else spec.status
            stats["by_status"][spec_status] = stats["by_status"].get(spec_status, 0) + 1

            # Count by author
            for author in spec.authors:
                stats["by_author"][author] = stats["by_author"].get(author, 0) + 1

            # Aggregate metrics
            stats["total_requirements"] += len(spec.requirements)
            stats["total_word_count"] += spec.total_word_count
            coverage_sum += spec.requirements_coverage

        # Calculate average coverage
        if len(specs) > 0:
            stats["average_coverage"] = coverage_sum / len(specs)

        return stats

    def _get_spec_path(self, spec_id: str) -> Path:
        """
        Get file path for a specification.

        Args:
            spec_id: Specification identifier

        Returns:
            Path to specification file
        """
        # Use spec_id as directory name, spec.json as filename
        return self.specs_dir / spec_id / "spec.json"

    def integrate_with_workflow(
        self,
        spec_id: str,
        workflow_phase: str,
    ) -> bool:
        """
        Integrate specification with workflow system.

        Args:
            spec_id: Specification identifier
            workflow_phase: Workflow phase to integrate with

        Returns:
            True if integration successful

        Raises:
            SpecificationNotFoundError: If specification not found
        """
        spec = self.get_specification(spec_id)

        # Update status based on workflow phase
        phase_status_mapping = {
            "constitution": SpecificationStatus.DRAFT,
            "specification": SpecificationStatus.REVIEW,
            "planning": SpecificationStatus.APPROVED,
            "implementation": SpecificationStatus.IMPLEMENTED,
        }

        if workflow_phase in phase_status_mapping:
            spec.status = phase_status_mapping[workflow_phase]
            spec.updated_at = datetime.now()
            self.save_specification(spec)

        return True
