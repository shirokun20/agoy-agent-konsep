"""
Unit tests for workflow persistence.
"""

import json
import pytest
from pathlib import Path
from datetime import datetime, timedelta
from tempfile import TemporaryDirectory

from src.agoy.workflow.persistence import WorkflowPersistence, WORKFLOW_STATE_VERSION
from src.agoy.workflow.models import WorkflowPhase, WorkflowContext, WorkflowState, PhaseTransition
from src.agoy.workflow.tracker import WorkflowTracker, PhaseProgress
from src.agoy.workflow.engine import WorkflowEngine


class TestWorkflowPersistence:
    """Tests for WorkflowPersistence class"""
    
    def test_persistence_initialization(self):
        """Test WorkflowPersistence initialization"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            persistence = WorkflowPersistence(project_path)
            
            assert persistence.project_path == project_path
            assert persistence.state_file == project_path / ".agoy" / "workflow-state.json"
    
    def test_save_creates_directory(self):
        """Test that save creates .agoy directory if it doesn't exist"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            persistence = WorkflowPersistence(project_path)
            
            context = WorkflowContext(project_path=str(project_path))
            states_dict = {}
            transitions = []
            tracker = WorkflowTracker()
            
            persistence.save(context, states_dict, transitions, tracker, "constitution")
            
            assert persistence.state_file.parent.exists()
            assert persistence.state_file.exists()
    
    def test_save_and_load_basic_workflow(self):
        """Test saving and loading basic workflow state"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            persistence = WorkflowPersistence(project_path)
            
            # Create test data
            context = WorkflowContext(
                project_path=str(project_path),
                current_phase=WorkflowPhase.CONSTITUTION,
                metadata={"test": "data"},
                history=[{"phase": "constitution", "timestamp": "2025-10-31T10:00:00"}]
            )
            
            states_dict = {
                "constitution": WorkflowState(
                    phase=WorkflowPhase.CONSTITUTION,
                    progress=0.5,
                    tasks_completed=5,
                    tasks_total=10,
                    started_at=datetime.now(),
                    updated_at=datetime.now()
                )
            }
            
            transitions = [
                PhaseTransition(
                    from_phase=None,
                    to_phase=WorkflowPhase.CONSTITUTION,
                    timestamp=datetime.now(),
                    triggered_by="__initial__"
                )
            ]
            
            tracker = WorkflowTracker()
            tracker.start_phase(WorkflowPhase.CONSTITUTION)
            tracker.set_phase_progress(WorkflowPhase.CONSTITUTION, 0.5, 5, 10)
            
            # Save
            persistence.save(context, states_dict, transitions, tracker, "constitution")
            
            # Load
            loaded_data = persistence.load()
            
            assert loaded_data is not None
            assert loaded_data["version"] == WORKFLOW_STATE_VERSION
            assert loaded_data["current_state"] == "constitution"
            assert loaded_data["context"]["current_phase"] == "constitution"
            assert loaded_data["context"]["metadata"]["test"] == "data"
    
    def test_serialize_context(self):
        """Test context serialization"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            persistence = WorkflowPersistence(project_path)
            
            context = WorkflowContext(
                project_path=str(project_path),
                current_phase=WorkflowPhase.SPECIFICATION,
                metadata={"key": "value"},
                history=[{"event": "test"}]
            )
            
            serialized = persistence._serialize_context(context)
            
            assert serialized["project_path"] == str(project_path)
            assert serialized["current_phase"] == "specification"
            assert serialized["metadata"]["key"] == "value"
            assert serialized["history"][0]["event"] == "test"
    
    def test_serialize_states(self):
        """Test states dictionary serialization"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            persistence = WorkflowPersistence(project_path)
            
            now = datetime.now()
            states_dict = {
                "planning": WorkflowState(
                    phase=WorkflowPhase.PLANNING,
                    progress=0.75,
                    tasks_completed=15,
                    tasks_total=20,
                    started_at=now,
                    updated_at=now
                )
            }
            
            serialized = persistence._serialize_states(states_dict)
            
            assert "planning" in serialized
            assert serialized["planning"]["phase"] == "planning"
            assert serialized["planning"]["progress"] == 0.75
            assert serialized["planning"]["tasks_completed"] == 15
            assert serialized["planning"]["tasks_total"] == 20
            assert serialized["planning"]["started_at"] == now.isoformat()
    
    def test_serialize_transitions(self):
        """Test transitions list serialization"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            persistence = WorkflowPersistence(project_path)
            
            now = datetime.now()
            transitions = [
                PhaseTransition(
                    from_phase=WorkflowPhase.CONSTITUTION,
                    to_phase=WorkflowPhase.SPECIFICATION,
                    timestamp=now,
                    triggered_by="start_specification"
                )
            ]
            
            serialized = persistence._serialize_transitions(transitions)
            
            assert len(serialized) == 1
            assert serialized[0]["from_phase"] == "constitution"
            assert serialized[0]["to_phase"] == "specification"
            assert serialized[0]["timestamp"] == now.isoformat()
            assert serialized[0]["triggered_by"] == "start_specification"
    
    def test_serialize_tracker(self):
        """Test tracker serialization"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            persistence = WorkflowPersistence(project_path)
            
            tracker = WorkflowTracker()
            tracker.start_phase(WorkflowPhase.IMPLEMENTATION)
            tracker.set_phase_progress(WorkflowPhase.IMPLEMENTATION, 0.6, 6, 10)
            tracker.complete_phase(WorkflowPhase.CONSTITUTION)
            
            serialized = persistence._serialize_tracker(tracker)
            
            assert "implementation" in serialized
            assert serialized["implementation"]["progress"] == 0.6
            assert serialized["implementation"]["started_at"] is not None
            
            assert "constitution" in serialized
            assert serialized["constitution"]["completed_at"] is not None
    
    def test_deserialize_context(self):
        """Test context deserialization"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            persistence = WorkflowPersistence(project_path)
            
            data = {
                "context": {
                    "project_path": str(project_path),
                    "current_phase": "validation",
                    "metadata": {"test": "value"},
                    "history": [{"event": "test"}]
                }
            }
            
            context = persistence.deserialize_context(data)
            
            assert context.project_path == str(project_path)
            assert context.current_phase == WorkflowPhase.VALIDATION
            assert context.metadata["test"] == "value"
            assert len(context.history) == 1
    
    def test_deserialize_states(self):
        """Test states dictionary deserialization"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            persistence = WorkflowPersistence(project_path)
            
            now = datetime.now()
            data = {
                "states": {
                    "archive": {
                        "phase": "archive",
                        "progress": 1.0,
                        "tasks_completed": 10,
                        "tasks_total": 10,
                        "started_at": now.isoformat(),
                        "updated_at": now.isoformat()
                    }
                }
            }
            
            states_dict = persistence.deserialize_states(data)
            
            assert "archive" in states_dict
            assert states_dict["archive"].phase == WorkflowPhase.ARCHIVE
            assert states_dict["archive"].progress == 1.0
            assert states_dict["archive"].tasks_completed == 10
    
    def test_deserialize_transitions(self):
        """Test transitions list deserialization"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            persistence = WorkflowPersistence(project_path)
            
            now = datetime.now()
            data = {
                "transitions": [
                    {
                        "from_phase": "planning",
                        "to_phase": "implementation",
                        "timestamp": now.isoformat(),
                        "triggered_by": "start_implementation"
                    }
                ]
            }
            
            transitions = persistence.deserialize_transitions(data)
            
            assert len(transitions) == 1
            assert transitions[0].from_phase == WorkflowPhase.PLANNING
            assert transitions[0].to_phase == WorkflowPhase.IMPLEMENTATION
            assert transitions[0].triggered_by == "start_implementation"
    
    def test_deserialize_tracker(self):
        """Test tracker deserialization"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            persistence = WorkflowPersistence(project_path)
            
            now = datetime.now()
            data = {
                "tracker": {
                    "constitution": {
                        "phase": "constitution",
                        "progress": 1.0,
                        "tasks_completed": 10,
                        "tasks_total": 10,
                        "started_at": now.isoformat(),
                        "completed_at": now.isoformat()
                    }
                }
            }
            
            tracker = persistence.deserialize_tracker(data)
            
            progress = tracker.get_phase_progress(WorkflowPhase.CONSTITUTION)
            assert progress.progress == 1.0
            assert progress.is_completed
    
    def test_exists_returns_false_when_no_file(self):
        """Test exists() returns False when file doesn't exist"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            persistence = WorkflowPersistence(project_path)
            
            assert not persistence.exists()
    
    def test_exists_returns_true_when_file_exists(self):
        """Test exists() returns True when file exists"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            persistence = WorkflowPersistence(project_path)
            
            # Create file
            context = WorkflowContext(project_path=str(project_path))
            persistence.save(context, {}, [], WorkflowTracker(), "constitution")
            
            assert persistence.exists()
    
    def test_delete_removes_state_file(self):
        """Test delete() removes state file"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            persistence = WorkflowPersistence(project_path)
            
            # Create file
            context = WorkflowContext(project_path=str(project_path))
            persistence.save(context, {}, [], WorkflowTracker(), "constitution")
            
            assert persistence.exists()
            
            # Delete
            persistence.delete()
            
            assert not persistence.exists()
    
    def test_load_returns_none_when_file_missing(self):
        """Test load() returns None when file doesn't exist"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            persistence = WorkflowPersistence(project_path)
            
            result = persistence.load()
            
            assert result is None
    
    def test_load_handles_invalid_json(self):
        """Test load() handles invalid JSON gracefully"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            persistence = WorkflowPersistence(project_path)
            
            # Create invalid JSON file
            persistence.state_file.parent.mkdir(parents=True, exist_ok=True)
            persistence.state_file.write_text("invalid json {")
            
            result = persistence.load()
            
            assert result is None


