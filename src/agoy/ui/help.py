"""
Comprehensive Help System

Provides contextual help for commands and workflows:
- Command help with examples
- Contextual help based on workflow phase
- Help categories and search
"""

from enum import Enum
from typing import List, Dict, Any, Optional
from pathlib import Path

from pydantic import BaseModel, Field, ConfigDict
from rich.console import Console
from rich.markdown import Markdown

from agoy.ui.components import AGOYTheme, PanelBuilder, TableBuilder, AGOY_THEME
from agoy.workflow.models import WorkflowPhase


class HelpCategory(str, Enum):
    """Help category enumeration"""

    GETTING_STARTED = "getting_started"
    CONSTITUTION = "constitution"
    SPECIFICATION = "specification"
    WORKFLOW = "workflow"
    CHANGES = "changes"
    QUALITY = "quality"
    TEMPLATES = "templates"
    ADVANCED = "advanced"


class CommandHelp(BaseModel):
    """Help information for a command"""

    model_config = ConfigDict(use_enum_values=True)

    command: str
    category: HelpCategory
    description: str
    usage: str
    parameters: List[Dict[str, str]] = Field(default_factory=list)
    examples: List[str] = Field(default_factory=list)
    see_also: List[str] = Field(default_factory=list)
    tips: List[str] = Field(default_factory=list)

    def to_markdown(self) -> str:
        """Convert to markdown"""
        lines = []
        lines.append(f"# {self.command}")
        lines.append(f"\n{self.description}\n")

        lines.append("## Usage")
        lines.append(f"```bash\n{self.usage}\n```")

        if self.parameters:
            lines.append("\n## Parameters")
            for param in self.parameters:
                lines.append(
                    f"- **{param['name']}**: {param['description']}"
                    + (f" (default: {param['default']})" if "default" in param else "")
                )

        if self.examples:
            lines.append("\n## Examples")
            for example in self.examples:
                lines.append(f"```bash\n{example}\n```")

        if self.tips:
            lines.append("\n## Tips")
            for tip in self.tips:
                lines.append(f"- 💡 {tip}")

        if self.see_also:
            lines.append("\n## See Also")
            for related in self.see_also:
                lines.append(f"- {related}")

        return "\n".join(lines)


