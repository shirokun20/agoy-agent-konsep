"""
Project Commands for AGOY Agent

Handles project management operations.
"""

from pathlib import Path
from typing import Optional

from rich.console import Console

from agoy.project.manager import ProjectManager


class ProjectCommands:
    """Commands for project management"""

    def __init__(self, project_path: Path, console: Console):
        self.project_path = project_path
        self.console = console
        self.manager = ProjectManager(project_path)

    def init(self, name: Optional[str] = None, project_type: Optional[str] = None, language: Optional[str] = None) -> int:
        """Initialize project"""
        try:
            self.console.print("[cyan]Initializing project...[/cyan]")

            from rich.prompt import Prompt

            # Use provided args or prompt interactively
            if name is None:
                name = Prompt.ask("Project name")
            if project_type is None:
                project_type = Prompt.ask(
                    "Project type",
                    choices=["application", "library", "tool", "service", "other"],
                    default="application"
                )
            if language is None:
                language = Prompt.ask(
                    "Primary language",
                    choices=["python", "javascript", "typescript", "java", "go", "rust", "other"],
                    default="python"
                )

            # Map string to enum
            from agoy.project.models import ProjectType
            type_map = {
                'web': ProjectType.WEB_APPLICATION,
                'application': ProjectType.WEB_APPLICATION,
                'library': ProjectType.LIBRARY,
                'tool': ProjectType.CLI_TOOL,
                'service': ProjectType.API_SERVICE,
                'other': ProjectType.OTHER
            }

            description = f"A {project_type} project using {language}"

            context = self.manager.initialize_project(
                project_name=name,
                project_type=type_map.get(project_type, ProjectType.WEB_APPLICATION),
                description=description,
                primary_language=language
            )

            if context:
                self.console.print("[green]✓ Project initialized[/green]")
                return 0
            else:
                self.console.print("[red]✗ Failed to initialize project[/red]")
                return 1

        except Exception as e:
            self.console.print(f"[red]Error initializing project:[/red] {e}")
            return 1

    def status(self) -> int:
        """Show project status"""
        try:
            self.console.print("[cyan]Getting project status...[/cyan]")

            if not self.manager.context_exists():
                self.console.print("[yellow]No AGOY project found in current directory[/yellow]")
                self.console.print("Run 'agoy project init' to initialize a project")
                return 1

            context = self.manager.load_context()
            info = self.manager.get_project_info(context)

            self.console.print(f"Project: {info['name']}")
            self.console.print(f"Type: {info['type']}")
            self.console.print(f"Version: {info['version']}")
            self.console.print(f"Language: {info['language']}")
            self.console.print(f"Framework: {info['framework'] or 'None'}")
            self.console.print(f"Phase: {info['current_phase']}")
            self.console.print(f"Progress: {info['progress']}")
            self.console.print(f"Active Changes: {info['active_changes']}")
            self.console.print(f"Created: {info['created']}")
            self.console.print(f"Updated: {info['updated']}")

            return 0

        except Exception as e:
            self.console.print(f"[red]Error getting project status:[/red] {e}")
            return 1

    def validate(self) -> int:
        """Validate project"""
        try:
            self.console.print("[cyan]Validating project...[/cyan]")

            if not self.manager.context_exists():
                self.console.print("[yellow]No AGOY project found in current directory[/yellow]")
                self.console.print("Run 'agoy project init' to initialize a project")
                return 1

            context = self.manager.load_context()
            is_valid, issues = self.manager.validate_structure(context)

            if is_valid:
                self.console.print("[green]✓ Project structure is valid[/green]")
                return 0
            else:
                self.console.print("[red]✗ Project validation failed:[/red]")
                for issue in issues:
                    self.console.print(f"  - {issue}")
                return 1

        except Exception as e:
            self.console.print(f"[red]Error validating project:[/red] {e}")
            return 1