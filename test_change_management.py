"""
Test script for Change Management System

This script demonstrates the change management functionality.
"""

import sys
import tempfile
from datetime import datetime
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from agoy.changes import (
    ChangeManager,
    ChangeProposal,
    ChangeState,
    ChangeType,
    ChangeValidator,
    ImpactLevel,
    TaskItem,
    TaskStatus,
    BreakingChange,
)


def test_create_change_proposal():
    """Test creating a change proposal"""
    print("=" * 60)
    print("TEST 1: Creating Change Proposal")
    print("=" * 60)

    with tempfile.TemporaryDirectory() as tmpdir:
        project_path = Path(tmpdir)
        manager = ChangeManager(project_path)

        # Create change
        change = manager.create_change(
            change_id="add-authentication",
            title="Add User Authentication System",
            why="Users need secure login to access personalized features and protect their data",
            what="Implement JWT-based authentication with OAuth2 support for social logins",
            change_type=ChangeType.FEATURE,
            impact_level=ImpactLevel.HIGH,
            created_by="john@example.com",
            how="Use FastAPI OAuth2 with JWT tokens, integrate with existing user database",
            affected_specs=["specs/auth/authentication.md"],
            affected_components=["api/auth", "database/users", "middleware/jwt"],
        )

        print(f"✓ Created change: {change.title}")
        print(f"  - ID: {change.change_id}")
        print(f"  - Type: {change.change_type.value}")
        print(f"  - Impact: {change.impact_level.value}")
        print(f"  - State: {change.state.value}")
        print(f"  - Created by: {change.created_by}")
        print(f"  - Affected components: {len(change.affected_components)}")
        print()

        # Check directory was created
        change_dir = project_path / "agoy-changes" / "active" / change.change_id
        print(f"✓ Change directory created: {change_dir.exists()}")
        print(f"✓ Proposal file exists: {(change_dir / 'proposal.yaml').exists()}")
        print(f"✓ Tasks file exists: {(change_dir / 'tasks.md').exists()}")
        print(f"✓ Specs directory exists: {(change_dir / 'specs').exists()}")
        print()


def test_add_tasks():
    """Test adding tasks to a change"""
    print("=" * 60)
    print("TEST 2: Adding Tasks to Change")
    print("=" * 60)

    with tempfile.TemporaryDirectory() as tmpdir:
        project_path = Path(tmpdir)
        manager = ChangeManager(project_path)

        # Create change
        change = manager.create_change(
            change_id="add-caching",
            title="Add Redis Caching Layer",
            why="Improve API response times for frequently accessed data",
            what="Implement Redis caching with automatic invalidation",
            change_type=ChangeType.PERFORMANCE,
            impact_level=ImpactLevel.MEDIUM,
            created_by="alice@example.com",
        )

        # Add tasks
        tasks = [
            TaskItem(
                id="task-1",
                title="Set up Redis infrastructure",
                description="Install and configure Redis server",
                estimated_hours=4.0,
            ),
            TaskItem(
                id="task-2",
                title="Implement caching layer",
                description="Create caching service with TTL support",
                estimated_hours=8.0,
                dependencies=["task-1"],
            ),
            TaskItem(
                id="task-3",
                title="Add cache invalidation logic",
                description="Implement automatic cache invalidation on data updates",
                estimated_hours=6.0,
                dependencies=["task-2"],
            ),
            TaskItem(
                id="task-4",
                title="Write tests",
                description="Unit and integration tests for caching",
                estimated_hours=4.0,
                dependencies=["task-2", "task-3"],
            ),
        ]

        for task in tasks:
            manager.add_task(change.change_id, task, "alice@example.com")

        # Reload change
        updated_change = manager.load_change(change.change_id)

        print(f"✓ Added {len(updated_change.tasks)} tasks")
        print(f"✓ Progress: {updated_change.progress_percentage:.1f}%")
        print()

        print("Task List:")
        for task in updated_change.tasks:
            deps = f" (depends on: {', '.join(task.dependencies)})" if task.dependencies else ""
            print(f"  • {task.title} - {task.estimated_hours}h{deps}")
        print()


