"""
Workflow Integration Module

Integrates the workflow engine with Phase 1 & 2 modules:
- Constitution management
- Change management
- Project management
- Specification management (Phase 2 Week 6)

This module provides the glue between workflow phases and concrete actions.
"""

from pathlib import Path
from typing import Optional, Dict, Any, List

from agoy.constitution import ConstitutionalEngine, Constitution
from agoy.changes import ChangeManager, ChangeProposal, ChangeState
from agoy.project import ProjectManager, ProjectContext
from agoy.specifications import (
    SpecificationManager,
    SpecificationValidator,
    Specification,
    SpecificationType,
    SpecificationStatus,
)
from agoy.workflow.models import WorkflowPhase


class WorkflowIntegration:
    """
    Integration layer between workflow engine and Phase 1 modules.
    
    Maps workflow phases to appropriate actions in constitution, changes,
    and project modules.
    """
    
    def __init__(self, project_path: Path):
        """
        Initialize workflow integration.
        
        Args:
            project_path: Path to project root
        """
        self.project_path = project_path
        
        # Initialize Phase 1 modules
        self.constitution_engine = ConstitutionalEngine(project_path)
        self.change_manager = ChangeManager(project_path)
        self.project_manager = ProjectManager(project_path)
        
        # Initialize Phase 2 modules
        self.spec_manager = SpecificationManager(project_path, auto_validate=True)
        self.spec_validator = SpecificationValidator()
        
    def on_enter_constitution_phase(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Actions when entering constitution phase.
        
        Args:
            context: Workflow context
            
        Returns:
            Updated context with constitution info
        """
        result = {
            "phase": "constitution",
            "actions_available": [
                "create_constitution",
                "update_principles",
                "validate_constitution"
            ],
            "prerequisites": {
                "project_path_exists": self.project_path.exists(),
            }
        }
        
        # Check if constitution already exists
        constitution_file = self.project_path / "agoy-constitution.yaml"
        result["constitution_exists"] = constitution_file.exists()
        
        if constitution_file.exists():
            # Load existing constitution
            try:
                constitution = self.constitution_engine.load_constitution()
                result["constitution_loaded"] = True
                result["project_name"] = constitution.project_name
                result["governance_model"] = constitution.governance_model.value
            except Exception as e:
                result["constitution_loaded"] = False
                result["error"] = str(e)
        
        return result
    
    def on_enter_specification_phase(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Actions when entering specification phase.
        
        Args:
            context: Workflow context
            
        Returns:
            Updated context with specification info and validation results
        """
        result = {
            "phase": "specification",
            "actions_available": [
                "create_spec",
                "update_spec",
                "validate_spec",
                "list_specs",
                "export_spec_to_markdown"
            ],
            "prerequisites": {
                "constitution_exists": (self.project_path / "agoy-constitution.yaml").exists(),
            }
        }
        
        # Check specs directory
        specs_path = self.project_path / "agoy-specs"
        result["specs_dir_exists"] = specs_path.exists()
        
        # Load and validate specifications
        try:
            specs = self.spec_manager.list_specifications()
            result["spec_count"] = len(specs)
            result["specifications"] = []
            
            # Validate each specification
            validation_results = []
            all_valid = True
            
            for spec in specs:
                spec_info = {
                    "id": spec.id,
                    "title": spec.title,
                    "type": spec.type.value if hasattr(spec.type, "value") else spec.type,
                    "status": spec.status.value if hasattr(spec.status, "value") else spec.status,
                    "requirements_count": len(spec.requirements),
                    "requirements_coverage": spec.requirements_coverage,
                }
                
                # Validate specification
                validation_report = self.spec_validator.validate(spec)
                spec_info["validation"] = {
                    "is_valid": validation_report.is_valid,
                    "errors": len(validation_report.errors),
                    "warnings": len(validation_report.warnings),
                }
                
                if not validation_report.is_valid:
                    all_valid = False
                    spec_info["validation"]["error_messages"] = [
                        issue.message for issue in validation_report.errors
                    ]
                
                result["specifications"].append(spec_info)
                validation_results.append(validation_report)
            
            # Add quality metrics
            result["quality_metrics"] = self.get_specification_quality_metrics(specs)
            result["all_specifications_valid"] = all_valid
            result["can_proceed_to_planning"] = all_valid and len(specs) > 0
            
        except Exception as e:
            result["spec_count"] = 0
            result["specifications"] = []
            result["error"] = str(e)
            result["can_proceed_to_planning"] = False
        
        return result
    
    def on_enter_planning_phase(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Actions when entering planning phase.
        
        Args:
            context: Workflow context
            
        Returns:
            Updated context with planning info
        """
        result = {
            "phase": "planning",
            "actions_available": [
                "create_implementation_plan",
                "create_technical_design",
                "estimate_effort"
            ],
            "prerequisites": {
                "constitution_exists": (self.project_path / "agoy-constitution.yaml").exists(),
                "specs_exist": (self.project_path / "agoy-specs").exists(),
            }
        }
        
        return result
    
    def on_enter_implementation_phase(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Actions when entering implementation phase.
        
        Args:
            context: Workflow context
            
        Returns:
            Updated context with implementation info
        """
        result = {
            "phase": "implementation",
            "actions_available": [
                "create_change",
                "update_change",
                "track_progress",
                "list_changes"
            ],
            "prerequisites": {
                "constitution_exists": (self.project_path / "agoy-constitution.yaml").exists(),
                "specs_exist": (self.project_path / "agoy-specs").exists(),
            }
        }
        
        # Get active changes
        changes_path = self.project_path / "agoy-changes" / "active"
        if changes_path.exists():
            active_changes = [d.name for d in changes_path.iterdir() if d.is_dir()]
            result["active_changes"] = active_changes
            result["active_change_count"] = len(active_changes)
        else:
            result["active_changes"] = []
            result["active_change_count"] = 0
        
        return result
    
    def on_enter_validation_phase(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Actions when entering validation phase.
        
        Args:
            context: Workflow context
            
        Returns:
            Updated context with validation info
        """
        result = {
            "phase": "validation",
            "actions_available": [
                "validate_changes",
                "validate_against_specs",
                "validate_constitution_compliance"
            ],
            "prerequisites": {
                "constitution_exists": (self.project_path / "agoy-constitution.yaml").exists(),
                "specs_exist": (self.project_path / "agoy-specs").exists(),
                "changes_exist": (self.project_path / "agoy-changes").exists(),
            }
        }
        
        return result
    
    def on_enter_archive_phase(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Actions when entering archive phase.
        
        Args:
            context: Workflow context
            
        Returns:
            Updated context with archive info
        """
        result = {
            "phase": "archive",
            "actions_available": [
                "archive_changes",
                "generate_report",
                "create_changelog"
            ],
            "prerequisites": {
                "validation_passed": context.get("validation_passed", False),
            }
        }
        
        return result
    
    def get_phase_handler(self, phase: WorkflowPhase):
        """
        Get the appropriate handler for a workflow phase.
        
        Args:
            phase: The workflow phase
            
        Returns:
            Handler function for the phase
        """
        handlers = {
            WorkflowPhase.CONSTITUTION: self.on_enter_constitution_phase,
            WorkflowPhase.SPECIFICATION: self.on_enter_specification_phase,
            WorkflowPhase.PLANNING: self.on_enter_planning_phase,
            WorkflowPhase.IMPLEMENTATION: self.on_enter_implementation_phase,
            WorkflowPhase.VALIDATION: self.on_enter_validation_phase,
            WorkflowPhase.ARCHIVE: self.on_enter_archive_phase,
        }
        
        return handlers.get(phase)
    
    # Helper methods for specific operations
    
    def create_constitution_for_project(
        self,
        project_name: str,
        governance_model: str,
        programming_languages: List[str]
    ) -> Constitution:
        """
        Create a constitution for the project.
        
        Args:
            project_name: Name of the project
            governance_model: Governance model (startup, enterprise, opensource)
            programming_languages: List of programming languages
            
        Returns:
            Created Constitution
        """
        from agoy.constitution import GovernanceModel
        
        # Convert string to GovernanceModel enum
        gov_model_map = {
            "startup": GovernanceModel.STARTUP,
            "enterprise": GovernanceModel.ENTERPRISE,
            "democratic": GovernanceModel.DEMOCRATIC,
            "benevolent": GovernanceModel.BENEVOLENT,
            "committee": GovernanceModel.COMMITTEE,
            "technical": GovernanceModel.TECHNICAL,
        }
        
        gov_model = gov_model_map.get(governance_model.lower(), GovernanceModel.STARTUP)
        
        constitution = self.constitution_engine.create_constitution(
            project_name=project_name,
            governance_model=gov_model,
            programming_languages=programming_languages
        )
        
        # Save to file
        self.constitution_engine.save_constitution(constitution)
        
        return constitution
    
    def create_change_proposal(
        self,
        change_id: str,
        title: str,
        why: str,
        what: str,
        change_type: str,
        impact_level: str,
        created_by: str
    ) -> ChangeProposal:
        """
        Create a change proposal.
        
        Args:
            change_id: Unique change ID
            title: Change title
            why: Why this change is needed
            what: What will change
            change_type: Type of change (feature, bugfix, refactor, etc.)
            impact_level: Impact level (low, medium, high, breaking)
            created_by: Creator name
            
        Returns:
            Created ChangeProposal
        """
        from agoy.changes import ChangeType, ImpactLevel
        
        # Convert strings to enums
        type_map = {
            "feature": ChangeType.FEATURE,
            "bugfix": ChangeType.BUGFIX,
            "refactor": ChangeType.REFACTOR,
            "architecture": ChangeType.ARCHITECTURE,
            "documentation": ChangeType.DOCUMENTATION,
            "performance": ChangeType.PERFORMANCE,
        }
        
        impact_map = {
            "low": ImpactLevel.LOW,
            "medium": ImpactLevel.MEDIUM,
            "high": ImpactLevel.HIGH,
            "critical": ImpactLevel.CRITICAL,
        }
        
        change_type_enum = type_map.get(change_type.lower(), ChangeType.FEATURE)
        impact_level_enum = impact_map.get(impact_level.lower(), ImpactLevel.MEDIUM)
        
        change = self.change_manager.create_change(
            change_id=change_id,
            title=title,
            why=why,
            what=what,
            change_type=change_type_enum,
            impact_level=impact_level_enum,
            created_by=created_by
        )
        
        return change
    
    def get_project_context(self) -> Optional[ProjectContext]:
        """
        Get the current project context.
        
        Returns:
            ProjectContext if available
        """
        return self.project_manager.load_context()
    
    # Specification management methods (Phase 2 Week 6)
    
    def create_specification(
        self,
        spec_id: str,
        title: str,
        spec_type: str,
        summary: str,
        authors: List[str],
    ) -> Specification:
        """
        Create a new specification.
        
        Args:
            spec_id: Unique specification ID
            title: Specification title
            spec_type: Type of specification (feature, api, data, architecture, etc.)
            summary: Brief summary
            authors: List of authors
            
        Returns:
            Created Specification
        """
        # Convert string to SpecificationType enum
        type_map = {
            "feature": SpecificationType.FEATURE,
            "api": SpecificationType.API,
            "data": SpecificationType.DATA,
            "architecture": SpecificationType.ARCHITECTURE,
            "integration": SpecificationType.INTEGRATION,
            "security": SpecificationType.SECURITY,
            "performance": SpecificationType.PERFORMANCE,
        }
        
        spec_type_enum = type_map.get(spec_type.lower(), SpecificationType.FEATURE)
        
        spec = self.spec_manager.create_specification(
            spec_id=spec_id,
            title=title,
            spec_type=spec_type_enum,
            summary=summary,
            authors=authors,
            requirements=[],  # Start with empty requirements
            sections=[],      # Start with empty sections
            validate=False,   # Skip validation for workflow-created specs
        )
        
        return spec
    
    def validate_specifications(self) -> Dict[str, Any]:
        """
        Validate all specifications in the project.
        
        Returns:
            Validation summary with results for each specification
        """
        specs = self.spec_manager.list_specifications()
        
        results = {
            "total_specs": len(specs),
            "valid_specs": 0,
            "invalid_specs": 0,
            "specs_with_warnings": 0,
            "validation_reports": []
        }
        
        for spec in specs:
            validation_report = self.spec_validator.validate(spec)
            
            report_summary = {
                "spec_id": spec.id,
                "spec_title": spec.title,
                "is_valid": validation_report.is_valid,
                "errors": len(validation_report.errors),
                "warnings": len(validation_report.warnings),
            }
            
            if validation_report.is_valid:
                results["valid_specs"] += 1
            else:
                results["invalid_specs"] += 1
                report_summary["error_messages"] = [
                    issue.message for issue in validation_report.errors
                ]
            
            if validation_report.warnings:
                results["specs_with_warnings"] += 1
                report_summary["warning_messages"] = [
                    issue.message for issue in validation_report.warnings
                ]
            
            results["validation_reports"].append(report_summary)
        
        results["all_valid"] = results["invalid_specs"] == 0
        
        return results
    
    def get_specification_quality_metrics(self, specs: List[Specification]) -> Dict[str, Any]:
        """
        Calculate quality metrics for specifications.
        
        Args:
            specs: List of specifications
            
        Returns:
            Quality metrics dictionary
        """
        if not specs:
            return {
                "total_specifications": 0,
                "average_requirements_coverage": 0,
                "average_word_count": 0,
                "specifications_by_status": {},
                "specifications_by_type": {},
            }
        
        total_coverage = sum(spec.requirements_coverage for spec in specs)
        total_words = sum(spec.total_word_count for spec in specs)
        
        # Count by status
        by_status = {}
        for spec in specs:
            status = spec.status.value if hasattr(spec.status, "value") else spec.status
            by_status[status] = by_status.get(status, 0) + 1
        
        # Count by type
        by_type = {}
        for spec in specs:
            spec_type = spec.type.value if hasattr(spec.type, "value") else spec.type
            by_type[spec_type] = by_type.get(spec_type, 0) + 1
        
        return {
            "total_specifications": len(specs),
            "average_requirements_coverage": total_coverage / len(specs),
            "average_word_count": total_words / len(specs),
            "specifications_by_status": by_status,
            "specifications_by_type": by_type,
            "approved_specifications": by_status.get("approved", 0),
            "draft_specifications": by_status.get("draft", 0),
        }
    
    def can_transition_from_specification_phase(self) -> tuple[bool, List[str]]:
        """
        Check if project can transition from specification phase to planning.
        
        This is a quality gate that ensures:
        - At least one specification exists
        - All specifications are valid
        - At least one specification is approved
        
        Returns:
            Tuple of (can_transition, list of blocking issues)
        """
        issues = []
        
        # Check if specifications exist
        specs = self.spec_manager.list_specifications()
        if not specs:
            issues.append("No specifications found. Create at least one specification.")
            return False, issues
        
        # Validate all specifications
        validation_results = self.validate_specifications()
        if not validation_results["all_valid"]:
            issues.append(
                f"{validation_results['invalid_specs']} specification(s) have validation errors. "
                "Fix all errors before proceeding."
            )
        
        # Check for approved specifications
        approved_count = 0
        for spec in specs:
            if spec.status == SpecificationStatus.APPROVED:
                approved_count += 1
        
        if approved_count == 0:
            issues.append(
                "No approved specifications found. At least one specification must be "
                "approved before proceeding to planning phase."
            )
        
        # Check quality metrics
        metrics = self.get_specification_quality_metrics(specs)
        if metrics["average_requirements_coverage"] < 80:
            issues.append(
                f"Average requirements coverage is {metrics['average_requirements_coverage']:.1f}%. "
                "Target is at least 80%."
            )
        
        can_transition = len(issues) == 0
        return can_transition, issues
