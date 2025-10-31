# Workflow Engine Documentation

## Overview

The AGOY Workflow Engine is a sophisticated state machine-based system that orchestrates the entire lifecycle of AI-assisted project development. It provides a structured, trackable, and persistent workflow through six distinct phases, from initial project constitution to final archival.

### Key Features

- 🔄 **State Machine Architecture**: Built on `python-statemachine` for reliable state transitions
- 📊 **Progress Tracking**: Real-time progress monitoring with weighted calculations
- 💾 **State Persistence**: Save and restore workflow state across sessions
- 🔗 **Phase 1 Integration**: Seamless connection with constitution, changes, and project modules
- ✅ **Validation System**: Prerequisite checks and transition validation
- 🎯 **Six-Phase Lifecycle**: Comprehensive workflow from concept to completion

## Architecture

### System Components

```
┌─────────────────────────────────────────────────────────────┐
│                      WorkflowEngine                         │
│  ┌────────────────────────────────────────────────────┐     │
│  │           AgoyWorkflow (StateMachine)              │     │
│  │                                                    │     │
│  │  ┌─────┐   ┌─────┐   ┌─────┐   ┌─────┐   ┌─────┐   │     │
│  │  │Const│ → │Spec │ → │Plan │ → │Impl │ → │Valid│   │     │
│  │  └─────┘   └─────┘   └─────┘   └─────┘   └─────┘   │     │
│  │                            ↓                       │     │
│  │                       ┌─────────┐                  │     │
│  │                       │ Archive │                  │     │
│  │                       └─────────┘                  │     │
│  └────────────────────────────────────────────────────┘     │
│                                                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐       │
│  │   Tracker    │  │ Persistence  │  │  Validator   │       │
│  │              │  │              │  │              │       │
│  │ - Progress   │  │ - Save/Load  │  │ - Prereqs    │       │
│  │ - Time Est   │  │ - JSON State │  │ - Transitions│       │
│  └──────────────┘  └──────────────┘  └──────────────┘       │
│                                                             │
│  ┌──────────────────────────────────────────────────┐       │
│  │          WorkflowIntegration                     │       │
│  │                                                  │       │
│  │  Constitution  ←→  Changes  ←→  Project          │       │
│  └──────────────────────────────────────────────────┘       │
└─────────────────────────────────────────────────────────────┘
```

### Core Components

1. **WorkflowEngine**: High-level API for workflow management
2. **AgoyWorkflow**: State machine with 6 phases and transition logic
3. **WorkflowTracker**: Progress monitoring and time estimation
4. **WorkflowPersistence**: State serialization and restoration
5. **WorkflowValidator**: Transition and prerequisite validation
6. **WorkflowIntegration**: Bridge to Phase 1 modules

## Workflow Phases

The workflow follows a structured six-phase lifecycle:

### 1. Constitution Phase (20% weight)

**Purpose**: Establish project principles, governance model, and quality standards.

**Activities**:
- Define project constitution
- Set governance model (Enterprise, Open Source, etc.)
- Establish quality gates and criteria
- Define core principles and constraints

**Prerequisites**: 
- Project initialized

**Exit Criteria**:
- Constitution file created (`agoy-constitution.yaml`)
- All required fields populated
- Quality gates defined

**Integration**:
```python
constitution_info = {
    'has_constitution': bool,
    'governance_model': str,
    'quality_gates_count': int,
    'principles_count': int
}
```

### 2. Specification Phase (20% weight)

**Purpose**: Create detailed requirements and specifications.

**Activities**:
- Write feature specifications
- Define API contracts
- Document data models
- Create user stories

**Prerequisites**:
- Constitution phase completed

**Exit Criteria**:
- At least one specification created
- Specifications validated

**Integration**:
```python
specification_info = {
    'specs_count': int,
    'spec_types': List[str],
    'last_updated': str
}
```

### 3. Planning Phase (15% weight)

**Purpose**: Technical design and implementation planning.

**Activities**:
- Architecture design
- Technical planning
- Resource allocation
- Timeline estimation

**Prerequisites**:
- Specification phase completed
- Specifications exist

**Exit Criteria**:
- Implementation plan created
- Architecture documented

**Integration**:
```python
planning_info = {
    'plan_exists': bool,
    'architecture_defined': bool
}
```

