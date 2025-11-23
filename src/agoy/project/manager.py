"""
AGOY Agent v3.0 - Project Context Manager

This module manages project context lifecycle including creation,
loading, saving, and updating project metadata and structure.
"""

import re
import yaml
from datetime import datetime
from pathlib import Path
from typing import Optional

from agoy.exceptions import GenerationError, ValidationError
from .models import (
    ProjectContext,
    ProjectMetadata,
    ProjectStructure,
    ProjectType,
    TechnologyStack,
    WorkflowPhase,
    WorkflowState,
)


class ProjectManager:
    """
    Manages project context lifecycle.
    
    Handles project initialization, context persistence, and structure management.
    """
    
    def __init__(self, project_root: Path):
        """
        Initialize project manager.
        
        Args:
            project_root: Root directory of the project
        """
        self.project_root = Path(project_root)
        self.project_file = self.project_root / "agoy-project.md"
        self.context_yaml = self.project_root / ".agoy" / "project-context.yaml"
    
    def _sanitize_project_name(self, name: str) -> str:
        """
        Sanitize project name to prevent injection attacks.
        
        Args:
            name: Raw project name
            
        Returns:
            Sanitized project name
            
        Raises:
            ValueError: If name contains dangerous characters
        """
        if not name or not name.strip():
            raise ValueError("Project name cannot be empty")
        
        # Check for dangerous characters
        dangerous_chars = [';', '|', '`', '$', '\x00', '<', '>', '&']
        for char in dangerous_chars:
            if char in name:
                raise ValueError(f"Project name contains dangerous character: {char}")
        
        # Check for path traversal attempts
        if '..' in name or '/' in name or '\\' in name:
            raise ValueError("Project name cannot contain path separators or parent directory references")
        
        # Sanitize: keep only alphanumeric, spaces, hyphens, underscores
        sanitized = re.sub(r'[^a-zA-Z0-9\s\-_]', '', name)
        
        # Trim whitespace and limit length
        sanitized = sanitized.strip()
        if len(sanitized) > 50:
            sanitized = sanitized[:50].strip()
        
        if not sanitized:
            raise ValueError("Project name contains only invalid characters")
        
        return sanitized
    
    def initialize_project(
        self,
        project_name: str,
        project_type: ProjectType,
        description: str,
        primary_language: str,
        framework: Optional[str] = None,
        **kwargs
    ) -> ProjectContext:
        """
        Initialize a new project with AGOY structure.
        
        Args:
            project_name: Name of the project
            project_type: Type of project
            description: Project description
            primary_language: Primary programming language
            framework: Framework being used (optional)
            **kwargs: Additional configuration options
            
        Returns:
            ProjectContext instance
            
        Raises:
            GenerationError: If project initialization fails
        """
        try:
            # Sanitize project name
            sanitized_name = self._sanitize_project_name(project_name)
            
            # Create project metadata
            metadata = ProjectMetadata(
                project_name=sanitized_name,
                project_type=project_type,
                description=description,
                goals=kwargs.get('goals', []),
                version=kwargs.get('version', '0.1.0'),
            )
            
            # Create technology stack
            tech_stack = TechnologyStack(
                primary_language=primary_language,
                language_version=kwargs.get('language_version'),
                framework=framework,
                framework_version=kwargs.get('framework_version'),
                package_manager=kwargs.get('package_manager'),
                build_tool=kwargs.get('build_tool'),
                testing_framework=kwargs.get('testing_framework'),
            )
            
            # Create project structure info
            structure = ProjectStructure(
                root_path=str(self.project_root),
                agoy_specs_path=kwargs.get('specs_path', 'agoy-specs'),
                agoy_changes_path=kwargs.get('changes_path', 'agoy-changes'),
            )
            
            # Create workflow state
            workflow = WorkflowState(
                current_phase=WorkflowPhase.INITIALIZATION,
            )
            
            # Create project context
            context = ProjectContext(
                metadata=metadata,
                technology_stack=tech_stack,
                structure=structure,
                workflow=workflow,
                architecture_pattern=kwargs.get('architecture_pattern'),
            )
            
            # Create directory structure
            self._create_directory_structure(context)
            
            # Save context
            self.save_context(context)
            
            return context
            
        except Exception as e:
            raise GenerationError(f"Failed to initialize project: {e}") from e
    
    def _create_directory_structure(self, context: ProjectContext):
        """
        Create AGOY project directory structure.
        
        Args:
            context: Project context
        """
        # Create base AGOY directories
        agoy_dir = self.project_root / ".agoy"
        agoy_dir.mkdir(parents=True, exist_ok=True)
        
        # Create specs directory
        specs_dir = self.project_root / context.structure.agoy_specs_path
        specs_dir.mkdir(parents=True, exist_ok=True)
        
        # Create changes directory structure
        changes_dir = self.project_root / context.structure.agoy_changes_path
        (changes_dir / "active").mkdir(parents=True, exist_ok=True)
        (changes_dir / "completed").mkdir(parents=True, exist_ok=True)
        (changes_dir / "archive").mkdir(parents=True, exist_ok=True)
        
        # Create README files
        self._create_readme_files(context)
    
    def _create_readme_files(self, context: ProjectContext):
        """Create README files for directory structure"""
        
        specs_readme = self.project_root / context.structure.agoy_specs_path / "README.md"
        specs_readme.write_text(
            "# AGOY Specifications\n\n"
            "This directory contains current specifications for project capabilities.\n\n"
            "## Structure\n"
            "- Each capability has its own subdirectory\n"
            "- Each subdirectory contains `spec.md` files\n"
            "- Specifications represent the current state (what IS built)\n"
        )
        
        changes_readme = self.project_root / context.structure.agoy_changes_path / "README.md"
        changes_readme.write_text(
            "# AGOY Changes\n\n"
            "This directory tracks proposed and active changes to the project.\n\n"
            "## Structure\n"
            "- `active/` - Changes currently being worked on\n"
            "- `completed/` - Finished changes not yet archived\n"
            "- `archive/` - Historical changes for reference\n"
        )
    
    def save_context(self, context: ProjectContext):
        """
        Save project context to files.
        
        Args:
            context: Project context to save
        """
        # Update timestamp
        context.update_timestamp()
        
        # Save as YAML (machine-readable)
        self.context_yaml.parent.mkdir(parents=True, exist_ok=True)
        with open(self.context_yaml, 'w') as f:
            yaml.dump(
                context.model_dump(mode='json'),
                f,
                default_flow_style=False,
                sort_keys=False,
            )
        
        # Save as Markdown (human-readable)
        with open(self.project_file, 'w') as f:
            f.write(context.to_markdown())
    
    def load_context(self) -> ProjectContext:
        """
        Load project context from file.
        
        Returns:
            ProjectContext instance
            
        Raises:
            ValidationError: If context file doesn't exist or is invalid
        """
        if not self.context_yaml.exists():
            raise ValidationError(
                f"Project context not found at {self.context_yaml}. "
                f"Initialize project first with initialize_project()."
            )
        
        try:
            with open(self.context_yaml, 'r') as f:
                data = yaml.safe_load(f)
            
            return ProjectContext(**data)
            
        except Exception as e:
            raise ValidationError(f"Failed to load project context: {e}") from e
    
    def context_exists(self) -> bool:
        """
        Check if project context exists.
        
        Returns:
            True if context exists, False otherwise
        """
        return self.context_yaml.exists()
    
    def update_workflow_phase(
        self,
        context: ProjectContext,
        next_phase: WorkflowPhase,
        milestone: Optional[str] = None
    ) -> ProjectContext:
        """
        Update project workflow phase.
        
        Args:
            context: Current project context
            next_phase: Next workflow phase
            milestone: Optional milestone description
            
        Returns:
            Updated project context
            
        Raises:
            ValidationError: If phase transition is invalid
        """
        if not context.advance_phase(next_phase):
            raise ValidationError(
                f"Cannot advance from {context.workflow.current_phase.value} "
                f"to {next_phase.value}"
            )
        
        if milestone:
            context.workflow.last_milestone = milestone
        
        self.save_context(context)
        return context
    
    def update_metadata(
        self,
        context: ProjectContext,
        **updates
    ) -> ProjectContext:
        """
        Update project metadata.
        
        Args:
            context: Current project context
            **updates: Fields to update
            
        Returns:
            Updated project context
        """
        # Update allowed fields
        for key, value in updates.items():
            if hasattr(context.metadata, key):
                setattr(context.metadata, key, value)
        
        context.update_timestamp()
        self.save_context(context)
        return context
    
    def increment_active_changes(self, context: ProjectContext) -> ProjectContext:
        """
        Increment active changes counter.
        
        Args:
            context: Current project context
            
        Returns:
            Updated project context
        """
        context.workflow.active_changes_count += 1
        self.save_context(context)
        return context
    
    def decrement_active_changes(self, context: ProjectContext) -> ProjectContext:
        """
        Decrement active changes counter.
        
        Args:
            context: Current project context
            
        Returns:
            Updated project context
        """
        if context.workflow.active_changes_count > 0:
            context.workflow.active_changes_count -= 1
        self.save_context(context)
        return context
    
    def get_project_info(self, context: ProjectContext) -> dict:
        """
        Get summary information about the project.
        
        Args:
            context: Project context
            
        Returns:
            Dictionary with project information
        """
        return {
            'name': context.metadata.project_name,
            'type': context.metadata.project_type.value,
            'version': context.metadata.version,
            'language': context.technology_stack.primary_language,
            'framework': context.technology_stack.framework,
            'current_phase': context.workflow.current_phase.value,
            'progress': f"{context.workflow.progress_percentage:.1f}%",
            'active_changes': context.workflow.active_changes_count,
            'created': context.metadata.created_date.strftime('%Y-%m-%d'),
            'updated': context.metadata.updated_date.strftime('%Y-%m-%d'),
        }
    
    def validate_structure(self, context: ProjectContext) -> tuple[bool, list[str]]:
        """
        Validate project directory structure.
        
        Args:
            context: Project context
            
        Returns:
            Tuple of (is_valid, list of issues)
        """
        issues = []
        
        # Check required directories
        required_dirs = [
            self.project_root / ".agoy",
            self.project_root / context.structure.agoy_specs_path,
            self.project_root / context.structure.agoy_changes_path,
            self.project_root / context.structure.agoy_changes_path / "active",
            self.project_root / context.structure.agoy_changes_path / "completed",
            self.project_root / context.structure.agoy_changes_path / "archive",
        ]
        
        for directory in required_dirs:
            if not directory.exists():
                issues.append(f"Missing required directory: {directory}")
        
        # Check required files
        if not self.project_file.exists():
            issues.append(f"Missing project file: {self.project_file}")
        
        if not self.context_yaml.exists():
            issues.append(f"Missing context file: {self.context_yaml}")
        
        return len(issues) == 0, issues
