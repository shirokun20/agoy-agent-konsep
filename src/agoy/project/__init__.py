"""
AGOY Agent v3.0 - Project Context Management

This module provides project context management capabilities,
including project initialization, state tracking, and metadata management.
"""

from .manager import ProjectManager
from .models import (
    ArchitecturePattern,
    DeploymentConfig,
    DomainContext,
    ProjectContext,
    ProjectConventions,
    ProjectMetadata,
    ProjectStructure,
    ProjectType,
    QualityGateConfig,
    TeamConfiguration,
    TechnologyStack,
    WorkflowPhase,
    WorkflowState,
)
from .state import Checkpoint, CheckpointStatus, PhaseTransition, StateManager

__all__ = [
    "ArchitecturePattern",
    "Checkpoint",
    "CheckpointStatus",
    "DeploymentConfig",
    "DomainContext",
    "PhaseTransition",
    "ProjectContext",
    "ProjectConventions",
    "ProjectManager",
    "ProjectMetadata",
    "ProjectStructure",
    "ProjectType",
    "QualityGateConfig",
    "StateManager",
    "TeamConfiguration",
    "TechnologyStack",
    "WorkflowPhase",
    "WorkflowState",
]
