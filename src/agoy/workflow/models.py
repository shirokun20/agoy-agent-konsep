"""
Workflow Models

Defines data models for workflow management including phases, states, and context.
"""

from enum import Enum
from typing import Optional, Dict, Any, List
from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict


class WorkflowPhase(str, Enum):
    """Workflow phases in the AGOY development lifecycle"""
    CONSTITUTION = "constitution"
    SPECIFICATION = "specification"
    PLANNING = "planning"
    IMPLEMENTATION = "implementation"
    VALIDATION = "validation"
    ARCHIVE = "archive"


class WorkflowContext(BaseModel):
    """Context information for workflow execution"""
    model_config = ConfigDict(use_enum_values=True)
    
    project_path: str
    current_phase: WorkflowPhase = WorkflowPhase.CONSTITUTION
    metadata: Dict[str, Any] = Field(default_factory=dict)
    history: List[Dict[str, Any]] = Field(default_factory=list)


class WorkflowState(BaseModel):
    """Represents the current state of a workflow"""
    model_config = ConfigDict(use_enum_values=True)
    
    phase: WorkflowPhase
    started_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    completed: bool = False
    progress: float = 0.0  # 0.0 to 1.0
    tasks_completed: int = 0
    tasks_total: int = 0
    validation_passed: bool = False
    errors: List[str] = Field(default_factory=list)


class PhaseTransition(BaseModel):
    """Records a phase transition"""
    model_config = ConfigDict(use_enum_values=True)
    
    from_phase: Optional[WorkflowPhase] = None
    to_phase: WorkflowPhase
    timestamp: datetime = Field(default_factory=datetime.now)
    triggered_by: str = "system"
    reason: Optional[str] = None


class WorkflowReport(BaseModel):
    """Comprehensive workflow status report"""
    model_config = ConfigDict(use_enum_values=True)
    
    current_phase: WorkflowPhase
    phase_states: Dict[str, WorkflowState]
    transitions: List[PhaseTransition]
    overall_progress: float  # 0.0 to 1.0
    started_at: datetime
    last_updated: datetime
    estimated_completion: Optional[datetime] = None