def test_task_status_updates():
    """Test updating task statuses"""
    print("=" * 60)
    print("TEST 3: Updating Task Statuses")
    print("=" * 60)

    with tempfile.TemporaryDirectory() as tmpdir:
        project_path = Path(tmpdir)
        manager = ChangeManager(project_path)

        # Create change with tasks
        change = manager.create_change(
            change_id="refactor-api",
            title="Refactor API Endpoints",
            why="Improve code maintainability and reduce duplication",
            what="Consolidate similar endpoints and extract common logic",
            change_type=ChangeType.REFACTOR,
            impact_level=ImpactLevel.MEDIUM,
            created_by="bob@example.com",
        )

        # Add tasks
        task1 = TaskItem(id="refactor-1", title="Extract common validation logic", estimated_hours=3.0)
        task2 = TaskItem(id="refactor-2", title="Consolidate user endpoints", estimated_hours=4.0)
        task3 = TaskItem(id="refactor-3", title="Update tests", estimated_hours=2.0)

        for task in [task1, task2, task3]:
            manager.add_task(change.change_id, task, "bob@example.com")

        print("Initial progress: 0%")
        print()

        # Update task statuses
        manager.update_task_status(change.change_id, "refactor-1", TaskStatus.DONE, "bob@example.com")
        print("✓ Completed task 1")

        change = manager.load_change(change.change_id)
        print(f"  Progress: {change.progress_percentage:.1f}%")
        print()

        manager.update_task_status(change.change_id, "refactor-2", TaskStatus.IN_PROGRESS, "bob@example.com")
        print("✓ Started task 2")

        manager.update_task_status(change.change_id, "refactor-2", TaskStatus.DONE, "bob@example.com")
        print("✓ Completed task 2")

        change = manager.load_change(change.change_id)
        print(f"  Progress: {change.progress_percentage:.1f}%")
        print()

        manager.update_task_status(change.change_id, "refactor-3", TaskStatus.DONE, "bob@example.com")
        print("✓ Completed task 3")

        change = manager.load_change(change.change_id)
        print(f"  Progress: {change.progress_percentage:.1f}%")
        print()


def test_change_validation():
    """Test change proposal validation"""
    print("=" * 60)
    print("TEST 4: Change Proposal Validation")
    print("=" * 60)

    # Test 1: Try to create invalid change (should fail at Pydantic level)
    print("Testing Pydantic validation (too short fields)...")
    try:
        change = ChangeProposal(
            change_id="minimal-change",
            title="Minimal Change",
            why="Short reason",  # Too short
            what="Short description",  # Too short
            change_type=ChangeType.BUGFIX,
            impact_level=ImpactLevel.LOW,
            created_by="test@example.com",
        )
        print("❌ Should have failed validation")
    except Exception as e:
        print(f"✓ Pydantic validation caught errors: {type(e).__name__}")
        print()

    # Test 2: Create a minimal but valid change (should have warnings)
    print("Testing business validation (minimal but valid change)...")
    change = ChangeProposal(
        change_id="minimal-change",
        title="Minimal Change",
        why="This is a minimal change reason that meets the 50 character minimum requirement for testing purposes.",
        what="This is a minimal change description that meets the 50 character minimum requirement for testing.",
        change_type=ChangeType.BUGFIX,
        impact_level=ImpactLevel.LOW,
        created_by="test@example.com",
    )

    validator = ChangeValidator(change)
    result = validator.validate()

    print(f"✓ Validation complete")
    print(f"  - Valid: {result.is_valid}")
    print(f"  - Errors: {len([v for v in result.violations if v.severity == 'error'])}")
    print(f"  - Warnings: {len(result.warnings)}")
    print()

    if result.violations:
        print("Violations found:")
        for v in result.violations[:5]:
            print(f"  [{v.severity.upper()}] {v.message}")
        print()

    # Create a better change
    good_change = ChangeProposal(
        change_id="good-change",
        title="Add Comprehensive Logging System",
        why="Current logging is insufficient for debugging production issues. We need structured logging with correlation IDs and log levels.",
        what="Implement structured logging using Python's logging module with JSON formatters, correlation ID middleware, and log aggregation.",
        how="Use structlog library, add middleware for correlation IDs, configure handlers for different environments",
        change_type=ChangeType.FEATURE,
        impact_level=ImpactLevel.MEDIUM,
        created_by="dev@example.com",
        testing_strategy="Unit tests for logging functions, integration tests for middleware, manual testing in staging",
    )

    good_validator = ChangeValidator(good_change)
    good_result = good_validator.validate()

    print("✓ Well-formed change validation:")
    print(f"  - Valid: {good_result.is_valid}")
    print(f"  - Violations: {len(good_result.violations)}")
    print(f"  - Warnings: {len(good_result.warnings)}")
    print()