class ContextualHelp:
    """Contextual help based on workflow phase"""

    def __init__(self, phase: WorkflowPhase, console: Optional[Console] = None):
        """
        Initialize contextual help

        Args:
            phase: Current workflow phase
            console: Rich console instance
        """
        self.phase = phase
        self.console = console or Console(theme=AGOY_THEME)

    def display(self) -> None:
        """Display contextual help for current phase"""
        help_text = self._get_phase_help()
        self.console.print(Markdown(help_text))

    def _get_phase_help(self) -> str:
        """Get help text for current phase"""
        help_texts = {
            WorkflowPhase.CONSTITUTION: """
# 🏛️ Constitution Phase Help

## What to do now:
1. Define your project's core principles
2. Choose a governance model
3. Set quality standards and compliance requirements

## Key Commands:
- `/agoy.constitution.create` - Create a new constitution
- `/agoy.constitution.validate` - Validate your constitution
- `/agoy.constitution.update` - Update principles

## Tips:
💡 Start with 3-5 core principles that are specific and measurable
💡 Choose a governance model that fits your team size
💡 Include both development and quality standards

## Next Steps:
Once your constitution is complete, you can move to the Specification phase to document what you want to build.
            """,
            WorkflowPhase.SPECIFICATION: """
# 📋 Specification Phase Help

## What to do now:
1. Create feature specifications
2. Define detailed requirements
3. Set acceptance criteria
4. Ensure constitutional compliance

## Key Commands:
- `/agoy.spec.create` - Create a new specification
- `/agoy.spec.validate` - Validate specifications
- `/agoy.spec.design` - Create technical design

## Tips:
💡 Use Given-When-Then format for acceptance criteria
💡 Include both functional and non-functional requirements
💡 Keep specifications focused on one feature at a time

## Next Steps:
After specifications are complete, move to the Planning phase to create implementation plans.
            """,
            WorkflowPhase.PLANNING: """
# 📐 Planning Phase Help

## What to do now:
1. Create change proposals
2. Design technical solutions
3. Break down work into tasks
4. Identify risks and dependencies

## Key Commands:
- `/agoy.change.propose` - Create a change proposal
- `/agoy.change.plan` - Create implementation plan
- `/agoy.workflow.validate` - Validate planning completeness

## Tips:
💡 Explain the business justification clearly
💡 Include architecture diagrams in your design
💡 Make tasks small and specific (1-4 hours each)

## Next Steps:
With plans complete, proceed to the Implementation phase to build the features.
            """,
            WorkflowPhase.IMPLEMENTATION: """
# ⚙️ Implementation Phase Help

## What to do now:
1. Implement planned features
2. Write comprehensive tests
3. Update documentation
4. Follow coding standards

## Key Commands:
- `/agoy.quality.validate` - Check code quality
- `/agoy.workflow.track` - Track implementation progress
- `/agoy.change.update` - Update change status

## Tips:
💡 Write tests alongside your code
💡 Commit changes frequently with clear messages
💡 Keep code simple and well-documented

## Next Steps:
Once implementation is complete, move to the Validation phase to verify everything works.
            """,
            WorkflowPhase.VALIDATION: """
# ✅ Validation Phase Help

## What to do now:
1. Run all tests
2. Verify against specifications
3. Check constitutional compliance
4. Generate quality reports

## Key Commands:
- `/agoy.quality.test` - Run test suite
- `/agoy.spec.verify` - Verify implementation
- `/agoy.constitution.validate` - Check compliance
- `/agoy.quality.dashboard` - View quality metrics

## Tips:
💡 Ensure 100% of tests pass before proceeding
💡 Verify all acceptance criteria are met
💡 Fix any constitutional violations found

## Next Steps:
After validation passes, you can archive the completed work and start a new cycle.
            """,
        }
        return help_texts.get(self.phase, "# Help\n\nNo specific help available for this phase.")

    def get_help_for_phase(self, phase: WorkflowPhase) -> str:
        """
        Get help text for a specific phase

        Args:
            phase: Workflow phase

        Returns:
            Help text for the phase
        """
        # Temporarily set phase and get help
        original_phase = self.phase
        self.phase = phase
        help_text = self._get_phase_help()
        self.phase = original_phase
        return help_text

    def get_next_steps(self, phase: WorkflowPhase) -> List[str]:
        """
        Get next steps for a specific phase

        Args:
            phase: Workflow phase

        Returns:
            List of next steps
        """
        next_steps = {
            WorkflowPhase.CONSTITUTION: [
                "Define core principles",
                "Choose governance model",
                "Set quality standards",
            ],
            WorkflowPhase.SPECIFICATION: [
                "Create feature specifications",
                "Define requirements",
                "Set acceptance criteria",
            ],
            WorkflowPhase.PLANNING: [
                "Create change proposals",
                "Design technical solution",
                "Break down into tasks",
            ],
            WorkflowPhase.IMPLEMENTATION: [
                "Implement features",
                "Write tests",
                "Update documentation",
            ],
            WorkflowPhase.VALIDATION: [
                "Run all tests",
                "Verify against specifications",
                "Check constitutional compliance",
            ],
        }
        return next_steps.get(phase, ["Continue with current phase"])

    def get_common_issues(self, phase: WorkflowPhase) -> List[str]:
        """
        Get common issues for a specific phase

        Args:
            phase: Workflow phase

        Returns:
            List of common issues
        """
        issues = {
            WorkflowPhase.CONSTITUTION: [
                "Principles too vague or unmeasurable",
                "Governance model doesn't match team structure",
                "Missing quality standards",
            ],
            WorkflowPhase.SPECIFICATION: [
                "Requirements lack detail",
                "Acceptance criteria not testable",
                "Constitutional compliance not verified",
            ],
            WorkflowPhase.PLANNING: [
                "Tasks too large to estimate",
                "Dependencies not identified",
                "Technical design incomplete",
            ],
            WorkflowPhase.IMPLEMENTATION: [
                "Tests not written alongside code",
                "Code doesn't meet quality standards",
                "Documentation outdated",
            ],
            WorkflowPhase.VALIDATION: [
                "Tests failing",
                "Specifications not fully met",
                "Constitutional violations found",
            ],
        }
        return issues.get(phase, [])