### 4. Implementation Phase (30% weight)

**Purpose**: Execute changes and development work.

**Activities**:
- Code changes
- Feature implementation
- Bug fixes
- Refactoring

**Prerequisites**:
- Planning phase completed

**Exit Criteria**:
- Changes implemented
- Code reviewed

**Integration**:
```python
implementation_info = {
    'active_changes': int,
    'pending_changes': int,
    'total_changes': int
}
```

### 5. Validation Phase (10% weight)

**Purpose**: Verify implementation against specifications.

**Activities**:
- Testing
- Quality assurance
- Specification compliance check
- Performance validation

**Prerequisites**:
- Implementation phase completed

**Exit Criteria**:
- All tests passed
- Specifications validated

**Integration**:
```python
validation_info = {
    'tests_passed': bool,
    'quality_checks_passed': bool
}
```

### 6. Archive Phase (5% weight)

**Purpose**: Complete and archive the workflow.

**Activities**:
- Documentation finalization
- Artifact archival
- Lessons learned
- Project closure

**Prerequisites**:
- Validation phase completed

**Exit Criteria**:
- All artifacts archived
- Documentation complete

**Integration**:
```python
archive_info = {
    'artifacts_count': int,
    'documentation_complete': bool
}
```

## State Machine Transitions

### Forward Transitions

```
constitution → specification  (start_specification)
specification → planning       (start_planning)
planning → implementation      (start_implementation)
implementation → validation    (start_validation)
validation → archive           (complete)
```

### Backward Transitions (Revision)

```
planning → specification       (revise_specification)
implementation → planning      (revise_planning)
validation → implementation    (revise_implementation)
```

### Transition Diagram

```
    ┌──────────────┐
    │Constitution  │
    └──────┬───────┘
           │ start_specification
           ▼
    ┌──────────────┐
    │Specification │◄─────┐
    └──────┬───────┘      │
           │              │ revise_specification
           │ start_planning
           ▼              │
    ┌──────────────┐      │
    │   Planning   ├──────┘
    └──────┬───────┘◄─────┐
           │              │
           │              │ revise_planning
           │ start_implementation
           ▼              │
    ┌──────────────┐      │
    │Implementation├──────┘
    └──────┬───────┘◄─────┐
           │              │
           │              │ revise_implementation
           │ start_validation
           ▼              │
    ┌──────────────┐      │
    │  Validation  ├──────┘
    └──────┬───────┘
           │ complete
           ▼
    ┌──────────────┐
    │   Archive    │
    └──────────────┘
```

## Usage Examples

### Basic Workflow Usage

```python
from pathlib import Path
from src.agoy.workflow import WorkflowEngine, WorkflowPhase

# Initialize workflow engine
project_path = Path("/path/to/project")
engine = WorkflowEngine(project_path)

# Create new workflow
workflow = engine.initialize(with_integration=True)

# Check current phase
current_phase = workflow.get_current_phase()
print(f"Current phase: {current_phase.value}")

# Transition to next phase
workflow.send("start_specification")

# Update progress
workflow.update_progress(
    WorkflowPhase.SPECIFICATION,
    progress=0.5,
    tasks_completed=5,
    tasks_total=10
)

# Generate report
report = workflow.generate_report()
print(f"Overall progress: {report.overall_progress * 100:.1f}%")
```

### Progress Tracking

```python
from src.agoy.workflow import WorkflowTracker, WorkflowPhase

# Access tracker from workflow
tracker = workflow.tracker

# Start a phase
tracker.start_phase(WorkflowPhase.IMPLEMENTATION)

# Update phase progress
tracker.set_phase_progress(
    WorkflowPhase.IMPLEMENTATION,
    progress=0.75,
    tasks_completed=15,
    tasks_total=20
)

# Complete a phase
tracker.complete_phase(WorkflowPhase.IMPLEMENTATION)

# Get progress summary
summary = tracker.get_progress_summary()
print(summary)

# Get progress bar
bar = tracker.get_progress_bar(width=50)
print(bar)
# Output: [█████████████████████████░░░░░░░░░░░░░░░░░░░░░░░░░] 50.0%

# Estimate remaining time
remaining = tracker.estimate_remaining_time(WorkflowPhase.VALIDATION)
if remaining:
    print(f"Estimated remaining time: {remaining / 3600:.1f} hours")
```

