"""
Interactive Workflow Guidance

Provides step-by-step interactive guidance for workflows:
- Workflow guides with progress tracking
- Interactive prompts for user input
- Step-by-step instructions
"""

from enum import Enum
from typing import List, Dict, Any, Optional, Callable
from pathlib import Path

from pydantic import BaseModel, Field, ConfigDict
from rich.console import Console
from rich.prompt import Prompt, Confirm

from agoy.ui.components import AGOYTheme, PanelBuilder, TableBuilder, AGOY_THEME
from agoy.workflow.models import WorkflowPhase


class GuideStepStatus(str, Enum):
    """Guide step status"""

    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    SKIPPED = "skipped"


class GuideStep(BaseModel):
    """Single step in a guide"""

    model_config = ConfigDict(use_enum_values=True)

    number: int
    title: str
    description: str
    commands: List[str] = Field(default_factory=list)
    tips: List[str] = Field(default_factory=list)
    status: GuideStepStatus = GuideStepStatus.PENDING
    required: bool = True

    @property
    def is_pending(self) -> bool:
        """Check if step is pending"""
        return self.status == GuideStepStatus.PENDING

    @property
    def is_completed(self) -> bool:
        """Check if step is completed"""
        return self.status == GuideStepStatus.COMPLETED

    @property
    def is_in_progress(self) -> bool:
        """Check if step is in progress"""
        return self.status == GuideStepStatus.IN_PROGRESS

    def mark_completed(self) -> None:
        """Mark step as completed"""
        self.status = GuideStepStatus.COMPLETED

    def mark_in_progress(self) -> None:
        """Mark step as in progress"""
        self.status = GuideStepStatus.IN_PROGRESS

    def mark_skipped(self) -> None:
        """Mark step as skipped"""
        self.status = GuideStepStatus.SKIPPED


class StepByStepGuide:
    """Step-by-step guide with interactive prompts"""

    def __init__(self, title: str, steps: List[GuideStep], console: Optional[Console] = None):
        """
        Initialize step-by-step guide

        Args:
            title: Guide title
            steps: List of guide steps
            console: Rich console instance
        """
        self.title = title
        self.steps = steps
        self.console = console or Console(theme=AGOY_THEME)
        self.current_step = 0

    def display_step(self, step: GuideStep) -> None:
        """Display a single step"""
        self.console.print()
        
        # Build step content
        content_parts = [f"[bold]Step {step.number}: {step.title}[/bold]", "", step.description, ""]
        
        if step.commands:
            newline = '\n'
            commands_text = f'[dim]Commands:[/dim]\n' + newline.join(f'  $ {cmd}' for cmd in step.commands)
            content_parts.append(commands_text)
            content_parts.append("")
        
        if step.tips:
            newline = '\n'
            tips_text = f'[yellow]💡 Tips:[/yellow]\n' + newline.join(f'  • {tip}' for tip in step.tips)
            content_parts.append(tips_text)
        
        content = '\n'.join(content_parts)
        
        self.console.print(
            PanelBuilder.create_info_panel(
                content,
                title=f"📘 Step {step.number}/{len(self.steps)}",
            )
        )

    def run(self, auto_advance: bool = False) -> None:
        """
        Run the guide interactively

        Args:
            auto_advance: Auto-advance to next step
        """
        self.console.print()
        self.console.print(
            f"[{AGOYTheme.HEADER}]{'=' * 70}[/]"
        )
        self.console.print(
            f"[{AGOYTheme.HEADER}]{self.title}[/]"
        )
        self.console.print(
            f"[{AGOYTheme.HEADER}]{'=' * 70}[/]"
        )

        for step in self.steps:
            self.current_step = step.number
            step.mark_in_progress()
            self.display_step(step)

            if not auto_advance:
                if step.required:
                    completed = Confirm.ask("Have you completed this step?", console=self.console)
                    if completed:
                        step.mark_completed()
                    else:
                        skip = Confirm.ask(
                            "Do you want to skip this step?", console=self.console, default=False
                        )
                        if skip:
                            step.mark_skipped()
                        else:
                            self.console.print(
                                f"[{AGOYTheme.WARNING}]Please complete this step before continuing.[/]"
                            )
                            return
                else:
                    skip = Confirm.ask(
                        "Skip this optional step?", console=self.console, default=False
                    )
                    if skip:
                        step.mark_skipped()
                    else:
                        step.mark_completed()
            else:
                step.mark_completed()

        self.console.print()
        self.console.print(
            PanelBuilder.create_success_panel(
                f"🎉 Guide completed! You've finished all {len(self.steps)} steps.",
                title="✅ Success",
            )
        )

    def get_current_step(self) -> Optional[GuideStep]:
        """
        Get the current step in progress

        Returns:
            Current step or None if no step is in progress
        """
        for step in self.steps:
            if step.status == GuideStepStatus.IN_PROGRESS:
                return step
        return None

    def mark_step_completed(self, step_number: int) -> None:
        """
        Mark a specific step as completed

        Args:
            step_number: Step number to mark as completed
        """
        for step in self.steps:
            if step.number == step_number:
                step.mark_completed()
                break


