"""
Workflow Commands for AGOY Agent

Handles workflow management operations.
"""

from pathlib import Path
from typing import Optional

from rich.console import Console

from agoy.workflow.engine import WorkflowEngine


class WorkflowCommands:
    """Commands for workflow management"""

    def __init__(self, project_path: Path, console: Console):
        self.project_path = project_path
        self.console = console
        self.engine = WorkflowEngine(project_path)

    def init(self) -> int:
        """Initialize workflow"""
        try:
            self.console.print("[cyan]Initializing workflow...[/cyan]")

            success = self.engine.initialize_workflow()
            if success:
                # Save the initialized workflow
                self.engine.save()
                self.console.print("[green]✓ Workflow initialized[/green]")
                return 0
            else:
                self.console.print("[red]✗ Failed to initialize workflow[/red]")
                return 1

        except Exception as e:
            self.console.print(f"[red]Error initializing workflow:[/red] {e}")
            return 1

    def status(self) -> int:
        """Show workflow status"""
        try:
            self.console.print("[cyan]Getting workflow status...[/cyan]")

            status = self.engine.get_workflow_status()

            self.console.print(f"Current phase: {status['current_phase']}")
            self.console.print(f"Progress: {status['progress']}%")

            return 0

        except Exception as e:
            self.console.print(f"[red]Error getting workflow status:[/red] {e}")
            return 1

    def next(self) -> int:
        """Advance to next phase"""
        try:
            self.console.print("[cyan]Advancing to next phase...[/cyan]")

            success = self.engine.advance_phase()

            if success:
                new_phase = self.engine.get_current_phase()
                self.console.print(f"[green]✓ Advanced to phase:[/green] {new_phase}")
                return 0
            else:
                self.console.print("[red]✗ Cannot advance phase[/red]")
                return 1

        except Exception as e:
            self.console.print(f"[red]Error advancing phase:[/red] {e}")
            return 1