### Workflow Persistence

```python
from src.agoy.workflow import WorkflowEngine

# Save workflow state
engine.save()
# Output: 💾 Workflow saved to /path/to/project/.agoy/workflow-state.json

# Load workflow state (in new session)
engine2 = WorkflowEngine(project_path)
workflow2 = engine2.load(with_integration=True)

if workflow2:
    print(f"Workflow restored to: {workflow2.current_state.id}")
    print(f"Progress: {workflow2.tracker.calculate_overall_progress() * 100:.1f}%")
else:
    print("No saved workflow found")

# Delete saved state
engine.delete_saved_state()
# Output: 🗑️  Workflow state deleted
```

### Validation

```python
from src.agoy.workflow import WorkflowValidator, WorkflowPhase

validator = WorkflowValidator()

# Validate transition
result = validator.validate_transition(
    from_phase=WorkflowPhase.SPECIFICATION,
    to_phase=WorkflowPhase.PLANNING
)

if result.is_valid:
    print("Transition is valid!")
else:
    for error in result.errors:
        print(f"Error: {error}")

# Validate prerequisites
metadata = {
    'constitution_file': '/path/to/constitution.yaml',
    'specs_count': 5
}

result = validator.validate_phase_prerequisites(
    WorkflowPhase.PLANNING,
    metadata
)

if not result.is_valid:
    print("Prerequisites not met:")
    for error in result.errors:
        print(f"  - {error}")
```

### Integration with Phase 1 Modules

```python
from src.agoy.workflow import WorkflowIntegration, WorkflowPhase
from pathlib import Path

# Create integration
integration = WorkflowIntegration(Path("/path/to/project"))

# Create constitution
constitution_data = {
    'name': 'My Project',
    'governance_model': 'ENTERPRISE',
    'principles': ['Quality', 'Security']
}

constitution = integration.create_constitution_for_project(constitution_data)

# Create change proposal
change_data = {
    'title': 'Add feature X',
    'type': 'FEATURE',
    'why': 'To improve user experience with new functionality',
    'what': 'Implement feature X with proper error handling and tests',
    'impact_level': 'MODERATE'
}

proposal = integration.create_change_proposal(change_data)

# Get phase handler
handler = integration.get_phase_handler(WorkflowPhase.IMPLEMENTATION)
if handler:
    result = handler({'project_path': '/path/to/project'})
    print(f"Active changes: {result.get('active_changes', 0)}")
```

## API Reference

### WorkflowEngine

```python
class WorkflowEngine:
    def __init__(self, project_path: Path)
    
    def initialize(self, with_integration: bool = True) -> AgoyWorkflow
        """Initialize a new workflow."""
    
    def load(self, with_integration: bool = True) -> Optional[AgoyWorkflow]
        """Load existing workflow from saved state."""
    
    def save(self) -> None
        """Save current workflow state to JSON."""
    
    def delete_saved_state(self) -> None
        """Delete saved workflow state file."""
```

### AgoyWorkflow

```python
class AgoyWorkflow(StateMachine):
    # States
    constitution: State
    specification: State
    planning: State
    implementation: State
    validation: State
    archive: State
    
    # Forward transitions
    start_specification: Transition
    start_planning: Transition
    start_implementation: Transition
    start_validation: Transition
    complete: Transition
    
    # Backward transitions
    revise_specification: Transition
    revise_planning: Transition
    revise_implementation: Transition
    
    def get_current_phase(self) -> WorkflowPhase
        """Get current workflow phase."""
    
    def update_progress(
        self,
        phase: WorkflowPhase,
        progress: float,
        tasks_completed: int = 0,
        tasks_total: int = 0
    ) -> None
        """Update progress for a specific phase."""
    
    def generate_report(self) -> WorkflowReport
        """Generate comprehensive workflow report."""
```

### WorkflowTracker

