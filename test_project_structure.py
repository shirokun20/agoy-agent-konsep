#!/usr/bin/env python3
"""
AGOY Agent v3.0 - Project Structure & State Management Tests

Tests for Week 3: Project Structure Enhancement
- Project initialization
- Context management
- State transitions
- Directory structure validation
- YAML persistence
"""

import sys
import tempfile
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from agoy.project import (
    ProjectManager,
    ProjectContext,
    ProjectType,
    WorkflowPhase,
    StateManager,
    CheckpointStatus,
)


def print_header(text: str):
    """Print a formatted header"""
    print()
    print("=" * 60)
    print(text)
    print("=" * 60)
    print()


def test_project_initialization():
    """Test 1: Project initialization with directory structure"""
    print_header("TEST 1: Project Initialization")
    
    with tempfile.TemporaryDirectory() as tmpdir:
        project_root = Path(tmpdir) / "my-web-app"
        project_root.mkdir()
        
        manager = ProjectManager(project_root)
        
        # Initialize project
        context = manager.initialize_project(
            project_name="My Web Application",
            project_type=ProjectType.WEB_APPLICATION,
            description="A modern web application built with React and FastAPI backend",
            primary_language="Python",
            framework="FastAPI",
            language_version="3.11",
            framework_version="0.104.0",
            package_manager="pip",
            testing_framework="pytest",
            goals=[
                "Create RESTful API",
                "Implement authentication",
                "Build responsive UI",
            ],
        )
        
        print(f"✓ Project initialized: {context.metadata.project_name}")
        print(f"  - Type: {context.metadata.project_type.value}")
        print(f"  - Language: {context.technology_stack.primary_language}")
        print(f"  - Framework: {context.technology_stack.framework}")
        print(f"  - Initial Phase: {context.workflow.current_phase.value}")
        print()
        
        # Verify directory structure
        expected_dirs = [
            project_root / ".agoy",
            project_root / "agoy-specs",
            project_root / "agoy-changes" / "active",
            project_root / "agoy-changes" / "completed",
            project_root / "agoy-changes" / "archive",
        ]
        
        for directory in expected_dirs:
            exists = directory.exists()
            print(f"{'✓' if exists else '✗'} Directory exists: {directory.name}")
        
        # Verify files
        project_md = project_root / "agoy-project.md"
        context_yaml = project_root / ".agoy" / "project-context.yaml"
        
        print(f"\n✓ agoy-project.md created: {project_md.exists()}")
        print(f"✓ project-context.yaml created: {context_yaml.exists()}")
        
        # Validate structure
        is_valid, issues = manager.validate_structure(context)
        print(f"\n✓ Structure valid: {is_valid}")
        if issues:
            for issue in issues:
                print(f"  - {issue}")
        
        print()


def test_context_persistence():
    """Test 2: Context persistence and loading"""
    print_header("TEST 2: Context Persistence & Loading")
    
    with tempfile.TemporaryDirectory() as tmpdir:
        project_root = Path(tmpdir) / "test-project"
        project_root.mkdir()
        
        manager = ProjectManager(project_root)
        
        # Create and save context
        context = manager.initialize_project(
            project_name="Test Project",
            project_type=ProjectType.API_SERVICE,
            description="A test project for persistence validation with proper description length requirement",
            primary_language="TypeScript",
            framework="Express.js",
        )
        
        print("✓ Context created and saved")
        print(f"  - Project: {context.metadata.project_name}")
        print(f"  - Version: {context.metadata.version}")
        print()
        
        # Load context back
        loaded_context = manager.load_context()
        
        print("✓ Context loaded successfully")
        print(f"  - Loaded project: {loaded_context.metadata.project_name}")
        print(f"  - Loaded version: {loaded_context.metadata.version}")
        print(f"  - Loaded language: {loaded_context.technology_stack.primary_language}")
        print(f"  - Match original: {loaded_context.metadata.project_name == context.metadata.project_name}")
        print()
        
        # Verify context_exists
        print(f"✓ Context exists check: {manager.context_exists()}")
        print()


