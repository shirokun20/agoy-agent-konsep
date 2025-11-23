"""
Workflow Engine

Core workflow state machine implementation using python-statemachine.
"""

from pathlib import Path
from typing import Optional, Dict, Any, TYPE_CHECKING
from datetime import datetime

from statemachine import StateMachine, State

from .models import (
    WorkflowPhase,
    WorkflowContext,
    WorkflowState,
    PhaseTransition,
    WorkflowReport
)
from .tracker import WorkflowTracker
from .persistence import WorkflowPersistence

if TYPE_CHECKING:
    from .integration import WorkflowIntegration


class AgoyWorkflow(StateMachine):
    """
    Main workflow state machine for AGOY Agent.
    
    Phases:
    1. Constitution - Define project principles and governance
    2. Specification - Create requirements and specifications
    3. Planning - Technical design and implementation plan
    4. Implementation - Execute changes and development
    5. Validation - Verify against specifications
    6. Archive - Complete and archive the workflow
    """
    
    # Define states
    constitution = State(initial=True)
    specification = State()
    planning = State()
    implementation = State()
    validation = State()
    archive = State(final=True)
    
    # Define transitions
    start_specification = constitution.to(specification)
    start_planning = specification.to(planning)
    start_implementation = planning.to(implementation)
    start_validation = implementation.to(validation)
    complete = validation.to(archive)
    
    # Allow going back to previous phases if needed
    revise_specification = planning.to(specification)
    revise_planning = implementation.to(planning)
    revise_implementation = validation.to(implementation)
    
    def __init__(self, context: WorkflowContext, integration: Optional['WorkflowIntegration'] = None):
        """Initialize workflow with context"""
        self.context = context
        self.states_dict: Dict[str, WorkflowState] = {}
        self.transitions_history: list[PhaseTransition] = []
        self.integration = integration
        self.tracker = WorkflowTracker()  # Initialize progress tracker
        super().__init__()
        
    def on_enter_state(self, target: State, event: str):
        """Called when entering any state"""
        phase = WorkflowPhase(target.id)
        timestamp = datetime.now()
        
        # Create state entry if not exists
        if phase.value not in self.states_dict:
            self.states_dict[phase.value] = WorkflowState(
                phase=phase,
                started_at=timestamp
            )
        
        # Update state
        state = self.states_dict[phase.value]
        state.updated_at = timestamp
        
        # Record transition
        transition = PhaseTransition(
            from_phase=WorkflowPhase(self.current_state.id) if hasattr(self, 'current_state') else None,
            to_phase=phase,
            timestamp=timestamp,
            triggered_by=event
        )
        self.transitions_history.append(transition)
        
        # Update context
        self.context.current_phase = phase
        self.context.history.append({
            'phase': phase.value,
            'timestamp': timestamp.isoformat(),
            'event': event
        })
        
        # Start phase tracking
        self.tracker.start_phase(phase)
        
        print(f"📍 Entered phase: {phase.value} (triggered by: {event})")
        
        # Call integration handler if available
        if self.integration:
            handler = self.integration.get_phase_handler(phase)
            if handler:
                integration_result = handler(self.context.metadata)
                # Store integration result in context metadata
                self.context.metadata[f"{phase.value}_info"] = integration_result
        
    def on_exit_state(self, source: State, event: str):
        """Called when exiting any state"""
        phase = WorkflowPhase(source.id)
        print(f"📤 Exiting phase: {phase.value}")
        
    def get_current_phase(self) -> WorkflowPhase:
        """Get current workflow phase"""
        return WorkflowPhase(self.current_state.id)
    
    def get_state(self, phase: WorkflowPhase) -> Optional[WorkflowState]:
        """Get state for a specific phase"""
        return self.states_dict.get(phase.value)
    
    def update_progress(self, phase: WorkflowPhase, progress: float, tasks_completed: int = 0, tasks_total: int = 0):
        """Update progress for a phase"""
        if phase.value in self.states_dict:
            state = self.states_dict[phase.value]
            state.progress = progress
            state.tasks_completed = tasks_completed
            state.tasks_total = tasks_total
            state.updated_at = datetime.now()
            
        # Update tracker as well
        self.tracker.set_phase_progress(phase, progress, tasks_completed, tasks_total)
            
    def generate_report(self) -> WorkflowReport:
        """Generate comprehensive workflow report"""
        current_phase = self.get_current_phase()
        
        # Calculate overall progress
        phase_weights = {
            WorkflowPhase.CONSTITUTION: 0.10,
            WorkflowPhase.SPECIFICATION: 0.15,
            WorkflowPhase.PLANNING: 0.15,
            WorkflowPhase.IMPLEMENTATION: 0.40,
            WorkflowPhase.VALIDATION: 0.15,
            WorkflowPhase.ARCHIVE: 0.05,
        }
        
        overall_progress = 0.0
        for phase, weight in phase_weights.items():
            if phase.value in self.states_dict:
                state = self.states_dict[phase.value]
                overall_progress += state.progress * weight
        
        # Find earliest start time
        start_times = [s.started_at for s in self.states_dict.values()]
        started_at = min(start_times) if start_times else datetime.now()
        
        # Find latest update time
        update_times = [s.updated_at for s in self.states_dict.values()]
        last_updated = max(update_times) if update_times else datetime.now()
        
        return WorkflowReport(
            current_phase=current_phase,
            phase_states=self.states_dict,
            transitions=self.transitions_history,
            overall_progress=overall_progress,
            started_at=started_at,
            last_updated=last_updated
        )