```python
class WorkflowTracker:
    def set_phase_progress(
        self,
        phase: WorkflowPhase,
        progress: float,
        tasks_completed: int = 0,
        tasks_total: int = 0
    ) -> None
        """Update progress for a phase."""
    
    def get_phase_progress(self, phase: WorkflowPhase) -> PhaseProgress
        """Get progress for a specific phase."""
    
    def start_phase(self, phase: WorkflowPhase) -> None
        """Mark a phase as started."""
    
    def complete_phase(self, phase: WorkflowPhase) -> None
        """Mark a phase as completed."""
    
    def calculate_overall_progress(self) -> float
        """Calculate overall workflow progress (0.0-1.0)."""
    
    def get_progress_summary(self) -> str
        """Get human-readable progress summary."""
    
    def get_progress_bar(self, width: int = 50) -> str
        """Generate ASCII progress bar."""
    
    def estimate_remaining_time(
        self,
        current_phase: WorkflowPhase
    ) -> Optional[float]
        """Estimate remaining time in seconds."""
```

### WorkflowPersistence

```python
class WorkflowPersistence:
    def __init__(self, project_path: Path)
    
    def save(
        self,
        context: WorkflowContext,
        states_dict: Dict[str, WorkflowState],
        transitions: list[PhaseTransition],
        tracker: WorkflowTracker,
        current_state_id: str
    ) -> None
        """Save workflow state to JSON file."""
    
    def load(self) -> Optional[Dict[str, Any]]
        """Load workflow state from JSON file."""
    
    def exists(self) -> bool
        """Check if workflow state file exists."""
    
    def delete(self) -> None
        """Delete the workflow state file."""
```

### WorkflowValidator

```python
class WorkflowValidator:
    def validate_transition(
        self,
        from_phase: WorkflowPhase,
        to_phase: WorkflowPhase
    ) -> ValidationResult
        """Validate if transition is allowed."""
    
    def validate_phase_prerequisites(
        self,
        phase: WorkflowPhase,
        metadata: Dict[str, Any]
    ) -> ValidationResult
        """Validate phase prerequisites."""
```

## Data Models

### WorkflowPhase (Enum)

```python
class WorkflowPhase(str, Enum):
    CONSTITUTION = "constitution"
    SPECIFICATION = "specification"
    PLANNING = "planning"
    IMPLEMENTATION = "implementation"
    VALIDATION = "validation"
    ARCHIVE = "archive"
```

### WorkflowContext

```python
@dataclass
class WorkflowContext:
    project_path: str
    current_phase: Optional[WorkflowPhase] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
    history: List[Dict[str, Any]] = field(default_factory=list)
```

### WorkflowState

```python
@dataclass
class WorkflowState:
    phase: WorkflowPhase
    started_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    completed: bool = False
    progress: float = 0.0
    tasks_completed: int = 0
    tasks_total: int = 0
    validation_passed: bool = False
    errors: List[str] = field(default_factory=list)
```

### PhaseProgress

```python
@dataclass
class PhaseProgress:
    phase: WorkflowPhase
    progress: float = 0.0
    tasks_completed: int = 0
    tasks_total: int = 0
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    
    @property
    def is_started(self) -> bool
    @property
    def is_completed(self) -> bool
    @property
    def duration_seconds(self) -> Optional[float]
    @property
    def task_progress(self) -> float
```

## Best Practices

### 1. Always Use with Integration

Enable Phase 1 integration for full functionality:

```python
workflow = engine.initialize(with_integration=True)
```

### 2. Save Progress Regularly

Save workflow state after significant changes:

```python
# After completing a phase
workflow.send("start_planning")
engine.save()

# After major progress updates
workflow.update_progress(WorkflowPhase.PLANNING, 0.5, 5, 10)
engine.save()
```

### 3. Validate Before Transitions

Check prerequisites before attempting transitions:

```python
validator = WorkflowValidator()
result = validator.validate_phase_prerequisites(
    WorkflowPhase.IMPLEMENTATION,
    workflow.context.metadata
)

if result.is_valid:
    workflow.send("start_implementation")
else:
    print("Prerequisites not met:", result.errors)
```

### 4. Track Progress Granularly

Update progress with task counts for better tracking:

```python
workflow.update_progress(
    WorkflowPhase.IMPLEMENTATION,
    progress=0.6,
    tasks_completed=12,
    tasks_total=20
)
```

### 5. Use Backward Transitions Carefully

Only use revision transitions when necessary:

```python
# If specifications need revision
if specs_need_changes:
    workflow.send("revise_specification")
    # Update specs
    # Then resume
    workflow.send("start_planning")
```

### 6. Monitor Time Estimates

Use time estimation for project planning:

```python
remaining = tracker.estimate_remaining_time(current_phase)
if remaining:
    hours = remaining / 3600
    print(f"Estimated completion: {hours:.1f} hours")
```

## Troubleshooting

### Issue: Workflow State Not Saving

**Symptom**: `save()` completes but no file created.

**Solution**: Check directory permissions and ensure `.agoy` directory can be created:

```python
project_path = Path("/path/to/project")
agoy_dir = project_path / ".agoy"
agoy_dir.mkdir(parents=True, exist_ok=True)
```

### Issue: Invalid Transition Error

**Symptom**: `send()` raises exception about invalid transition.

**Solution**: Check current state and valid transitions:

```python
print(f"Current state: {workflow.current_state.id}")
print(f"Available transitions: {[t.name for t in workflow.current_state.transitions]}")
```

### Issue: Load Returns None

**Symptom**: `load()` returns `None` despite saved state existing.

**Solution**: Check for JSON corruption or version mismatch:

```python
import json

state_file = project_path / ".agoy" / "workflow-state.json"
if state_file.exists():
    with open(state_file) as f:
        data = json.load(f)
        print(f"State version: {data.get('version')}")
        print(f"Current phase: {data.get('current_state')}")
```

### Issue: Integration Handlers Not Called

**Symptom**: Phase handlers not executing.

**Solution**: Ensure integration is enabled:

```python
# Correct
workflow = engine.initialize(with_integration=True)

# Integration disabled
workflow = engine.initialize(with_integration=False)
```

### Issue: Progress Not Updating

**Symptom**: Progress remains at 0.0 despite updates.

**Solution**: Ensure you're updating the correct phase:

```python
current = workflow.get_current_phase()
workflow.update_progress(current, 0.5, 5, 10)
```

## File Locations

### Workflow State File

```
<project_path>/.agoy/workflow-state.json
```

Example structure:
```json
{
  "version": "1.0",
  "saved_at": "2025-10-31T14:30:00",
  "current_state": "specification",
  "context": {
    "project_path": "/path/to/project",
    "current_phase": "specification",
    "metadata": {},
    "history": []
  },
  "states": {
    "constitution": {
      "phase": "constitution",
      "progress": 1.0,
      "tasks_completed": 10,
      "tasks_total": 10
    }
  },
  "transitions": [],
  "tracker": {}
}
```

## Testing

### Running Tests

```bash
# Run all workflow tests
python3 -m pytest tests/unit/test_workflow*.py -v

# Run specific test file
python3 -m pytest tests/unit/test_workflow_engine.py -v

# Run with coverage
python3 -m pytest tests/unit/test_workflow*.py --cov=src/agoy/workflow --cov-report=html
```

### Test Coverage

- `workflow/engine.py`: 98%
- `workflow/models.py`: 100%
- `workflow/tracker.py`: 99%
- `workflow/persistence.py`: 99%
- `workflow/validator.py`: 58%
- `workflow/integration.py`: 92%

## Future Enhancements

### Planned Features

1. **Workflow Templates**: Pre-configured workflows for common project types
2. **Phase Hooks**: Custom callbacks for phase events
3. **Parallel Phases**: Support for concurrent phase execution
4. **Workflow Analytics**: Historical analysis and metrics
5. **Export Reports**: PDF/HTML report generation
6. **Phase Duration Targets**: Set and track time goals per phase
7. **Notification System**: Alerts for phase completion and issues
8. **Workflow Branching**: Support for multiple workflow variants

### Version Migration

When state file format changes, the persistence layer will automatically handle migration:

```python
# Current version: 1.0
# Future versions will be migrated transparently
workflow = engine.load()  # Automatically migrates from older versions
```

## Related Documentation

- [Phase 1: Constitution System](../guides/AGOY-AGENT.md#constitution-system)
- [Phase 1: Change Management](../guides/AGOY-AGENT.md#change-management)
- [Phase 1: Project State](../guides/AGOY-AGENT.md#project-state)
- [AGOY Improvement Roadmap](../design/AGOY-IMPROVEMENT-ROADMAP.md)

## Support

For issues, questions, or contributions:

1. Check existing tests for usage examples
2. Review this documentation
3. Check the troubleshooting section
4. Review Phase 1 documentation for integration details

---

**Last Updated**: October 31, 2025  
**Version**: 1.0  
**Status**: Production Ready ✅