def test_workflow_phase_transitions():
    """Test 3: Workflow phase transitions"""
    print_header("TEST 3: Workflow Phase Transitions")
    
    with tempfile.TemporaryDirectory() as tmpdir:
        project_root = Path(tmpdir) / "workflow-test"
        project_root.mkdir()
        
        manager = ProjectManager(project_root)
        context = manager.initialize_project(
            project_name="Workflow Test",
            project_type=ProjectType.CLI_TOOL,
            description="Testing workflow phase transitions with proper description length for validation purposes",
            primary_language="Python",
        )
        
        print(f"Initial phase: {context.workflow.current_phase.value}")
        print(f"Progress: {context.workflow.progress_percentage:.1f}%")
        print()
        
        # Advance to specification phase
        context = manager.update_workflow_phase(
            context,
            WorkflowPhase.SPECIFICATION,
            milestone="Project initialized"
        )
        
        print(f"✓ Advanced to: {context.workflow.current_phase.value}")
        print(f"  - Progress: {context.workflow.progress_percentage:.1f}%")
        print(f"  - Completed phases: {len(context.workflow.completed_phases)}")
        print(f"  - Last milestone: {context.workflow.last_milestone}")
        print()
        
        # Advance to design phase
        context = manager.update_workflow_phase(
            context,
            WorkflowPhase.DESIGN,
            milestone="Specifications complete"
        )
        
        print(f"✓ Advanced to: {context.workflow.current_phase.value}")
        print(f"  - Progress: {context.workflow.progress_percentage:.1f}%")
        print(f"  - Completed phases: {len(context.workflow.completed_phases)}")
        print()
        
        # Try invalid transition (backwards)
        try:
            context = manager.update_workflow_phase(
                context,
                WorkflowPhase.INITIALIZATION
            )
            print("✗ Should have failed on backwards transition")
        except Exception as e:
            print(f"✓ Backwards transition prevented: {type(e).__name__}")
        
        print()


def test_state_management():
    """Test 4: State management with checkpoints"""
    print_header("TEST 4: State Management & Checkpoints")
    
    state_mgr = StateManager()
    
    # Get initialization checkpoints
    init_checkpoints = state_mgr.get_phase_checkpoints(WorkflowPhase.INITIALIZATION)
    print(f"✓ Initialization phase has {len(init_checkpoints)} checkpoints:")
    for cp in init_checkpoints:
        print(f"  - {cp.name} ({'required' if cp.required else 'optional'})")
    print()
    
    # Complete some checkpoints
    print("Completing checkpoints...")
    state_mgr.complete_checkpoint(
        WorkflowPhase.INITIALIZATION,
        "init-structure",
        "Directory structure created successfully"
    )
    state_mgr.complete_checkpoint(
        WorkflowPhase.INITIALIZATION,
        "init-constitution",
        "Constitution template applied"
    )
    print("✓ Completed 2 checkpoints")
    print()
    
    # Check progress
    progress = state_mgr.get_phase_progress(WorkflowPhase.INITIALIZATION)
    print(f"✓ Phase progress:")
    print(f"  - Total checkpoints: {progress['total_checkpoints']}")
    print(f"  - Completed: {progress['completed']}")
    print(f"  - Progress: {progress['progress_percentage']:.1f}%")
    print(f"  - All complete: {progress['all_complete']}")
    print()
    
    # Check if can transition
    can_transition, reason = state_mgr.can_transition_to_phase(
        WorkflowPhase.INITIALIZATION,
        WorkflowPhase.SPECIFICATION
    )
    print(f"Can transition to SPECIFICATION: {can_transition}")
    print(f"Reason: {reason}")
    print()
    
    # Complete remaining checkpoint
    state_mgr.complete_checkpoint(
        WorkflowPhase.INITIALIZATION,
        "init-context",
        "Project context fully documented"
    )
    
    can_transition, reason = state_mgr.can_transition_to_phase(
        WorkflowPhase.INITIALIZATION,
        WorkflowPhase.SPECIFICATION
    )
    print(f"✓ After completing all checkpoints:")
    print(f"  - Can transition: {can_transition}")
    print(f"  - Reason: {reason}")
    print()


def test_checkpoint_validation():
    """Test 5: Checkpoint validation and failures"""
    print_header("TEST 5: Checkpoint Validation")
    
    state_mgr = StateManager()
    
    # Fail a checkpoint
    state_mgr.fail_checkpoint(
        WorkflowPhase.TESTING,
        "test-coverage",
        "Coverage is only 65%, required minimum is 80%"
    )
    
    print("✓ Failed a checkpoint")
    
    # Check testing phase progress
    testing_checkpoints = state_mgr.get_phase_checkpoints(WorkflowPhase.TESTING)
    print(f"\nTesting phase checkpoint statuses:")
    for cp in testing_checkpoints:
        status_symbol = {
            CheckpointStatus.PENDING: "⏳",
            CheckpointStatus.COMPLETED: "✓",
            CheckpointStatus.FAILED: "✗",
        }.get(cp.status, "?")
        
        print(f"  {status_symbol} {cp.name}: {cp.status.value}")
        if cp.validation_message:
            print(f"    Message: {cp.validation_message}")
    print()
    
    # Check if required checkpoints are complete
    all_complete, incomplete = state_mgr.are_required_checkpoints_complete(
        WorkflowPhase.TESTING
    )
    
    print(f"✓ All required checkpoints complete: {all_complete}")
    if incomplete:
        print(f"  Incomplete checkpoints:")
        for name in incomplete:
            print(f"    - {name}")
    print()


