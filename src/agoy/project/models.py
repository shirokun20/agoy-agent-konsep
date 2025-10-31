"""
AGOY Agent v3.0 - Project Context Models

This module defines the data models for project context management.
Inspired by OpenSpec's project.md structure.
"""

from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Dict, List, Optional

from pydantic import BaseModel, Field, field_validator


class WorkflowPhase(str, Enum):
    """Workflow phases in AGOY Agent"""
    
    INITIALIZATION = "initialization"
    SPECIFICATION = "specification"
    DESIGN = "design"
    IMPLEMENTATION = "implementation"
    TESTING = "testing"
    REVIEW = "review"
    DEPLOYMENT = "deployment"
    MAINTENANCE = "maintenance"


class ProjectType(str, Enum):
    """Types of projects"""
    
    WEB_APPLICATION = "web_application"
    MOBILE_APPLICATION = "mobile_application"
    DESKTOP_APPLICATION = "desktop_application"
    API_SERVICE = "api_service"
    LIBRARY = "library"
    CLI_TOOL = "cli_tool"
    MICROSERVICE = "microservice"
    FULLSTACK = "fullstack"
    DATA_PIPELINE = "data_pipeline"
    ML_MODEL = "ml_model"
    OTHER = "other"


class ArchitecturePattern(str, Enum):
    """Common architecture patterns"""
    
    MVC = "mvc"
    MVVM = "mvvm"
    CLEAN_ARCHITECTURE = "clean_architecture"
    HEXAGONAL = "hexagonal"
    LAYERED = "layered"
    MICROSERVICES = "microservices"
    EVENT_DRIVEN = "event_driven"
    SERVERLESS = "serverless"
    MONOLITHIC = "monolithic"
    OTHER = "other"


class TechnologyStack(BaseModel):
    """Technology stack information"""
    
    primary_language: str = Field(..., min_length=1, description="Primary programming language")
    language_version: Optional[str] = Field(None, description="Language version")
    framework: Optional[str] = Field(None, description="Primary framework")
    framework_version: Optional[str] = Field(None, description="Framework version")
    additional_languages: List[str] = Field(default_factory=list, description="Additional languages used")
    dependencies: Dict[str, str] = Field(default_factory=dict, description="Key dependencies with versions")
    package_manager: Optional[str] = Field(None, description="Package manager (npm, pip, etc.)")
    build_tool: Optional[str] = Field(None, description="Build tool")
    testing_framework: Optional[str] = Field(None, description="Testing framework")
    linter: Optional[str] = Field(None, description="Code linter")
    formatter: Optional[str] = Field(None, description="Code formatter")


class ProjectConventions(BaseModel):
    """Project conventions and standards"""
    
    code_style: Optional[str] = Field(None, description="Code style guide")
    naming_conventions: Dict[str, str] = Field(default_factory=dict, description="Naming conventions by type")
    file_organization: Optional[str] = Field(None, description="File organization principles")
    documentation_standards: Optional[str] = Field(None, description="Documentation standards")
    commit_message_format: Optional[str] = Field(None, description="Commit message format")
    branch_naming: Optional[str] = Field(None, description="Branch naming convention")


class QualityGateConfig(BaseModel):
    """Quality gate configuration"""
    
    phase: WorkflowPhase = Field(..., description="Workflow phase this gate applies to")
    required_checks: List[str] = Field(default_factory=list, description="Required checks to pass")
    automated_checks: List[str] = Field(default_factory=list, description="Automated validation checks")
    review_required: bool = Field(default=False, description="Whether human review is required")
    min_test_coverage: Optional[float] = Field(None, ge=0, le=100, description="Minimum test coverage %")


class DomainContext(BaseModel):
    """Business domain context"""
    
    business_domain: str = Field(..., min_length=1, description="Business domain/industry")
    domain_terminology: Dict[str, str] = Field(default_factory=dict, description="Domain-specific terms")
    business_rules: List[str] = Field(default_factory=list, description="Key business rules")
    compliance_requirements: List[str] = Field(default_factory=list, description="Compliance requirements")