class WorkflowGuide:
    """Workflow-specific guide"""

    def __init__(self, phase: WorkflowPhase, project_path: Path, console: Optional[Console] = None):
        """
        Initialize workflow guide

        Args:
            phase: Workflow phase
            project_path: Path to project root
            console: Rich console instance
        """
        self.phase = phase
        self.project_path = project_path
        self.console = console or Console(theme=AGOY_THEME)
        self.guide = self._create_guide_for_phase()

    def _create_guide_for_phase(self) -> StepByStepGuide:
        """Create guide for specific phase"""
        guides = {
            WorkflowPhase.CONSTITUTION: self._create_constitution_guide(),
            WorkflowPhase.SPECIFICATION: self._create_specification_guide(),
            WorkflowPhase.PLANNING: self._create_planning_guide(),
            WorkflowPhase.IMPLEMENTATION: self._create_implementation_guide(),
            WorkflowPhase.VALIDATION: self._create_validation_guide(),
        }
        return guides.get(self.phase, self._create_generic_guide())

    def _create_constitution_guide(self) -> StepByStepGuide:
        """Create constitution phase guide"""
        steps = [
            GuideStep(
                number=1,
                title="Define Core Principles",
                description="Define the fundamental principles that will govern your project.",
                commands=["/agoy.constitution.create --template=startup"],
                tips=[
                    "Start with 3-5 core principles",
                    "Make principles specific and measurable",
                    "Consider your team size and project type",
                ],
            ),
            GuideStep(
                number=2,
                title="Specify Governance Model",
                description="Choose how decisions will be made in your project.",
                tips=[
                    "Democratic: Team votes on decisions",
                    "Benevolent: Single leader makes final decisions",
                    "Committee: Small group makes decisions",
                ],
            ),
            GuideStep(
                number=3,
                title="Set Quality Standards",
                description="Define the quality standards and compliance requirements.",
                tips=[
                    "Include code quality standards",
                    "Define testing requirements",
                    "Set documentation standards",
                ],
            ),
        ]
        return StepByStepGuide("🏛️ Constitution Phase Guide", steps, self.console)

    def _create_specification_guide(self) -> StepByStepGuide:
        """Create specification phase guide"""
        steps = [
            GuideStep(
                number=1,
                title="Create Feature Specification",
                description="Document what you want to build with detailed requirements.",
                commands=["/agoy.spec.create --type=feature"],
                tips=[
                    "Be specific about requirements",
                    "Include acceptance criteria",
                    "Consider edge cases",
                ],
            ),
            GuideStep(
                number=2,
                title="Define Acceptance Criteria",
                description="Set clear criteria for when the feature is considered complete.",
                tips=[
                    "Use Given-When-Then format",
                    "Make criteria testable",
                    "Include non-functional requirements",
                ],
            ),
            GuideStep(
                number=3,
                title="Review Against Constitution",
                description="Ensure specification complies with constitutional principles.",
                commands=["/agoy.constitution.validate"],
                tips=[
                    "Check all principles are followed",
                    "Verify governance requirements",
                    "Ensure quality standards are met",
                ],
            ),
        ]
        return StepByStepGuide("📋 Specification Phase Guide", steps, self.console)

    def _create_planning_guide(self) -> StepByStepGuide:
        """Create planning phase guide"""
        steps = [
            GuideStep(
                number=1,
                title="Create Change Proposal",
                description="Document what needs to change and why.",
                commands=["/agoy.change.propose --title='Feature Name'"],
                tips=[
                    "Explain the business justification",
                    "Identify affected specifications",
                    "Assess impact level",
                ],
            ),
            GuideStep(
                number=2,
                title="Design Technical Solution",
                description="Create technical design for implementing the change.",
                tips=[
                    "Include architecture diagrams",
                    "Specify technology choices",
                    "Document integration points",
                ],
            ),
            GuideStep(
                number=3,
                title="Break Down Into Tasks",
                description="Create detailed task list for implementation.",
                tips=[
                    "Make tasks small and specific",
                    "Estimate effort for each task",
                    "Identify dependencies",
                ],
            ),
        ]
        return StepByStepGuide("📐 Planning Phase Guide", steps, self.console)

    def _create_implementation_guide(self) -> StepByStepGuide:
        """Create implementation phase guide"""
        steps = [
            GuideStep(
                number=1,
                title="Implement Core Functionality",
                description="Write code to implement the planned features.",
                tips=[
                    "Follow coding standards",
                    "Write clean, documented code",
                    "Commit changes frequently",
                ],
            ),
            GuideStep(
                number=2,
                title="Write Tests",
                description="Create comprehensive tests for your implementation.",
                tips=[
                    "Write unit tests for all functions",
                    "Include integration tests",
                    "Aim for high code coverage",
                ],
            ),
            GuideStep(
                number=3,
                title="Update Documentation",
                description="Document the new features and changes.",
                tips=[
                    "Update README if needed",
                    "Add inline code documentation",
                    "Create usage examples",
                ],
            ),
        ]
        return StepByStepGuide("⚙️ Implementation Phase Guide", steps, self.console)

    def _create_validation_guide(self) -> StepByStepGuide:
        """Create validation phase guide"""
        steps = [
            GuideStep(
                number=1,
                title="Run All Tests",
                description="Execute full test suite to verify implementation.",
                commands=["pytest tests/ --cov"],
                tips=[
                    "Ensure all tests pass",
                    "Check code coverage",
                    "Fix any failing tests",
                ],
            ),
            GuideStep(
                number=2,
                title="Verify Against Specifications",
                description="Confirm implementation matches specifications.",
                commands=["/agoy.spec.verify"],
                tips=[
                    "Check all requirements are met",
                    "Verify acceptance criteria",
                    "Test edge cases",
                ],
            ),
            GuideStep(
                number=3,
                title="Check Constitutional Compliance",
                description="Ensure all changes comply with constitution.",
                commands=["/agoy.constitution.validate"],
                tips=[
                    "Verify principles are followed",
                    "Check quality standards",
                    "Confirm governance requirements",
                ],
            ),
        ]
        return StepByStepGuide("✅ Validation Phase Guide", steps, self.console)

    def _create_generic_guide(self) -> StepByStepGuide:
        """Create generic guide"""
        steps = [
            GuideStep(
                number=1,
                title="Review Current Phase",
                description="Understand the current workflow phase requirements.",
                tips=["Check workflow status", "Review phase documentation"],
            ),
        ]
        return StepByStepGuide("📖 Generic Guide", steps, self.console)

    def get_constitution_guide(self) -> StepByStepGuide:
        """Get constitution phase guide"""
        return self._create_constitution_guide()

    def get_specification_guide(self) -> StepByStepGuide:
        """Get specification phase guide"""
        return self._create_specification_guide()

    def get_planning_guide(self) -> StepByStepGuide:
        """Get planning phase guide"""
        return self._create_planning_guide()

    def get_implementation_guide(self) -> StepByStepGuide:
        """Get implementation phase guide"""
        return self._create_implementation_guide()

    def get_validation_guide(self) -> StepByStepGuide:
        """Get validation phase guide"""
        return self._create_validation_guide()

    def get_guide_for_phase(self, phase: WorkflowPhase) -> StepByStepGuide:
        """
        Get guide for specific phase

        Args:
            phase: Workflow phase

        Returns:
            Step-by-step guide for the phase
        """
        return self._create_guide_for_phase()

    def run(self) -> None:
        """Run the workflow guide"""
        self.guide.run()