class HelpSystem:
    """Comprehensive help system"""

    def __init__(self, console: Optional[Console] = None):
        """
        Initialize help system

        Args:
            console: Rich console instance
        """
        self.console = console or Console(theme=AGOY_THEME)
        self.commands = self._load_command_help()

    def _load_command_help(self) -> Dict[str, CommandHelp]:
        """Load all command help information"""
        commands = {}

        # Constitution commands
        commands["/agoy.constitution.create"] = CommandHelp(
            command="/agoy.constitution.create",
            category=HelpCategory.CONSTITUTION,
            description="Create a new project constitution with governance principles.",
            usage="/agoy.constitution.create [--template=TYPE] [--lang=LANG]",
            parameters=[
                {
                    "name": "--template",
                    "description": "Constitution template (startup|enterprise|opensource)",
                    "default": "startup",
                },
                {"name": "--lang", "description": "Output language (id|en|es|ja)", "default": "en"},
            ],
            examples=[
                "/agoy.constitution.create --template=startup",
                "/agoy.constitution.create --template=enterprise --lang=id",
            ],
            tips=[
                "Start with a template that matches your project type",
                "Customize principles after creation",
                "Review with your team before finalizing",
            ],
            see_also=["/agoy.constitution.validate", "/agoy.constitution.update"],
        )

        # Specification commands
        commands["/agoy.spec.create"] = CommandHelp(
            command="/agoy.spec.create",
            category=HelpCategory.SPECIFICATION,
            description="Create a new feature specification.",
            usage="/agoy.spec.create --title=TITLE --type=TYPE [--lang=LANG]",
            parameters=[
                {"name": "--title", "description": "Specification title"},
                {
                    "name": "--type",
                    "description": "Specification type (feature|api|data|architecture)",
                },
                {"name": "--lang", "description": "Output language", "default": "en"},
            ],
            examples=[
                "/agoy.spec.create --title='User Authentication' --type=feature",
                "/agoy.spec.create --title='REST API' --type=api --lang=id",
            ],
            tips=[
                "Be specific in your title",
                "Choose the appropriate type for your needs",
                "Fill in all sections thoroughly",
            ],
            see_also=["/agoy.spec.validate", "/agoy.spec.design"],
        )

        # Quality commands
        commands["/agoy.quality.dashboard"] = CommandHelp(
            command="/agoy.quality.dashboard",
            category=HelpCategory.QUALITY,
            description="Display comprehensive quality metrics dashboard.",
            usage="/agoy.quality.dashboard [--format=FORMAT]",
            parameters=[
                {
                    "name": "--format",
                    "description": "Output format (text|json|html)",
                    "default": "text",
                },
            ],
            examples=[
                "/agoy.quality.dashboard",
                "/agoy.quality.dashboard --format=json",
            ],
            tips=[
                "Run regularly to track quality trends",
                "Focus on metrics that are below target",
                "Use JSON format for integration with other tools",
            ],
            see_also=["/agoy.quality.validate", "/agoy.quality.test"],
        )

        return commands

    def show_command_help(self, command: str) -> None:
        """
        Show help for a specific command

        Args:
            command: Command name
        """
        cmd_help = self.commands.get(command)
        if cmd_help:
            markdown = cmd_help.to_markdown()
            self.console.print(Markdown(markdown))
        else:
            self.console.print(
                PanelBuilder.create_error_panel(
                    f"No help available for command: {command}\n\n"
                    f"Use /agoy.help --list to see all available commands.",
                    title="❌ Command Not Found",
                )
            )

    def list_commands(self, category: Optional[HelpCategory] = None) -> None:
        """
        List all available commands

        Args:
            category: Filter by category
        """
        commands = self.commands.values()
        if category:
            commands = [cmd for cmd in commands if cmd.category == category]

        table = TableBuilder(title="📚 Available Commands")
        table.add_column("Command", style="cyan")
        table.add_column("Category", style="yellow")
        table.add_column("Description")

        for cmd in commands:
            table.add_row(cmd.command, cmd.category, cmd.description)

        self.console.print(table.build())

    def search_help(self, query: str) -> None:
        """
        Search help by keyword

        Args:
            query: Search query
        """
        query_lower = query.lower()
        matching_commands = [
            cmd
            for cmd in self.commands.values()
            if query_lower in cmd.command.lower()
            or query_lower in cmd.description.lower()
            or any(query_lower in example.lower() for example in cmd.examples)
        ]

        if matching_commands:
            self.console.print(f"\n[{AGOYTheme.INFO}]Found {len(matching_commands)} matching commands:[/]\n")
            for cmd in matching_commands:
                self.console.print(f"[{AGOYTheme.HIGHLIGHT}]{cmd.command}[/]")
                self.console.print(f"  {cmd.description}\n")
        else:
            self.console.print(
                PanelBuilder.create_warning_panel(
                    f"No commands found matching '{query}'.\n\n"
                    f"Try a different search term or use /agoy.help --list to see all commands.",
                    title="⚠️ No Results",
                )
            )

    def show_getting_started(self) -> None:
        """Show getting started guide"""
        markdown = """
# 🚀 Getting Started with AGOY Agent

## Quick Start

1. **Initialize your project**
   ```bash
   /agoy.init --project-name="My Project"
   ```

2. **Create a constitution**
   ```bash
   /agoy.constitution.create --template=startup
   ```

3. **Create your first specification**
   ```bash
   /agoy.spec.create --title="Feature Name" --type=feature
   ```

4. **Track your workflow**
   ```bash
   /agoy.workflow.status
   ```

## Key Concepts

- **Constitution**: Defines your project's governance and principles
- **Specifications**: Document what you want to build
- **Changes**: Track and manage modifications
- **Workflow**: Structured phases from planning to validation
- **Quality**: Automated quality assurance and metrics

## Need Help?

- List all commands: `/agoy.help --list`
- Search for help: `/agoy.help --search="keyword"`
- Get contextual help: `/agoy.help --context`
- Command-specific help: `/agoy.help --command="/agoy.spec.create"`

## Learn More

Check out the comprehensive documentation in the `docs/` directory or visit:
https://github.com/yourusername/agoy-agent
        """
        self.console.print(Markdown(markdown))
