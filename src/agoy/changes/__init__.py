"""
AGOY Agent Change Management System

This module provides change management capabilities inspired by OpenSpec,
enabling structured change proposals, state tracking, and lifecycle management.
"""

from agoy.changes.models import (
    ChangeProposal,
    ChangeState,
    ChangeType,
    ImpactLevel,
    TaskItem,
    TaskStatus,
    BreakingChange,
)
from agoy.changes.manager import ChangeManager
from agoy.changes.validator import ChangeValidator

__all__ = [
    # Models
    "ChangeProposal",
    "ChangeState",
    "ChangeType",
    "ImpactLevel",
    "TaskItem",
    "TaskStatus",
    "BreakingChange",
    # Manager
    "ChangeManager",
    # Validator
    "ChangeValidator",
]