class InteractivePrompt:
    """Interactive prompt for user input"""

    def __init__(self, console: Optional[Console] = None):
        """
        Initialize interactive prompt

        Args:
            console: Rich console instance
        """
        self.console = console or Console(theme=AGOY_THEME)

    def ask(self, question: str, default: Optional[str] = None) -> str:
        """
        Ask a question and get text input

        Args:
            question: Question to ask
            default: Default value

        Returns:
            User's answer
        """
        return Prompt.ask(
            f"[{AGOYTheme.INFO}]{question}[/]", default=default, console=self.console
        )

    def confirm(self, question: str, default: bool = False) -> bool:
        """
        Ask a yes/no question

        Args:
            question: Question to ask
            default: Default answer

        Returns:
            True if yes, False if no
        """
        return Confirm.ask(
            f"[{AGOYTheme.INFO}]{question}[/]", default=default, console=self.console
        )

    def choose(self, question: str, choices: List[str], default: Optional[str] = None) -> str:
        """
        Ask user to choose from a list

        Args:
            question: Question to ask
            choices: List of choices
            default: Default choice

        Returns:
            Chosen option
        """
        self.console.print(f"\n[{AGOYTheme.INFO}]{question}[/]")
        for i, choice in enumerate(choices, 1):
            self.console.print(f"  {i}. {choice}")

        while True:
            answer = Prompt.ask(
                f"[{AGOYTheme.INFO}]Choose (1-{len(choices)})[/]", console=self.console
            )
            try:
                index = int(answer) - 1
                if 0 <= index < len(choices):
                    return choices[index]
            except ValueError:
                pass
            self.console.print(f"[{AGOYTheme.ERROR}]Invalid choice. Please try again.[/]")
