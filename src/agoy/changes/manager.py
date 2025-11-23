"""
Change Manager

Manages the lifecycle of change proposals, including creation, state tracking,
and archival following OpenSpec-inspired structure.
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import yaml

from agoy.changes.models import (
    ChangeLog,
    ChangeProposal,
    ChangeState,
    ChangeType,
    ImpactLevel,
    TaskItem,
    TaskStatus,
)
from agoy.exceptions import GenerationError, ValidationError as AgoyValidationError


class ChangeManager:
    """
    Manager for change proposals lifecycle.

    Handles change creation, state transitions, file management,
    and archival following OpenSpec structure.
    """

    # Directory structure
    CHANGES_DIR = "agoy-changes"
    ACTIVE_DIR = "active"
    COMPLETED_DIR = "completed"
    ARCHIVE_DIR = "archive"
    
    # File names
    PROPOSAL_FILE = "proposal.yaml"
    TASKS_FILE = "tasks.md"
    DESIGN_FILE = "design.md"
    SPECS_DIR = "specs"

    def __init__(self, project_path: Optional[Path] = None) -> None:
        """
        Initialize change manager.

        Args:
            project_path: Path to project root (optional)
        """
        self.project_path = project_path
        self.changes_path = None
        
        if project_path:
            self.changes_path = project_path / self.CHANGES_DIR
            self._ensure_structure()

    def _ensure_structure(self) -> None:
        """Ensure required directory structure exists"""
        if not self.changes_path:
            return
            
        # Create main directories
        (self.changes_path / self.ACTIVE_DIR).mkdir(parents=True, exist_ok=True)
        (self.changes_path / self.COMPLETED_DIR).mkdir(parents=True, exist_ok=True)
        (self.changes_path / self.ARCHIVE_DIR).mkdir(parents=True, exist_ok=True)
        
        # Create .gitkeep files
        for dir_name in [self.ACTIVE_DIR, self.COMPLETED_DIR, self.ARCHIVE_DIR]:
            gitkeep = self.changes_path / dir_name / ".gitkeep"
            if not gitkeep.exists():
                gitkeep.touch()

    def create_change(
        self,
        change_id: str,
        title: str,
        why: str,
        what: str,
        change_type: ChangeType,
        impact_level: ImpactLevel,
        created_by: str,
        how: Optional[str] = None,
        affected_specs: Optional[List[str]] = None,
        affected_components: Optional[List[str]] = None,
    ) -> ChangeProposal:
        """
        Create a new change proposal.

        Args:
            change_id: Unique change identifier
            title: Change title
            why: Why this change is needed
            what: What will change
            change_type: Type of change
            impact_level: Impact level
            created_by: Creator name
            how: How it will be implemented (optional)
            affected_specs: Affected spec files (optional)
            affected_components: Affected components (optional)

        Returns:
            New ChangeProposal instance

        Raises:
            GenerationError: If change creation fails
        """
        try:
            change = ChangeProposal(
                change_id=change_id,
                title=title,
                why=why,
                what=what,
                how=how or "",
                change_type=change_type,
                impact_level=impact_level,
                created_by=created_by,
                affected_specs=affected_specs or [],
                affected_components=affected_components or [],
            )
            
            # Create change directory if project path is set
            if self.changes_path:
                self._create_change_directory(change)
                self.save_change(change)
            
            return change
            
        except Exception as e:
            raise GenerationError(f"Failed to create change: {e}") from e

    def _create_change_directory(self, change: ChangeProposal) -> Path:
        """Create directory structure for a change"""
        if not self.changes_path:
            raise ValueError("Project path not set")
        
        # Determine directory based on state
        if change.state in [ChangeState.PROPOSED, ChangeState.ACTIVE, ChangeState.IN_PROGRESS]:
            base_dir = self.changes_path / self.ACTIVE_DIR
        elif change.state == ChangeState.COMPLETED:
            base_dir = self.changes_path / self.COMPLETED_DIR
        else:  # ARCHIVED, REJECTED, ON_HOLD
            base_dir = self.changes_path / self.ARCHIVE_DIR
        
        change_dir = base_dir / change.change_id
        change_dir.mkdir(parents=True, exist_ok=True)
        
        # Create specs subdirectory
        (change_dir / self.SPECS_DIR).mkdir(exist_ok=True)
        
        return change_dir

    def save_change(self, change: ChangeProposal, update_timestamp: bool = True) -> Path:
        """
        Save change proposal to file system.

        Args:
            change: Change proposal to save
            update_timestamp: Whether to update updated_at timestamp

        Returns:
            Path where proposal was saved

        Raises:
            ValueError: If project path not set
        """
        if not self.changes_path:
            raise ValueError("Project path not set")
        
        # Update timestamp if requested
        if update_timestamp:
            change.updated_at = datetime.now()
            change.last_activity = datetime.now()
        
        # Get change directory
        change_dir = self._create_change_directory(change)
        
        # Save proposal as YAML
        proposal_path = change_dir / self.PROPOSAL_FILE
        yaml_content = change.model_dump_yaml()
        with open(proposal_path, "w", encoding="utf-8") as f:
            f.write(yaml_content)
        
        # Generate and save tasks markdown
        self._save_tasks_markdown(change, change_dir)
        
        return proposal_path

    def _save_tasks_markdown(self, change: ChangeProposal, change_dir: Path) -> None:
        """Generate and save tasks.md file"""
        tasks_path = change_dir / self.TASKS_FILE
        
        content = f"# Tasks for {change.title}\n\n"
        content += f"**Change ID:** {change.change_id}\n"
        content += f"**Status:** {change.state.value}\n"
        content += f"**Progress:** {change.progress_percentage:.1f}%\n\n"
        content += "---\n\n"
        
        if not change.tasks:
            content += "*No tasks defined yet.*\n"
        else:
            # Group tasks by status
            for status in TaskStatus:
                status_tasks = [t for t in change.tasks if t.status == status]
                if status_tasks:
                    content += f"## {status.value.title()}\n\n"
                    for task in status_tasks:
                        checkbox = "x" if task.status == TaskStatus.DONE else " "
                        content += f"- [{checkbox}] **{task.title}** (`{task.id}`)\n"
                        if task.description:
                            content += f"  - {task.description}\n"
                        if task.assigned_to:
                            content += f"  - Assigned: {task.assigned_to}\n"
                        if task.estimated_hours:
                            content += f"  - Estimated: {task.estimated_hours}h\n"
                        content += "\n"
        
        with open(tasks_path, "w", encoding="utf-8") as f:
            f.write(content)

    def load_change(self, change_id: str) -> ChangeProposal:
        """
        Load change proposal from file system.

        Args:
            change_id: Change identifier

        Returns:
            Loaded ChangeProposal

        Raises:
            FileNotFoundError: If change not found
            AgoyValidationError: If change file is invalid
        """
        if not self.changes_path:
            raise ValueError("Project path not set")
        
        # Search in all directories
        for base_dir in [self.ACTIVE_DIR, self.COMPLETED_DIR, self.ARCHIVE_DIR]:
            change_dir = self.changes_path / base_dir / change_id
            proposal_path = change_dir / self.PROPOSAL_FILE
            
            if proposal_path.exists():
                try:
                    with open(proposal_path, "r", encoding="utf-8") as f:
                        yaml_content = f.read()
                    return ChangeProposal.model_validate_yaml(yaml_content)
                except Exception as e:
                    raise AgoyValidationError(f"Invalid change file: {e}") from e
        
        raise FileNotFoundError(f"Change '{change_id}' not found")

    def list_changes(self, state: Optional[ChangeState] = None) -> List[ChangeProposal]:
        """
        List all changes, optionally filtered by state.

        Args:
            state: Optional state filter

        Returns:
            List of change proposals
        """
        if not self.changes_path:
            return []
        
        changes = []
        
        # Determine which directories to search
        if state:
            if state in [ChangeState.PROPOSED, ChangeState.ACTIVE, ChangeState.IN_PROGRESS]:
                search_dirs = [self.ACTIVE_DIR]
            elif state == ChangeState.COMPLETED:
                search_dirs = [self.COMPLETED_DIR]
            else:
                search_dirs = [self.ARCHIVE_DIR]
        else:
            search_dirs = [self.ACTIVE_DIR, self.COMPLETED_DIR, self.ARCHIVE_DIR]
        
        # Load changes from directories
        for dir_name in search_dirs:
            base_dir = self.changes_path / dir_name
            if not base_dir.exists():
                continue
                
            for change_dir in base_dir.iterdir():
                if not change_dir.is_dir() or change_dir.name.startswith("."):
                    continue
                    
                proposal_path = change_dir / self.PROPOSAL_FILE
                if proposal_path.exists():
                    try:
                        change = ChangeProposal.model_validate_yaml(
                            proposal_path.read_text(encoding="utf-8")
                        )
                        if state is None or change.state == state:
                            changes.append(change)
                    except Exception:
                        # Skip invalid change files
                        continue
        
        return sorted(changes, key=lambda c: c.created_at, reverse=True)

    def update_change_state(
        self, change_id: str, new_state: ChangeState, actor: str
    ) -> ChangeProposal:
        """
        Update change state and move to appropriate directory.

        Args:
            change_id: Change identifier
            new_state: New state
            actor: Who is making the change

        Returns:
            Updated change proposal

        Raises:
            FileNotFoundError: If change not found
        """
        # Load change
        change = self.load_change(change_id)
        old_state = change.state
        
        # Update state
        change.state = new_state
        change.last_activity = datetime.now()
        
        # If moving to completed, set completion timestamp
        if new_state == ChangeState.COMPLETED and not change.actual_completion:
            change.actual_completion = datetime.now()
        
        # Delete old location
        self._delete_change_directory(change_id)
        
        # Save in new location
        self.save_change(change, update_timestamp=True)
        
        # Log state transition
        self._log_activity(
            change_id=change_id,
            actor=actor,
            action="state_changed",
            old_state=old_state.value,
            new_state=new_state.value,
        )
        
        return change

    def _delete_change_directory(self, change_id: str) -> None:
        """Delete change directory from all locations"""
        if not self.changes_path:
            return
            
        import shutil
        for base_dir in [self.ACTIVE_DIR, self.COMPLETED_DIR, self.ARCHIVE_DIR]:
            change_dir = self.changes_path / base_dir / change_id
            if change_dir.exists():
                shutil.rmtree(change_dir)

    def archive_change(self, change_id: str, actor: str) -> ChangeProposal:
        """
        Archive a completed change.

        Args:
            change_id: Change identifier
            actor: Who is archiving

        Returns:
            Archived change proposal

        Raises:
            ValueError: If change is not completed
        """
        change = self.load_change(change_id)
        
        if change.state != ChangeState.COMPLETED:
            raise ValueError(f"Cannot archive change in state {change.state.value}")
        
        return self.update_change_state(change_id, ChangeState.ARCHIVED, actor)

    def add_task(
        self, change_id: str, task: TaskItem, actor: str
    ) -> ChangeProposal:
        """
        Add a task to a change.

        Args:
            change_id: Change identifier
            task: Task to add
            actor: Who is adding the task

        Returns:
            Updated change proposal
        """
        change = self.load_change(change_id)
        
        # Check for duplicate task ID
        if any(t.id == task.id for t in change.tasks):
            raise ValueError(f"Task with ID '{task.id}' already exists")
        
        change.tasks.append(task)
        change.update_progress()
        self.save_change(change)
        
        self._log_activity(
            change_id=change_id,
            actor=actor,
            action="task_added",
            details=f"Added task: {task.title}",
        )
        
        return change

    def update_task_status(
        self, change_id: str, task_id: str, new_status: TaskStatus, actor: str
    ) -> ChangeProposal:
        """
        Update status of a task.

        Args:
            change_id: Change identifier
            task_id: Task identifier
            new_status: New task status
            actor: Who is updating

        Returns:
            Updated change proposal

        Raises:
            ValueError: If task not found
        """
        change = self.load_change(change_id)
        
        # Find task
        task = next((t for t in change.tasks if t.id == task_id), None)
        if not task:
            raise ValueError(f"Task '{task_id}' not found")
        
        old_status = task.status
        task.status = new_status
        
        # Set completion timestamp if done
        if new_status == TaskStatus.DONE and not task.completed_at:
            task.completed_at = datetime.now()
        
        change.update_progress()
        self.save_change(change)
        
        self._log_activity(
            change_id=change_id,
            actor=actor,
            action="task_updated",
            old_state=old_status.value,
            new_state=new_status.value,
            details=f"Updated task: {task.title}",
        )
        
        return change

    def _log_activity(
        self,
        change_id: str,
        actor: str,
        action: str,
        old_state: Optional[str] = None,
        new_state: Optional[str] = None,
        details: Optional[str] = None,
    ) -> None:
        """Log change activity"""
        if not self.changes_path:
            return
        
        log_entry = ChangeLog(
            change_id=change_id,
            actor=actor,
            action=action,
            old_state=old_state,
            new_state=new_state,
            details=details,
        )
        
        # Append to activity log
        log_file = self.changes_path / f"{change_id}.log"
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(log_entry.model_dump_json() + "\n")

    def create_change_proposal(
        self,
        title: str,
        change_type: str,
        impact: str
    ) -> str:
        """
        Create a simple change proposal for commands.
        
        Args:
            title: Change title
            change_type: Type of change
            impact: Impact level
            
        Returns:
            Change ID
        """
        import uuid
        change_id = f"change-{uuid.uuid4().hex[:8]}"
        
        # Map string to enum
        type_map = {
            'feature': ChangeType.FEATURE,
            'bugfix': ChangeType.BUGFIX,
            'refactor': ChangeType.REFACTOR,
            'architecture': ChangeType.ARCHITECTURE
        }
        
        impact_map = {
            'low': ImpactLevel.LOW,
            'medium': ImpactLevel.MEDIUM,
            'high': ImpactLevel.HIGH,
            'critical': ImpactLevel.CRITICAL
        }
        
        change = self.create_change(
            change_id=change_id,
            title=title,
            why=f"This change implements a {change_type} improvement to the codebase. The purpose is to enhance functionality and maintain code quality standards. This change addresses specific requirements and follows best practices for software development.",
            what=f"This change will modify the codebase to implement the requested {change_type} functionality. The implementation will include necessary code changes, tests, and documentation updates to ensure proper integration and maintainability.",
            change_type=type_map.get(change_type, ChangeType.FEATURE),
            impact_level=impact_map.get(impact, ImpactLevel.MEDIUM),
            created_by="CLI User"
        )
        
        return change_id
