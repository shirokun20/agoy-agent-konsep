"""
AGOY Agent - UI Module

This module provides Rich-based UI components for beautiful CLI output:
- Tables, panels, and progress bars
- Interactive workflow guidance
- Comprehensive help system
- Command auto-completion

Version: 3.0.0-alpha
Phase: 2 Week 8
"""

from agoy.ui.components import (
    AGOYTheme,
    ComponentRenderer,
    TableBuilder,
    PanelBuilder,
    ProgressDisplay,
    LiveDisplay,
)
from agoy.ui.guidance import (
    WorkflowGuide,
    InteractivePrompt,
    StepByStepGuide,
    GuideStep,
)
from agoy.ui.help import (
    HelpSystem,
    CommandHelp,
    ContextualHelp,
    HelpCategory,
)
from agoy.ui.completion import (
    CompletionGenerator,
    BashCompletion,
    ZshCompletion,
    FishCompletion,
)

__all__ = [
    # Components
    "AGOYTheme",
    "ComponentRenderer",
    "TableBuilder",
    "PanelBuilder",
    "ProgressDisplay",
    "LiveDisplay",
    # Guidance
    "WorkflowGuide",
    "InteractivePrompt",
    "StepByStepGuide",
    "GuideStep",
    # Help
    "HelpSystem",
    "CommandHelp",
    "ContextualHelp",
    "HelpCategory",
    # Completion
    "CompletionGenerator",
    "BashCompletion",
    "ZshCompletion",
    "FishCompletion",
]

__version__ = "3.0.0-alpha"