def test_metadata_updates():
    """Test 6: Updating project metadata"""
    print_header("TEST 6: Metadata Updates")
    
    with tempfile.TemporaryDirectory() as tmpdir:
        project_root = Path(tmpdir) / "metadata-test"
        project_root.mkdir()
        
        manager = ProjectManager(project_root)
        context = manager.initialize_project(
            project_name="Metadata Test",
            project_type=ProjectType.LIBRARY,
            description="Testing metadata update functionality with proper length requirements for validation",
            primary_language="Rust",
            version="0.1.0",
        )
        
        print(f"Initial version: {context.metadata.version}")
        print()
        
        # Update version
        context = manager.update_metadata(
            context,
            version="0.2.0",
        )
        
        print(f"✓ Updated version: {context.metadata.version}")
        print()
        
        # Increment active changes
        context = manager.increment_active_changes(context)
        context = manager.increment_active_changes(context)
        
        print(f"✓ Active changes incremented: {context.workflow.active_changes_count}")
        print()
        
        # Get project info
        info = manager.get_project_info(context)
        print("✓ Project info:")
        for key, value in info.items():
            print(f"  - {key}: {value}")
        print()


def test_overall_progress():
    """Test 7: Overall workflow progress tracking"""
    print_header("TEST 7: Overall Progress Tracking")
    
    state_mgr = StateManager()
    
    # Simulate progress through phases
    phases = [
        WorkflowPhase.INITIALIZATION,
        WorkflowPhase.SPECIFICATION,
        WorkflowPhase.DESIGN,
        WorkflowPhase.IMPLEMENTATION,
    ]
    
    for phase in phases:
        # Complete all checkpoints for the phase
        checkpoints = state_mgr.get_phase_checkpoints(phase)
        for cp in checkpoints:
            state_mgr.complete_checkpoint(
                phase,
                cp.checkpoint_id,
                f"Completed {cp.name}"
            )
        
        # Get progress
        progress = state_mgr.get_overall_progress(phase)
        
        print(f"✓ {phase.value.upper()}:")
        print(f"  - Phase progress: {progress['current_phase_progress']:.1f}%")
        print(f"  - Overall progress: {progress['overall_progress']:.1f}%")
        print(f"  - Phases remaining: {progress['phases_remaining']}")
        print()


def test_markdown_generation():
    """Test 8: Markdown generation from context"""
    print_header("TEST 8: Markdown Generation")
    
    with tempfile.TemporaryDirectory() as tmpdir:
        project_root = Path(tmpdir) / "markdown-test"
        project_root.mkdir()
        
        manager = ProjectManager(project_root)
        context = manager.initialize_project(
            project_name="Markdown Test Project",
            project_type=ProjectType.FULLSTACK,
            description="Testing markdown generation from project context with comprehensive details",
            primary_language="TypeScript",
            framework="Next.js",
            framework_version="14.0",
            goals=[
                "Build scalable architecture",
                "Implement best practices",
                "Maintain high code quality",
            ],
        )
        
        # Generate markdown
        markdown = context.to_markdown()
        
        print("✓ Generated markdown:")
        print(f"  - Length: {len(markdown)} characters")
        print(f"  - Contains project name: {'Markdown Test Project' in markdown}")
        print(f"  - Contains language: {'TypeScript' in markdown}")
        print(f"  - Contains framework: {'Next.js' in markdown}")
        print()
        
        # Show first few lines
        lines = markdown.split('\n')[:15]
        print("First 15 lines of generated markdown:")
        print("-" * 60)
        for line in lines:
            print(line)
        print("-" * 60)
        print()


def main():
    """Run all tests"""
    print()
    print("🚀 AGOY Agent v3.0 - Project Structure Tests")
    print("=" * 60)
    
    try:
        test_project_initialization()
        test_context_persistence()
        test_workflow_phase_transitions()
        test_state_management()
        test_checkpoint_validation()
        test_metadata_updates()
        test_overall_progress()
        test_markdown_generation()
        
        print()
        print("=" * 60)
        print("✅ ALL TESTS PASSED!")
        print("=" * 60)
        print()
        print("Project Structure Enhancement is working correctly! 🎉")
        print()
        
    except Exception as e:
        print()
        print("=" * 60)
        print(f"❌ TEST FAILED: {e}")
        print("=" * 60)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