class WorkflowEngine:
    """High-level workflow management engine"""
    
    def __init__(self, project_path: Path):
        self.project_path = project_path
        self.workflow: Optional[AgoyWorkflow] = None
        self.persistence = WorkflowPersistence(project_path)
        
    def initialize(self, with_integration: bool = True) -> AgoyWorkflow:
        """
        Initialize a new workflow.
        
        Args:
            with_integration: Whether to enable Phase 1 module integration
            
        Returns:
            Initialized workflow
        """
        context = WorkflowContext(project_path=str(self.project_path))
        
        # Create integration if requested
        integration = None
        if with_integration:
            from .integration import WorkflowIntegration
            integration = WorkflowIntegration(self.project_path)
        
        self.workflow = AgoyWorkflow(context, integration)
        return self.workflow
    
    def load(self, with_integration: bool = True) -> Optional[AgoyWorkflow]:
        """
        Load existing workflow from project.
        
        Args:
            with_integration: Whether to enable Phase 1 module integration
            
        Returns:
            Loaded workflow, or None if no saved state exists
        """
        state_data = self.persistence.load()
        if not state_data:
            return None
        
        # Deserialize context
        context = self.persistence.deserialize_context(state_data)
        
        # Create integration if requested
        integration = None
        if with_integration:
            from .integration import WorkflowIntegration
            integration = WorkflowIntegration(self.project_path)
        
        # Create workflow with restored context
        self.workflow = AgoyWorkflow(context, integration)
        
        # Restore states
        self.workflow.states_dict = self.persistence.deserialize_states(state_data)
        
        # Restore transitions
        self.workflow.transitions_history = self.persistence.deserialize_transitions(state_data)
        
        # Restore tracker
        self.workflow.tracker = self.persistence.deserialize_tracker(state_data)
        
        # Restore current state in state machine
        current_state_id = state_data.get("current_state")
        if current_state_id:
            # Set the state machine to the saved state
            self.workflow.current_state = getattr(self.workflow, current_state_id)
        
        print(f"✅ Workflow loaded from {self.persistence.state_file}")
        return self.workflow
    
    def save(self) -> None:
        """
        Save workflow state to project.
        
        Raises:
            ValueError: If no workflow is initialized
        """
        if not self.workflow:
            raise ValueError("No workflow to save. Initialize or load a workflow first.")
        
        self.persistence.save(
            context=self.workflow.context,
            states_dict=self.workflow.states_dict,
            transitions=self.workflow.transitions_history,
            tracker=self.workflow.tracker,
            current_state_id=self.workflow.current_state.id
        )
        
        print(f"💾 Workflow saved to {self.persistence.state_file}")
    
    def delete_saved_state(self) -> bool:
        """
        Delete saved workflow state from project.
        
        Returns:
            True if state was deleted, False if no state existed
        """
        if self.persistence.exists():
            self.persistence.delete()
            print(f"🗑️ Workflow state deleted from {self.persistence.state_file}")
            return True
        return False
    
    def initialize_workflow(self) -> bool:
        """
        Initialize workflow (alias for initialize).
        
        Returns:
            True if successful
        """
        try:
            self.initialize()
            return True
        except Exception:
            return False
    
    def advance_phase(self) -> bool:
        """
        Advance to the next workflow phase.
        
        Returns:
            True if phase was advanced successfully
        """
        if not self.workflow:
            self.load()
            if not self.workflow:
                return False
        
        try:
            current_phase = self.workflow.get_current_phase()
            
            # Determine next transition based on current phase
            if current_phase == WorkflowPhase.CONSTITUTION:
                self.workflow.start_specification()
            elif current_phase == WorkflowPhase.SPECIFICATION:
                self.workflow.start_planning()
            elif current_phase == WorkflowPhase.PLANNING:
                self.workflow.start_implementation()
            elif current_phase == WorkflowPhase.IMPLEMENTATION:
                self.workflow.start_validation()
            elif current_phase == WorkflowPhase.VALIDATION:
                self.workflow.complete()
            else:
                return False  # Cannot advance from final state
            
            # Save the updated workflow
            self.save()
            return True
            
        except Exception:
            return False
    
    def get_current_phase(self) -> Optional[WorkflowPhase]:
        """
        Get current workflow phase.
        
        Returns:
            Current phase or None if no workflow
        """
        if not self.workflow:
            self.load()
            if not self.workflow:
                return None
        return self.workflow.get_current_phase()
    
    def get_workflow_status(self) -> Dict[str, Any]:
        """
        Get current workflow status.
        
        Returns:
            Dictionary with workflow status information
            
        Raises:
            ValueError: If no workflow is initialized
        """
        if not self.workflow:
            # Try to load existing workflow
            self.load()
            if not self.workflow:
                raise ValueError("No workflow initialized. Run 'workflow init' first.")
        
        report = self.workflow.generate_report()
        
        return {
            'current_phase': report.current_phase,
            'progress': f"{report.overall_progress:.1%}",
            'started_at': report.started_at.strftime('%Y-%m-%d %H:%M:%S'),
            'last_updated': report.last_updated.strftime('%Y-%m-%d %H:%M:%S'),
            'phase_count': len(report.phase_states),
            'transition_count': len(report.transitions)
        }