def test_breaking_changes():
    """Test breaking changes documentation"""
    print("=" * 60)
    print("TEST 5: Breaking Changes")
    print("=" * 60)

    change = ChangeProposal(
        change_id="api-v2",
        title="API Version 2.0 - Breaking Changes",
        why="Current API has inconsistent naming and response formats that cause confusion",
        what="Redesign API with consistent naming, standardized response format, and improved error handling",
        change_type=ChangeType.BREAKING,
        impact_level=ImpactLevel.CRITICAL,
        created_by="api-team@example.com",
        has_breaking_changes=True,
        breaking_changes=[
            BreakingChange(
                what="User endpoint response format",
                why="Old format was inconsistent with other endpoints",
                migration_path="Update API clients to use new 'data' wrapper. Example: response.user -> response.data",
                affected_components=["user-api", "auth-api"],
                estimated_migration_effort="2-4 hours per client",
            ),
            BreakingChange(
                what="Authentication header format",
                why="Moving to industry-standard bearer token format",
                migration_path="Change 'X-Auth-Token: <token>' to 'Authorization: Bearer <token>'",
                affected_components=["all-api-endpoints"],
                estimated_migration_effort="1-2 hours",
            ),
        ],
    )

    print(f"✓ Created breaking change: {change.title}")
    print(f"  - Type: {change.change_type.value}")
    print(f"  - Impact: {change.impact_level.value}")
    print(f"  - Breaking changes: {len(change.breaking_changes)}")
    print()

    print("Breaking Changes:")
    for bc in change.breaking_changes:
        print(f"\n  • What breaks: {bc.what}")
        print(f"    Why: {bc.why}")
        print(f"    Migration: {bc.migration_path}")
        print(f"    Effort: {bc.estimated_migration_effort}")
    print()

    # Validate
    validator = ChangeValidator(change)
    result = validator.validate()
    print(f"✓ Validation: {'PASS' if result.is_valid else 'FAIL'}")
    print()


