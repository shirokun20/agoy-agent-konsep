"""
Constitution Commands for AGOY Agent

Handles constitutional framework operations.
"""

from pathlib import Path
from typing import Optional

from rich.console import Console
from rich.prompt import Prompt

from agoy.constitution.engine import ConstitutionalEngine
from agoy.templates.engine import TemplateEngine


class ConstitutionCommands:
    """Commands for constitutional framework management"""

    def __init__(self, project_path: Path, console: Console):
        self.project_path = project_path
        self.console = console
        self.engine = ConstitutionalEngine(project_path)
        self.templates = TemplateEngine()

    def create(self, template: Optional[str] = None, language: Optional[str] = None) -> int:
        """Create project constitution"""
        try:
            self.console.print("[cyan]Creating project constitution...[/cyan]")

            # Use provided args or prompt interactively
            if template is None:
                template = Prompt.ask(
                    "Constitution template",
                    choices=["startup", "enterprise", "opensource"],
                    default="startup"
                )
            if language is None:
                language = Prompt.ask(
                    "Primary programming language",
                    default="python"
                )

            # Get template type
            template_type = template or Prompt.ask(
                "Constitution template",
                choices=["startup", "enterprise", "opensource"],
                default="startup"
            )

            # Create constitution using engine
            from agoy.constitution.models import GovernanceModel
            governance_map = {
                'startup': GovernanceModel.STARTUP,
                'enterprise': GovernanceModel.ENTERPRISE,
                'opensource': GovernanceModel.BENEVOLENT
            }
            
            programming_languages = [language] if language else ["python", "javascript", "typescript"]
            
            constitution = self.engine.create_constitution(
                project_name="AGOY Project",
                governance_model=governance_map.get(template_type, GovernanceModel.STARTUP),
                programming_languages=programming_languages
            )
            
            # Save constitution
            self.engine.save_constitution(constitution)

            self.console.print(f"[green]✓ Constitution created[/green]")
            return 0

        except Exception as e:
            self.console.print(f"[red]Error creating constitution:[/red] {e}")
            return 1

    def validate(self) -> int:
        """Validate constitution compliance"""
        try:
            self.console.print("[cyan]Validating constitution compliance...[/cyan]")

            # Load constitution
            try:
                self.engine.load_constitution()
            except Exception:
                self.console.print("[red]No constitution found. Run 'constitution create' first.[/red]")
                return 1

            # Validate constitution
            is_valid, violations = self.engine.validate_constitution()

            if is_valid:
                self.console.print("[green]✓ Constitution is compliant[/green]")
                return 0
            else:
                self.console.print("[red]✗ Constitution violations found:[/red]")
                for violation in violations:
                    self.console.print(f"  - {violation}")
                return 1

        except Exception as e:
            self.console.print(f"[red]Error validating constitution:[/red] {e}")
            return 1

    def update(self) -> int:
        """Update constitution principles"""
        try:
            self.console.print("[cyan]Updating constitution principles...[/cyan]")

            # Get new principles
            principles = Prompt.ask("New principles (comma-separated)")

            # Update constitution
            success = self.engine.update_principles(principles.split(','))

            if success:
                self.console.print("[green]✓ Constitution updated[/green]")
                return 0
            else:
                self.console.print("[red]✗ Failed to update constitution[/red]")
                return 1

        except Exception as e:
            self.console.print(f"[red]Error updating constitution:[/red] {e}")
            return 1