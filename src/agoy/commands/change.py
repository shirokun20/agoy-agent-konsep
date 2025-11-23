"""
Change Management Commands for AGOY Agent

Handles change proposal and tracking operations.
"""

from pathlib import Path
from typing import Optional

from rich.console import Console
from rich.prompt import Prompt

from agoy.changes.manager import ChangeManager


class ChangeCommands:
    """Commands for change management"""

    def __init__(self, project_path: Path, console: Console):
        self.project_path = project_path
        self.console = console
        self.manager = ChangeManager(project_path)

    def propose(self, title: Optional[str] = None, change_type: Optional[str] = None, impact: Optional[str] = None) -> int:
        """Propose a new change"""
        try:
            self.console.print("[cyan]Proposing new change...[/cyan]")

            # Use provided args or prompt interactively
            if title is None:
                title = Prompt.ask("Change title")
            if change_type is None:
                change_type = Prompt.ask(
                    "Change type",
                    choices=["feature", "bugfix", "refactor", "architecture"],
                    default="feature"
                )
            if impact is None:
                impact = Prompt.ask(
                    "Impact level",
                    choices=["low", "medium", "high", "critical"],
                    default="medium"
                )

            # Create change proposal
            change_id = self.manager.create_change_proposal(
                title=title,
                change_type=change_type,
                impact=impact
            )

            self.console.print(f"[green]✓ Change proposed:[/green] {change_id}")
            return 0

        except Exception as e:
            self.console.print(f"[red]Error proposing change:[/red] {e}")
            return 1

    def list(self) -> int:
        """List all changes"""
        try:
            self.console.print("[cyan]Listing changes...[/cyan]")

            changes = self.manager.list_changes()

            if not changes:
                self.console.print("[yellow]No changes found[/yellow]")
                return 0

            for change in changes:
                status = "✓" if change.state == "completed" else "○"
                self.console.print(f"{status} {change.change_id}: {change.title}")

            return 0

        except Exception as e:
            self.console.print(f"[red]Error listing changes:[/red] {e}")
            return 1

    def track(self) -> int:
        """Track change progress"""
        try:
            self.console.print("[cyan]Tracking change progress...[/cyan]")

            # Get change ID
            change_id = Prompt.ask("Change ID")

            # Get current status
            status = self.manager.get_change_status(change_id)

            if not status:
                self.console.print(f"[red]Change not found:[/red] {change_id}")
                return 1

            self.console.print(f"Change: {status['title']}")
            self.console.print(f"Status: {status['status']}")
            self.console.print(f"Progress: {status.get('progress', 0)}%")

            return 0

        except Exception as e:
            self.console.print(f"[red]Error tracking change:[/red] {e}")
            return 1