class TestWorkflowEngineWithPersistence:
    """Tests for WorkflowEngine persistence integration"""
    
    def test_save_workflow(self):
        """Test saving workflow through engine"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            engine = WorkflowEngine(project_path)
            
            # Initialize workflow
            workflow = engine.initialize(with_integration=False)
            workflow.update_progress(WorkflowPhase.CONSTITUTION, 0.5, 5, 10)
            
            # Save
            engine.save()
            
            assert engine.persistence.exists()
    
    def test_load_workflow(self):
        """Test loading workflow through engine"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            engine = WorkflowEngine(project_path)
            
            # Create and save workflow
            workflow = engine.initialize(with_integration=False)
            workflow.update_progress(WorkflowPhase.CONSTITUTION, 0.5, 5, 10)
            workflow.context.metadata["test_key"] = "test_value"
            engine.save()
            
            # Create new engine and load
            new_engine = WorkflowEngine(project_path)
            loaded_workflow = new_engine.load(with_integration=False)
            
            assert loaded_workflow is not None
            assert loaded_workflow.context.metadata["test_key"] == "test_value"
            assert loaded_workflow.states_dict["constitution"].progress == 0.5
    
    def test_load_returns_none_when_no_saved_state(self):
        """Test load() returns None when no saved state exists"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            engine = WorkflowEngine(project_path)
            
            loaded_workflow = engine.load()
            
            assert loaded_workflow is None
    
    def test_save_without_workflow_raises_error(self):
        """Test save() raises error when no workflow initialized"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            engine = WorkflowEngine(project_path)
            
            with pytest.raises(ValueError, match="No workflow to save"):
                engine.save()
    
    def test_roundtrip_workflow_state(self):
        """Test full roundtrip: initialize, save, load, verify"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            
            # Initialize and progress workflow
            engine1 = WorkflowEngine(project_path)
            workflow1 = engine1.initialize(with_integration=False)
            
            # Progress through multiple phases
            workflow1.update_progress(WorkflowPhase.CONSTITUTION, 1.0, 10, 10)
            workflow1.send("start_specification")
            workflow1.update_progress(WorkflowPhase.SPECIFICATION, 0.3, 3, 10)
            workflow1.context.metadata["custom_data"] = {"key": "value"}
            
            # Save
            engine1.save()
            
            # Load in new engine
            engine2 = WorkflowEngine(project_path)
            workflow2 = engine2.load(with_integration=False)
            
            # Verify restoration
            assert workflow2 is not None
            assert workflow2.current_state.id == "specification"
            assert workflow2.states_dict["constitution"].progress == 1.0
            assert workflow2.states_dict["specification"].progress == 0.3
            assert workflow2.context.metadata["custom_data"]["key"] == "value"
            assert len(workflow2.transitions_history) == 2  # initial + start_specification
    
    def test_delete_saved_state(self):
        """Test deleting saved workflow state"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            engine = WorkflowEngine(project_path)
            
            # Create and save workflow
            workflow = engine.initialize(with_integration=False)
            engine.save()
            
            assert engine.persistence.exists()
            
            # Delete
            engine.delete_saved_state()
            
            assert not engine.persistence.exists()
    
    def test_tracker_persistence(self):
        """Test that tracker state is persisted and restored"""
        with TemporaryDirectory() as tmpdir:
            project_path = Path(tmpdir)
            
            # Create and save workflow with tracker progress
            engine1 = WorkflowEngine(project_path)
            workflow1 = engine1.initialize(with_integration=False)
            
            workflow1.tracker.start_phase(WorkflowPhase.CONSTITUTION)
            workflow1.tracker.set_phase_progress(WorkflowPhase.CONSTITUTION, 0.7, 7, 10)
            workflow1.tracker.complete_phase(WorkflowPhase.CONSTITUTION)
            
            engine1.save()
            
            # Load and verify tracker
            engine2 = WorkflowEngine(project_path)
            workflow2 = engine2.load(with_integration=False)
            
            progress = workflow2.tracker.get_phase_progress(WorkflowPhase.CONSTITUTION)
            assert progress.progress == 1.0  # complete_phase sets progress to 1.0
            assert progress.is_completed
            assert progress.tasks_completed == 7
            assert progress.tasks_total == 10