class TeamConfiguration(BaseModel):
    """Team structure and collaboration"""
    
    team_structure: Optional[str] = Field(None, description="Team organization structure")
    roles_responsibilities: Dict[str, str] = Field(default_factory=dict, description="Roles and responsibilities")
    communication_channels: List[str] = Field(default_factory=list, description="Communication channels")
    decision_making: Optional[str] = Field(None, description="Decision-making process")


class DeploymentConfig(BaseModel):
    """Deployment configuration"""
    
    deployment_strategy: Optional[str] = Field(None, description="Deployment strategy")
    environments: List[str] = Field(default_factory=list, description="Deployment environments")
    deployment_tools: List[str] = Field(default_factory=list, description="Deployment tools")
    rollback_procedures: Optional[str] = Field(None, description="Rollback procedures")


class ProjectMetadata(BaseModel):
    """Project metadata"""
    
    project_name: str = Field(..., min_length=1, description="Project name")
    project_type: ProjectType = Field(..., description="Type of project")
    description: str = Field(..., min_length=10, description="Project description")
    goals: List[str] = Field(default_factory=list, description="Project goals")
    created_date: datetime = Field(default_factory=datetime.now, description="Project creation date")
    updated_date: datetime = Field(default_factory=datetime.now, description="Last update date")
    constitution_path: Optional[str] = Field(None, description="Path to constitution file")
    version: str = Field(default="0.1.0", description="Project version")


class WorkflowState(BaseModel):
    """Current workflow state"""
    
    current_phase: WorkflowPhase = Field(default=WorkflowPhase.INITIALIZATION, description="Current workflow phase")
    phase_started_at: datetime = Field(default_factory=datetime.now, description="When current phase started")
    completed_phases: List[WorkflowPhase] = Field(default_factory=list, description="Completed phases")
    progress_percentage: float = Field(default=0.0, ge=0, le=100, description="Overall progress %")
    active_changes_count: int = Field(default=0, ge=0, description="Number of active changes")
    last_milestone: Optional[str] = Field(None, description="Last completed milestone")
    next_milestone: Optional[str] = Field(None, description="Next milestone")


class ProjectStructure(BaseModel):
    """Project directory structure"""
    
    root_path: str = Field(..., description="Project root path")
    key_directories: Dict[str, str] = Field(default_factory=dict, description="Key directories and their purposes")
    configuration_files: List[str] = Field(default_factory=list, description="Important configuration files")
    agoy_specs_path: str = Field(default="agoy-specs", description="Path to specifications directory")
    agoy_changes_path: str = Field(default="agoy-changes", description="Path to changes directory")