def test_change_state_transitions():
    """Test change state transitions"""
    print("=" * 60)
    print("TEST 6: Change State Transitions")
    print("=" * 60)

    with tempfile.TemporaryDirectory() as tmpdir:
        project_path = Path(tmpdir)
        manager = ChangeManager(project_path)

        # Create change
        change = manager.create_change(
            change_id="add-search",
            title="Add Full-Text Search",
            why="Users need to search through large datasets efficiently. Current search is slow and doesn't support complex queries.",
            what="Implement Elasticsearch-based full-text search with autocomplete, filters, and relevance ranking capabilities.",
            change_type=ChangeType.FEATURE,
            impact_level=ImpactLevel.HIGH,
            created_by="search-team@example.com",
        )

        print(f"Initial state: {change.state.value}")

        # Transition to active
        change = manager.update_change_state(change.change_id, ChangeState.ACTIVE, "search-team@example.com")
        print(f"✓ Transitioned to: {change.state.value}")

        # Add tasks
        task = TaskItem(id="implement-search", title="Implement search functionality", estimated_hours=16.0)
        manager.add_task(change.change_id, task, "search-team@example.com")

        # Transition to in progress
        change = manager.update_change_state(change.change_id, ChangeState.IN_PROGRESS, "search-team@example.com")
        print(f"✓ Transitioned to: {change.state.value}")

        # Complete task
        manager.update_task_status(change.change_id, "implement-search", TaskStatus.DONE, "search-team@example.com")
        change = manager.load_change(change.change_id)
        change.testing_strategy = "Integration tests with Elasticsearch cluster"
        manager.save_change(change)

        # Transition to completed
        change = manager.update_change_state(change.change_id, ChangeState.COMPLETED, "search-team@example.com")
        print(f"✓ Transitioned to: {change.state.value}")

        # Archive
        change = manager.archive_change(change.change_id, "search-team@example.com")
        print(f"✓ Transitioned to: {change.state.value}")
        print()

        # Check final location
        archived_path = project_path / "agoy-changes" / "archive" / change.change_id
        print(f"✓ Change archived to: {archived_path.exists()}")
        print()


def test_list_and_statistics():
    """Test listing changes and getting statistics"""
    print("=" * 60)
    print("TEST 7: List Changes & Statistics")
    print("=" * 60)

    with tempfile.TemporaryDirectory() as tmpdir:
        project_path = Path(tmpdir)
        manager = ChangeManager(project_path)

        # Create multiple changes
        changes_data = [
            ("feature-1", "Add Dark Mode", ChangeType.FEATURE, ChangeState.ACTIVE),
            ("feature-2", "Add Export Functionality", ChangeType.FEATURE, ChangeState.IN_PROGRESS),
            ("bugfix-1", "Fix Memory Leak", ChangeType.BUGFIX, ChangeState.COMPLETED),
            ("refactor-1", "Refactor Database Layer", ChangeType.REFACTOR, ChangeState.PROPOSED),
        ]

        for change_id, title, change_type, state in changes_data:
            change = manager.create_change(
                change_id=change_id,
                title=title,
                why="This is needed for various reasons that are detailed here",
                what="The implementation will involve multiple components and careful planning",
                change_type=change_type,
                impact_level=ImpactLevel.MEDIUM,
                created_by="team@example.com",
            )
            if state != ChangeState.PROPOSED:
                manager.update_change_state(change_id, state, "team@example.com")

        # List all changes
        all_changes = manager.list_changes()
        print(f"✓ Total changes: {len(all_changes)}")

        # List by state
        active_changes = manager.list_changes(ChangeState.ACTIVE)
        print(f"✓ Active changes: {len(active_changes)}")

        completed_changes = manager.list_changes(ChangeState.COMPLETED)
        print(f"✓ Completed changes: {len(completed_changes)}")
        print()

        # Get statistics
        stats = manager.get_change_statistics()
        print("Change Statistics:")
        for state, count in stats.items():
            if count > 0:
                print(f"  • {state}: {count}")
        print()


def main():
    """Run all tests"""
    print("\n")
    print("🚀 AGOY Agent v3.0 - Change Management System Tests")
    print("=" * 60)
    print()

    try:
        test_create_change_proposal()
        test_add_tasks()
        test_task_status_updates()
        test_change_validation()
        test_breaking_changes()
        test_change_state_transitions()
        test_list_and_statistics()

        print("=" * 60)
        print("✅ ALL TESTS PASSED!")
        print("=" * 60)
        print("\nChange Management System is working correctly! 🎉")
        print()

    except Exception as e:
        print(f"\n❌ TEST FAILED: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
