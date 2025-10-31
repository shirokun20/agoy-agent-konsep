"""
Workflow persistence module.

Handles saving and loading workflow state to/from JSON files.
"""

import json
from pathlib import Path
from typing import Dict, Any, Optional
from datetime import datetime

from .models import WorkflowPhase, WorkflowContext, WorkflowState, PhaseTransition
from .tracker import WorkflowTracker, PhaseProgress


# Version for state file format
WORKFLOW_STATE_VERSION = "1.0"


class WorkflowPersistence:
    """
    Handles serialization and deserialization of workflow state.
    
    The workflow state is saved to a JSON file at:
    <project_path>/.agoy/workflow-state.json
    """
    
    def __init__(self, project_path: Path):
        """
        Initialize persistence handler.
        
        Args:
            project_path: Path to the project directory
        """
        self.project_path = project_path
        self.state_file = project_path / ".agoy" / "workflow-state.json"
    
    def save(
        self,
        context: WorkflowContext,
        states_dict: Dict[str, WorkflowState],
        transitions: list[PhaseTransition],
        tracker: WorkflowTracker,
        current_state_id: str
    ) -> None:
        """
        Save workflow state to JSON file.
        
        Args:
            context: Workflow context
            states_dict: Dictionary of workflow states by phase
            transitions: List of phase transitions
            tracker: Workflow progress tracker
            current_state_id: Current state machine state ID
        """
        # Ensure .agoy directory exists
        self.state_file.parent.mkdir(parents=True, exist_ok=True)
        
        # Build state data
        state_data = {
            "version": WORKFLOW_STATE_VERSION,
            "saved_at": datetime.now().isoformat(),
            "current_state": current_state_id,
            "context": self._serialize_context(context),
            "states": self._serialize_states(states_dict),
            "transitions": self._serialize_transitions(transitions),
            "tracker": self._serialize_tracker(tracker),
        }
        
        # Write to file with pretty formatting
        with open(self.state_file, 'w', encoding='utf-8') as f:
            json.dump(state_data, f, indent=2, ensure_ascii=False)
    
    def load(self) -> Optional[Dict[str, Any]]:
        """
        Load workflow state from JSON file.
        
        Returns:
            Dictionary containing workflow state data, or None if file doesn't exist
        """
        if not self.state_file.exists():
            return None
        
        try:
            with open(self.state_file, 'r', encoding='utf-8') as f:
                state_data = json.load(f)
            
            # Verify version
            version = state_data.get("version", "1.0")
            if version != WORKFLOW_STATE_VERSION:
                # Could implement migration here in the future
                print(f"⚠️  Warning: Workflow state version {version} differs from current {WORKFLOW_STATE_VERSION}")
            
            return state_data
        
        except (json.JSONDecodeError, IOError) as e:
            print(f"❌ Error loading workflow state: {e}")
            return None
    
    def exists(self) -> bool:
        """Check if workflow state file exists."""
        return self.state_file.exists()
    
    def delete(self) -> None:
        """Delete the workflow state file."""
        if self.state_file.exists():
            self.state_file.unlink()
    
    # Serialization methods
    
    def _serialize_context(self, context: WorkflowContext) -> Dict[str, Any]:
        """Serialize WorkflowContext to dict."""
        return {
            "project_path": context.project_path,
            "current_phase": context.current_phase if context.current_phase else None,
            "metadata": context.metadata,
            "history": context.history,
        }
    
    def _serialize_states(self, states_dict: Dict[str, WorkflowState]) -> Dict[str, Any]:
        """Serialize states dictionary."""
        serialized = {}
        for phase_name, state in states_dict.items():
            serialized[phase_name] = {
                "phase": state.phase,  # Already a string due to use_enum_values=True
                "progress": state.progress,
                "tasks_completed": state.tasks_completed,
                "tasks_total": state.tasks_total,
                "started_at": state.started_at.isoformat() if state.started_at else None,
                "updated_at": state.updated_at.isoformat() if state.updated_at else None,
            }
        return serialized
    
    def _serialize_transitions(self, transitions: list[PhaseTransition]) -> list[Dict[str, Any]]:
        """Serialize transitions list."""
        return [
            {
                "from_phase": t.from_phase if t.from_phase else None,  # Already a string
                "to_phase": t.to_phase,  # Already a string
                "timestamp": t.timestamp.isoformat(),
                "triggered_by": t.triggered_by,
            }
            for t in transitions
        ]
    
    def _serialize_tracker(self, tracker: WorkflowTracker) -> Dict[str, Any]:
        """Serialize WorkflowTracker."""
        serialized = {}
        for phase, progress in tracker.phase_progress.items():
            # phase is enum key, need .value for dict key
            serialized[phase.value] = {
                "phase": phase.value,  # Use enum value as string
                "progress": progress.progress,
                "tasks_completed": progress.tasks_completed,
                "tasks_total": progress.tasks_total,
                "started_at": progress.started_at.isoformat() if progress.started_at else None,
                "completed_at": progress.completed_at.isoformat() if progress.completed_at else None,
            }
        return serialized
    
    # Deserialization methods
    
    def deserialize_context(self, data: Dict[str, Any]) -> WorkflowContext:
        """Deserialize WorkflowContext from dict."""
        context_data = data["context"]
        return WorkflowContext(
            project_path=context_data["project_path"],
            current_phase=WorkflowPhase(context_data["current_phase"]) if context_data.get("current_phase") else None,
            metadata=context_data.get("metadata", {}),
            history=context_data.get("history", []),
        )
    
    def deserialize_states(self, data: Dict[str, Any]) -> Dict[str, WorkflowState]:
        """Deserialize states dictionary."""
        states_dict = {}
        for phase_name, state_data in data["states"].items():
            states_dict[phase_name] = WorkflowState(
                phase=WorkflowPhase(state_data["phase"]),
                progress=state_data["progress"],
                tasks_completed=state_data["tasks_completed"],
                tasks_total=state_data["tasks_total"],
                started_at=datetime.fromisoformat(state_data["started_at"]) if state_data.get("started_at") else None,
                updated_at=datetime.fromisoformat(state_data["updated_at"]) if state_data.get("updated_at") else None,
            )
        return states_dict
    
    def deserialize_transitions(self, data: Dict[str, Any]) -> list[PhaseTransition]:
        """Deserialize transitions list."""
        transitions = []
        for t_data in data["transitions"]:
            transitions.append(PhaseTransition(
                from_phase=WorkflowPhase(t_data["from_phase"]) if t_data.get("from_phase") else None,
                to_phase=WorkflowPhase(t_data["to_phase"]),
                timestamp=datetime.fromisoformat(t_data["timestamp"]),
                triggered_by=t_data["triggered_by"],
            ))
        return transitions
    
    def deserialize_tracker(self, data: Dict[str, Any]) -> WorkflowTracker:
        """Deserialize WorkflowTracker."""
        tracker = WorkflowTracker()
        
        for phase_name, progress_data in data["tracker"].items():
            phase = WorkflowPhase(progress_data["phase"])
            progress = PhaseProgress(
                phase=phase,
                progress=progress_data["progress"],
                tasks_completed=progress_data["tasks_completed"],
                tasks_total=progress_data["tasks_total"],
                started_at=datetime.fromisoformat(progress_data["started_at"]) if progress_data.get("started_at") else None,
                completed_at=datetime.fromisoformat(progress_data["completed_at"]) if progress_data.get("completed_at") else None,
            )
            tracker.phase_progress[phase] = progress
        
        return tracker