class ProjectContext(BaseModel):
    """Complete project context"""
    
    metadata: ProjectMetadata = Field(..., description="Project metadata")
    technology_stack: TechnologyStack = Field(..., description="Technology stack")
    conventions: ProjectConventions = Field(default_factory=ProjectConventions, description="Project conventions")
    workflow: WorkflowState = Field(default_factory=WorkflowState, description="Workflow state")
    structure: ProjectStructure = Field(..., description="Project structure")
    architecture_pattern: Optional[ArchitecturePattern] = Field(None, description="Architecture pattern")
    domain_context: Optional[DomainContext] = Field(None, description="Domain context")
    quality_gates: List[QualityGateConfig] = Field(default_factory=list, description="Quality gates configuration")
    team: Optional[TeamConfiguration] = Field(None, description="Team configuration")
    deployment: Optional[DeploymentConfig] = Field(None, description="Deployment configuration")
    notes: Dict[str, str] = Field(default_factory=dict, description="Additional notes")
    
    @field_validator('metadata')
    def validate_metadata(cls, v):
        """Validate project metadata"""
        if not v.project_name.strip():
            raise ValueError("Project name cannot be empty")
        return v
    
    def update_timestamp(self):
        """Update the last updated timestamp"""
        self.metadata.updated_date = datetime.now()
    
    def advance_phase(self, next_phase: WorkflowPhase) -> bool:
        """
        Advance to the next workflow phase.
        
        Args:
            next_phase: The next phase to move to
            
        Returns:
            True if phase was advanced, False if invalid transition
        """
        # Check if we're not going backwards
        phase_order = list(WorkflowPhase)
        current_idx = phase_order.index(self.workflow.current_phase)
        next_idx = phase_order.index(next_phase)
        
        if next_idx <= current_idx:
            return False
        
        # Mark current phase as completed
        if self.workflow.current_phase not in self.workflow.completed_phases:
            self.workflow.completed_phases.append(self.workflow.current_phase)
        
        # Move to next phase
        self.workflow.current_phase = next_phase
        self.workflow.phase_started_at = datetime.now()
        
        # Update progress (each phase is roughly equal weight)
        self.workflow.progress_percentage = (len(self.workflow.completed_phases) / len(phase_order)) * 100
        
        self.update_timestamp()
        return True
    
    def get_phase_description(self) -> str:
        """Get description of current phase"""
        descriptions = {
            WorkflowPhase.INITIALIZATION: "Setting up project structure and context",
            WorkflowPhase.SPECIFICATION: "Defining requirements and specifications",
            WorkflowPhase.DESIGN: "Designing architecture and components",
            WorkflowPhase.IMPLEMENTATION: "Implementing features and functionality",
            WorkflowPhase.TESTING: "Testing and quality assurance",
            WorkflowPhase.REVIEW: "Code review and validation",
            WorkflowPhase.DEPLOYMENT: "Deploying to production",
            WorkflowPhase.MAINTENANCE: "Maintaining and improving system",
        }
        return descriptions.get(self.workflow.current_phase, "Unknown phase")
    
    def to_markdown(self) -> str:
        """
        Generate markdown representation of project context.
        
        Returns:
            Markdown string with complete project context
        """
        md_lines = [
            f"# {self.metadata.project_name}",
            "",
            f"> **Project Type:** {self.metadata.project_type.value}",
            f"> **Created:** {self.metadata.created_date.strftime('%Y-%m-%d')}",
            f"> **Last Updated:** {self.metadata.updated_date.strftime('%Y-%m-%d')}",
            f"> **Version:** {self.metadata.version}",
        ]
        
        if self.metadata.constitution_path:
            md_lines.append(f"> **Constitution:** {self.metadata.constitution_path}")
        
        md_lines.extend([
            "",
            "---",
            "",
            "## 📋 Project Overview",
            "",
            "### Description",
            self.metadata.description,
            "",
        ])
        
        if self.metadata.goals:
            md_lines.extend([
                "### Goals",
                *[f"- {goal}" for goal in self.metadata.goals],
                "",
            ])
        
        md_lines.extend([
            "### Status",
            f"- **Current Phase:** {self.workflow.current_phase.value}",
            f"- **Progress:** {self.workflow.progress_percentage:.1f}%",
            f"- **Active Changes:** {self.workflow.active_changes_count}",
        ])
        
        if self.workflow.last_milestone:
            md_lines.append(f"- **Last Milestone:** {self.workflow.last_milestone}")
        
        md_lines.extend([
            "",
            "---",
            "",
            "## 🛠️ Technology Stack",
            "",
            f"**Primary Language:** {self.technology_stack.primary_language}",
        ])
        
        if self.technology_stack.language_version:
            md_lines.append(f"**Version:** {self.technology_stack.language_version}")
        
        if self.technology_stack.framework:
            md_lines.append(f"**Framework:** {self.technology_stack.framework}")
            if self.technology_stack.framework_version:
                md_lines.append(f"**Framework Version:** {self.technology_stack.framework_version}")
        
        if self.technology_stack.additional_languages:
            md_lines.extend([
                "",
                "**Additional Languages:**",
                *[f"- {lang}" for lang in self.technology_stack.additional_languages],
            ])
        
        md_lines.extend([
            "",
            "---",
            "",
            f"**Generated by AGOY Agent v3.0**",
            f"**Last sync:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        ])
        
        return "\n".join(md_lines)
