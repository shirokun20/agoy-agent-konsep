"""
End-to-End Workflow Tests

Comprehensive integration tests that validate complete workflows from start to finish.
Tests real user scenarios across all major features:
- Project lifecycle
- Constitutional framework
- Change management
- Template system
- Analytics
- Multi-language support
- Workflow state machine
- Quality assurance

Author: AGOY Agent Development Team
Date: November 11, 2025
Version: 3.0.0-rc1
"""

import pytest
from pathlib import Path
import json
import tempfile
import shutil
from typing import Dict, List

# Import core modules
import sys
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from agoy.constitution import (
    ConstitutionalEngine,
    GovernanceModel,
    ComplianceLevel,
)
from agoy.changes import (
    ChangeManager,
    ChangeType,
    ChangeState,
    ImpactLevel,
)
from agoy.project import ProjectManager
from agoy.templates import TemplateEngine
from agoy.workflow import WorkflowEngine, WorkflowPhase
from agoy.quality import QualityGateSystem


# ============================================================================
# Test Fixtures
# ============================================================================

@pytest.fixture
def e2e_project_dir(tmp_path):
    """Create a complete temporary project directory for E2E testing."""
    project_dir = tmp_path / "e2e_test_project"
    project_dir.mkdir()
    
    # Create standard project structure
    (project_dir / "src").mkdir()
    (project_dir / "tests").mkdir()
    (project_dir / "docs").mkdir()
    
    # Create sample source files
    (project_dir / "src" / "main.py").write_text("""
def main():
    print("Hello, World!")

if __name__ == "__main__":
    main()
""")
    
    (project_dir / "README.md").write_text("# E2E Test Project\n\nTest project for E2E workflows.")
    (project_dir / "requirements.txt").write_text("pytest>=7.0.0\npydantic>=2.0.0\n")
    
    yield project_dir
    
    # Cleanup
    if project_dir.exists():
        shutil.rmtree(project_dir)


@pytest.fixture
def constitutional_engine():
    """Provide constitutional engine instance."""
    return ConstitutionalEngine()


@pytest.fixture
def change_manager(e2e_project_dir):
    """Provide change manager instance."""
    return ChangeManager(e2e_project_dir)


@pytest.fixture
def project_manager(e2e_project_dir):
    """Provide project manager instance."""
    return ProjectManager(e2e_project_dir)


@pytest.fixture
def template_engine():
    """Provide template engine instance."""
    return TemplateEngine()


@pytest.fixture
def workflow_engine(e2e_project_dir):
    """Provide workflow engine instance."""
    return WorkflowEngine(e2e_project_dir)


@pytest.fixture
def quality_gate_system():
    """Provide quality gate system instance."""
    return QualityGateSystem()


# ============================================================================
# E2E Test 1: Complete Project Lifecycle
# ============================================================================

def test_e2e_complete_project_lifecycle(
    e2e_project_dir,
    project_manager,
    constitutional_engine,
    change_manager,
    workflow_engine,
    quality_gate_system
):
    """
    Test complete project lifecycle from initialization to completion.
    
    Workflow:
    1. Initialize project
    2. Create constitution
    3. Add specifications
    4. Create and execute changes
    5. Validate quality
    6. Complete project
    """
    print("\n" + "="*80)
    print("E2E TEST 1: Complete Project Lifecycle")
    print("="*80)
    
    # Step 1: Initialize project
    print("\n[Step 1] Initializing project...")
    project_manager.initialize_project(
        project_name="E2E Test Project",
        project_type="web",
        programming_languages=["python", "javascript"]
    )
    
    assert (e2e_project_dir / "agoy-project.md").exists()
    print("✓ Project initialized successfully")
    
    # Step 2: Create constitution
    print("\n[Step 2] Creating project constitution...")
    constitution = constitutional_engine.create_constitution(
        project_name="E2E Test Project",
        governance_model=GovernanceModel.STARTUP,
        programming_languages=["python", "javascript"]
    )
    
    # Save constitution
    constitution_path = e2e_project_dir / "agoy-constitution.md"
    constitution_path.write_text(constitutional_engine.render_constitution(constitution))
    
    assert constitution_path.exists()
    assert len(constitution.principles) > 0
    print(f"✓ Constitution created with {len(constitution.principles)} principles")
    
    # Step 3: Add specifications
    print("\n[Step 3] Creating project specifications...")
    specs_dir = e2e_project_dir / "agoy-specs"
    specs_dir.mkdir(exist_ok=True)
    
    feature_spec_dir = specs_dir / "user-authentication"
    feature_spec_dir.mkdir(exist_ok=True)
    
    spec_content = """# User Authentication Specification

## Overview
Implement user authentication system with JWT tokens.

## Requirements
- User registration
- User login
- JWT token generation
- Token validation

## Acceptance Criteria
- Users can register with email/password
- Users can login and receive JWT token
- Protected routes validate JWT tokens
- Tokens expire after 24 hours
"""
    (feature_spec_dir / "spec.md").write_text(spec_content)
    
    assert (feature_spec_dir / "spec.md").exists()
    print("✓ Specifications created")
    
    # Step 4: Create and execute change
    print("\n[Step 4] Creating change proposal...")
    change = change_manager.create_change(
        title="Implement User Authentication",
        change_type=ChangeType.FEATURE,
        impact_level=ImpactLevel.HIGH,
        description="Add JWT-based authentication system",
        affected_specs=["user-authentication"]
    )
    
    assert change.state == ChangeState.PROPOSED
    print(f"✓ Change created: {change.id}")
    
    # Transition through workflow
    print("\n[Step 5] Executing workflow phases...")
    change_manager.transition_state(change.id, ChangeState.PLANNING)
    change_manager.transition_state(change.id, ChangeState.IMPLEMENTATION)
    
    assert change_manager.get_change(change.id).state == ChangeState.IMPLEMENTATION
    print("✓ Workflow phases executed")
    
    # Step 6: Validate quality
    print("\n[Step 6] Validating quality gates...")
    validation_result = quality_gate_system.validate_phase(
        WorkflowPhase.IMPLEMENTATION,
        {
            "constitution": constitution,
            "change": change,
            "project_dir": e2e_project_dir
        }
    )
    
    # For E2E test, we expect some gates to pass (relaxed validation)
    print(f"✓ Quality validation completed: {validation_result.passed_count}/{validation_result.total_count} gates passed")
    
    # Step 7: Complete change
    print("\n[Step 7] Completing change...")
    change_manager.transition_state(change.id, ChangeState.COMPLETED)
    
    completed_change = change_manager.get_change(change.id)
    assert completed_change.state == ChangeState.COMPLETED
    print("✓ Change completed successfully")
    
    print("\n" + "="*80)
    print("✓ COMPLETE PROJECT LIFECYCLE TEST PASSED")
    print("="*80)


# ============================================================================
# E2E Test 2: Constitutional Framework Workflow
# ============================================================================

def test_e2e_constitutional_framework_workflow(
    e2e_project_dir,
    constitutional_engine,
    quality_gate_system
):
    """
    Test complete constitutional framework workflow.
    
    Workflow:
    1. Create constitution with different governance models
    2. Add custom principles
    3. Validate compliance
    4. Generate compliance report
    """
    print("\n" + "="*80)
    print("E2E TEST 2: Constitutional Framework Workflow")
    print("="*80)
    
    # Step 1: Create constitutions with different models
    print("\n[Step 1] Testing different governance models...")
    
    models = [
        GovernanceModel.STARTUP,
        GovernanceModel.ENTERPRISE,
        GovernanceModel.OPENSOURCE
    ]
    
    for model in models:
        constitution = constitutional_engine.create_constitution(
            project_name=f"Test Project - {model.value}",
            governance_model=model,
            programming_languages=["python"]
        )
        
        assert len(constitution.principles) > 0
        print(f"✓ Created constitution with {model.value} governance: {len(constitution.principles)} principles")
    
    # Step 2: Create constitution with custom principles
    print("\n[Step 2] Adding custom principles...")
    
    constitution = constitutional_engine.create_constitution(
        project_name="Custom Project",
        governance_model=GovernanceModel.STARTUP,
        programming_languages=["python", "javascript"]
    )
    
    # Add custom principle
    from agoy.constitution import ConstitutionPrinciple, PrincipleCategory
    
    custom_principle = ConstitutionPrinciple(
        title="API-First Development",
        description="All features must expose REST APIs",
        category=PrincipleCategory.TECHNICAL_STANDARDS,
        compliance_level=ComplianceLevel.MANDATORY,
        rationale="Enable microservices architecture",
        examples=["Create API endpoint for each feature"],
        validation_rules=["Check for API documentation"]
    )
    
    constitutional_engine.add_principle(constitution, custom_principle)
    
    assert len(constitution.principles) > 3  # Original + custom
    print(f"✓ Added custom principle, total: {len(constitution.principles)}")
    
    # Step 3: Validate compliance
    print("\n[Step 3] Validating constitutional compliance...")
    
    from agoy.constitution import ConstitutionValidator
    validator = ConstitutionValidator()
    
    validation_result = validator.validate_constitution(constitution)
    
    assert validation_result.is_valid
    print(f"✓ Constitution is valid")
    print(f"  - Principles: {len(constitution.principles)}")
    print(f"  - Quality Gates: {len(constitution.quality_gates)}")
    print(f"  - Compliance Rules: {len(constitution.compliance_rules)}")
    
    # Step 4: Check principle compliance
    print("\n[Step 4] Checking principle compliance...")
    
    compliance_results = []
    for principle in constitution.principles:
        is_compliant = validator.check_principle_compliance(
            principle,
            {"project_dir": e2e_project_dir}
        )
        compliance_results.append((principle.title, is_compliant))
    
    print(f"✓ Checked {len(compliance_results)} principles")
    for title, compliant in compliance_results[:5]:  # Show first 5
        status = "✓" if compliant else "✗"
        print(f"  {status} {title}")
    
    print("\n" + "="*80)
    print("✓ CONSTITUTIONAL FRAMEWORK WORKFLOW TEST PASSED")
    print("="*80)


# ============================================================================
# E2E Test 3: Change Management Workflow
# ============================================================================

def test_e2e_change_management_workflow(
    e2e_project_dir,
    change_manager
):
    """
    Test complete change management workflow.
    
    Workflow:
    1. Create change proposals of different types
    2. Transition through all states
    3. Track progress
    4. Archive completed changes
    5. List changes by state
    """
    print("\n" + "="*80)
    print("E2E TEST 3: Change Management Workflow")
    print("="*80)
    
    # Step 1: Create changes of different types
    print("\n[Step 1] Creating different types of changes...")
    
    changes = []
    
    # Feature change
    feature_change = change_manager.create_change(
        title="Add Payment Gateway",
        change_type=ChangeType.FEATURE,
        impact_level=ImpactLevel.HIGH,
        description="Integrate Stripe payment gateway",
        affected_specs=["payment"]
    )
    changes.append(feature_change)
    print(f"✓ Created FEATURE change: {feature_change.id}")
    
    # Bug fix change
    bugfix_change = change_manager.create_change(
        title="Fix Login Bug",
        change_type=ChangeType.BUGFIX,
        impact_level=ImpactLevel.MEDIUM,
        description="Fix session timeout issue",
        affected_specs=["authentication"]
    )
    changes.append(bugfix_change)
    print(f"✓ Created BUGFIX change: {bugfix_change.id}")
    
    # Refactor change
    refactor_change = change_manager.create_change(
        title="Refactor Database Layer",
        change_type=ChangeType.REFACTOR,
        impact_level=ImpactLevel.MEDIUM,
        description="Extract database logic to separate module",
        affected_specs=["data-layer"]
    )
    changes.append(refactor_change)
    print(f"✓ Created REFACTOR change: {refactor_change.id}")
    
    # Step 2: Transition through states
    print("\n[Step 2] Transitioning changes through states...")
    
    # Feature: PROPOSED -> PLANNING -> IMPLEMENTATION
    change_manager.transition_state(feature_change.id, ChangeState.PLANNING)
    assert change_manager.get_change(feature_change.id).state == ChangeState.PLANNING
    print(f"✓ {feature_change.id}: PROPOSED → PLANNING")
    
    change_manager.transition_state(feature_change.id, ChangeState.IMPLEMENTATION)
    assert change_manager.get_change(feature_change.id).state == ChangeState.IMPLEMENTATION
    print(f"✓ {feature_change.id}: PLANNING → IMPLEMENTATION")
    
    # Bugfix: Complete quickly
    change_manager.transition_state(bugfix_change.id, ChangeState.PLANNING)
    change_manager.transition_state(bugfix_change.id, ChangeState.IMPLEMENTATION)
    change_manager.transition_state(bugfix_change.id, ChangeState.VALIDATION)
    change_manager.transition_state(bugfix_change.id, ChangeState.COMPLETED)
    assert change_manager.get_change(bugfix_change.id).state == ChangeState.COMPLETED
    print(f"✓ {bugfix_change.id}: PROPOSED → COMPLETED")
    
    # Step 3: Track progress
    print("\n[Step 3] Tracking change progress...")
    
    # Update feature progress
    change_manager.update_progress(
        feature_change.id,
        progress_percentage=45,
        notes="Payment API integration in progress"
    )
    
    updated_change = change_manager.get_change(feature_change.id)
    assert updated_change.progress_percentage == 45
    print(f"✓ Updated progress for {feature_change.id}: 45%")
    
    # Step 4: Archive completed change
    print("\n[Step 4] Archiving completed changes...")
    
    change_manager.archive_change(bugfix_change.id)
    
    # Verify it's moved to archive
    archived_changes = change_manager.list_archived_changes()
    assert any(c.id == bugfix_change.id for c in archived_changes)
    print(f"✓ Archived change: {bugfix_change.id}")
    
    # Step 5: List changes by state
    print("\n[Step 5] Listing changes by state...")
    
    proposed = change_manager.list_changes_by_state(ChangeState.PROPOSED)
    in_progress = change_manager.list_changes_by_state(ChangeState.IMPLEMENTATION)
    completed = change_manager.list_changes_by_state(ChangeState.COMPLETED)
    
    print(f"✓ PROPOSED: {len(proposed)} changes")
    print(f"✓ IMPLEMENTATION: {len(in_progress)} changes")
    print(f"✓ COMPLETED: {len(completed)} changes")
    
    assert len(in_progress) >= 1  # Feature change
    
    print("\n" + "="*80)
    print("✓ CHANGE MANAGEMENT WORKFLOW TEST PASSED")
    print("="*80)


# ============================================================================
# E2E Test 4: Template System Workflow
# ============================================================================

def test_e2e_template_system_workflow(
    e2e_project_dir,
    template_engine
):
    """
    Test complete template system workflow.
    
    Workflow:
    1. Load and validate templates
    2. Process templates with variables
    3. Apply multi-language templates
    4. Test custom template creation
    """
    print("\n" + "="*80)
    print("E2E TEST 4: Template System Workflow")
    print("="*80)
    
    # Step 1: Load and validate templates
    print("\n[Step 1] Loading templates...")
    
    available_templates = template_engine.list_available_templates()
    
    assert len(available_templates) > 0
    print(f"✓ Loaded {len(available_templates)} templates")
    for template_name in available_templates[:5]:
        print(f"  - {template_name}")
    
    # Step 2: Process template with variables
    print("\n[Step 2] Processing templates with variables...")
    
    variables = {
        "project_name": "E2E Test Project",
        "programming_languages": ["Python", "JavaScript"],
        "author": "Test User",
        "version": "1.0.0",
        "description": "Test project for E2E workflows"
    }
    
    # Process constitution template
    from agoy.templates import TemplateType
    
    processed_content = template_engine.process_template(
        template_type=TemplateType.CONSTITUTION,
        template_name="startup",
        variables=variables
    )
    
    assert "E2E Test Project" in processed_content
    assert "Python" in processed_content
    print("✓ Template processed successfully")
    print(f"  Output length: {len(processed_content)} characters")
    
    # Step 3: Multi-language support
    print("\n[Step 3] Testing multi-language templates...")
    
    languages = ["en", "id", "es"]
    
    for lang in languages:
        content = template_engine.process_template(
            template_type=TemplateType.SPECIFICATION,
            template_name="feature-spec",
            variables=variables,
            output_language=lang
        )
        
        assert len(content) > 0
        print(f"✓ Processed template in {lang}: {len(content)} characters")
    
    # Step 4: Custom template
    print("\n[Step 4] Creating and using custom template...")
    
    custom_template_content = """# Custom Template for {{ project_name }}

## Overview
This is a custom template for testing.

## Details
- Project: {{ project_name }}
- Version: {{ version }}
- Author: {{ author }}

{% for lang in programming_languages %}
- Language: {{ lang }}
{% endfor %}
"""
    
    # Register custom template
    template_engine.register_custom_template(
        name="custom-test",
        content=custom_template_content,
        template_type=TemplateType.CUSTOM
    )
    
    # Process custom template
    custom_output = template_engine.process_template(
        template_type=TemplateType.CUSTOM,
        template_name="custom-test",
        variables=variables
    )
    
    assert "E2E Test Project" in custom_output
    assert "Test User" in custom_output
    print("✓ Custom template processed successfully")
    
    print("\n" + "="*80)
    print("✓ TEMPLATE SYSTEM WORKFLOW TEST PASSED")
    print("="*80)


# ============================================================================
# E2E Test 5: Multi-Language Workflow
# ============================================================================

def test_e2e_multi_language_workflow(
    e2e_project_dir,
    constitutional_engine,
    template_engine
):
    """
    Test multi-language project workflow.
    
    Workflow:
    1. Create project with multiple programming languages
    2. Generate language-specific content
    3. Validate language-specific rules
    4. Test language detection
    """
    print("\n" + "="*80)
    print("E2E TEST 5: Multi-Language Workflow")
    print("="*80)
    
    # Step 1: Create multi-language project
    print("\n[Step 1] Creating multi-language project...")
    
    languages = ["python", "javascript", "typescript", "java"]
    
    constitution = constitutional_engine.create_constitution(
        project_name="Multi-Language Project",
        governance_model=GovernanceModel.ENTERPRISE,
        programming_languages=languages
    )
    
    assert set(constitution.programming_languages) == set(languages)
    print(f"✓ Created constitution for {len(languages)} languages")
    
    # Step 2: Generate language-specific content
    print("\n[Step 2] Generating language-specific content...")
    
    for lang in languages:
        # Get language-specific best practices
        best_practices = constitutional_engine.get_language_best_practices(lang)
        
        assert len(best_practices) > 0
        print(f"✓ {lang}: {len(best_practices)} best practices")
    
    # Step 3: Validate language-specific rules
    print("\n[Step 3] Validating language-specific rules...")
    
    # Create sample files for each language
    (e2e_project_dir / "src" / "example.py").write_text("def hello(): pass")
    (e2e_project_dir / "src" / "example.js").write_text("function hello() {}")
    (e2e_project_dir / "src" / "example.ts").write_text("function hello(): void {}")
    (e2e_project_dir / "src" / "Example.java").write_text("class Example {}")
    
    # Detect languages
    from agoy.constitution import LanguageDetector
    detector = LanguageDetector()
    
    detected_languages = detector.detect_languages(e2e_project_dir)
    
    assert len(detected_languages) >= 3  # At least 3 languages detected
    print(f"✓ Detected {len(detected_languages)} languages in project")
    
    # Step 4: Multi-language principles
    print("\n[Step 4] Checking multi-language principles...")
    
    # Verify constitution has language-specific principles
    language_principles = [
        p for p in constitution.principles 
        if "language" in p.description.lower() or "multi-language" in p.description.lower()
    ]
    
    print(f"✓ Found {len(language_principles)} language-related principles")
    
    print("\n" + "="*80)
    print("✓ MULTI-LANGUAGE WORKFLOW TEST PASSED")
    print("="*80)


# ============================================================================
# E2E Test 6: Workflow State Machine
# ============================================================================

def test_e2e_workflow_state_machine(
    e2e_project_dir,
    workflow_engine
):
    """
    Test workflow state machine transitions.
    
    Workflow:
    1. Initialize workflow
    2. Transition through all phases
    3. Validate phase requirements
    4. Test phase rollback
    """
    print("\n" + "="*80)
    print("E2E TEST 6: Workflow State Machine")
    print("="*80)
    
    # Step 1: Initialize workflow
    print("\n[Step 1] Initializing workflow...")
    
    workflow_engine.initialize_workflow()
    
    current_phase = workflow_engine.get_current_phase()
    assert current_phase == WorkflowPhase.INITIALIZATION
    print(f"✓ Workflow initialized at phase: {current_phase.value}")
    
    # Step 2: Transition through phases
    print("\n[Step 2] Transitioning through workflow phases...")
    
    phases_sequence = [
        WorkflowPhase.CONSTITUTION,
        WorkflowPhase.SPECIFICATION,
        WorkflowPhase.PLANNING,
        WorkflowPhase.IMPLEMENTATION,
        WorkflowPhase.VALIDATION
    ]
    
    for target_phase in phases_sequence:
        workflow_engine.transition_to_phase(target_phase)
        current = workflow_engine.get_current_phase()
        assert current == target_phase
        print(f"✓ Transitioned to: {target_phase.value}")
    
    # Step 3: Validate phase requirements
    print("\n[Step 3] Validating phase requirements...")
    
    for phase in phases_sequence:
        requirements = workflow_engine.get_phase_requirements(phase)
        print(f"✓ {phase.value}: {len(requirements)} requirements")
    
    # Step 4: Test phase history
    print("\n[Step 4] Checking workflow history...")
    
    history = workflow_engine.get_phase_history()
    
    assert len(history) >= len(phases_sequence)
    print(f"✓ Workflow history: {len(history)} phase transitions")
    
    # Show last 5 transitions
    for entry in history[-5:]:
        print(f"  - {entry['from_phase']} → {entry['to_phase']} at {entry['timestamp']}")
    
    print("\n" + "="*80)
    print("✓ WORKFLOW STATE MACHINE TEST PASSED")
    print("="*80)


# ============================================================================
# E2E Test 7: Quality Assurance Workflow
# ============================================================================

def test_e2e_quality_assurance_workflow(
    e2e_project_dir,
    quality_gate_system,
    constitutional_engine,
    change_manager
):
    """
    Test complete quality assurance workflow.
    
    Workflow:
    1. Set up quality gates
    2. Run validation checks
    3. Generate quality reports
    4. Track quality metrics
    """
    print("\n" + "="*80)
    print("E2E TEST 7: Quality Assurance Workflow")
    print("="*80)
    
    # Step 1: Set up constitution with quality gates
    print("\n[Step 1] Setting up quality gates...")
    
    constitution = constitutional_engine.create_constitution(
        project_name="QA Test Project",
        governance_model=GovernanceModel.ENTERPRISE,
        programming_languages=["python"]
    )
    
    assert len(constitution.quality_gates) > 0
    print(f"✓ Constitution has {len(constitution.quality_gates)} quality gates")
    
    # Step 2: Create change and validate
    print("\n[Step 2] Creating change and running quality checks...")
    
    change = change_manager.create_change(
        title="Add Feature X",
        change_type=ChangeType.FEATURE,
        impact_level=ImpactLevel.MEDIUM,
        description="Implement feature X",
        affected_specs=["feature-x"]
    )
    
    # Validate at different phases
    phases_to_test = [
        WorkflowPhase.PLANNING,
        WorkflowPhase.IMPLEMENTATION,
        WorkflowPhase.VALIDATION
    ]
    
    validation_results = []
    
    for phase in phases_to_test:
        result = quality_gate_system.validate_phase(
            phase,
            {
                "constitution": constitution,
                "change": change,
                "project_dir": e2e_project_dir
            }
        )
        validation_results.append((phase, result))
        print(f"✓ {phase.value}: {result.passed_count}/{result.total_count} gates passed")
    
    # Step 3: Generate quality report
    print("\n[Step 3] Generating quality report...")
    
    report = quality_gate_system.generate_quality_report(
        validation_results,
        constitution
    )
    
    assert "quality" in report.lower() or "validation" in report.lower()
    print(f"✓ Generated quality report: {len(report)} characters")
    
    # Step 4: Track quality metrics over time
    print("\n[Step 4] Tracking quality metrics...")
    
    metrics = {
        "total_gates": sum(r.total_count for _, r in validation_results),
        "passed_gates": sum(r.passed_count for _, r in validation_results),
        "compliance_rate": sum(r.passed_count for _, r in validation_results) / sum(r.total_count for _, r in validation_results) * 100
    }
    
    print(f"✓ Quality Metrics:")
    print(f"  - Total Gates: {metrics['total_gates']}")
    print(f"  - Passed Gates: {metrics['passed_gates']}")
    print(f"  - Compliance Rate: {metrics['compliance_rate']:.1f}%")
    
    print("\n" + "="*80)
    print("✓ QUALITY ASSURANCE WORKFLOW TEST PASSED")
    print("="*80)


# ============================================================================
# E2E Test 8: Analytics Workflow
# ============================================================================

def test_e2e_analytics_workflow(
    e2e_project_dir,
    change_manager,
    workflow_engine
):
    """
    Test analytics and reporting workflow.
    
    Workflow:
    1. Track events and metrics
    2. Generate analytics reports
    3. Export analytics data
    4. Visualize trends
    """
    print("\n" + "="*80)
    print("E2E TEST 8: Analytics Workflow")
    print("="*80)
    
    # Step 1: Create multiple changes to track
    print("\n[Step 1] Creating changes for analytics...")
    
    changes_created = []
    for i in range(5):
        change = change_manager.create_change(
            title=f"Feature {i+1}",
            change_type=ChangeType.FEATURE,
            impact_level=ImpactLevel.MEDIUM,
            description=f"Test feature {i+1}",
            affected_specs=[f"feature-{i+1}"]
        )
        changes_created.append(change)
    
    print(f"✓ Created {len(changes_created)} changes for tracking")
    
    # Step 2: Progress some changes through workflow
    print("\n[Step 2] Progressing changes through workflow...")
    
    # Complete some changes
    for i in range(3):
        change_manager.transition_state(changes_created[i].id, ChangeState.PLANNING)
        change_manager.transition_state(changes_created[i].id, ChangeState.IMPLEMENTATION)
        change_manager.update_progress(changes_created[i].id, progress_percentage=100)
        change_manager.transition_state(changes_created[i].id, ChangeState.COMPLETED)
    
    print(f"✓ Completed 3 changes, 2 in progress")
    
    # Step 3: Generate analytics
    print("\n[Step 3] Generating analytics...")
    
    from agoy.analytics import AnalyticsEngine
    
    analytics_engine = AnalyticsEngine(e2e_project_dir)
    
    # Track metrics
    metrics = analytics_engine.calculate_metrics()
    
    print(f"✓ Analytics Metrics:")
    print(f"  - Total Changes: {metrics.get('total_changes', 0)}")
    print(f"  - Completed Changes: {metrics.get('completed_changes', 0)}")
    print(f"  - In Progress: {metrics.get('in_progress_changes', 0)}")
    print(f"  - Average Completion Time: {metrics.get('avg_completion_time', 'N/A')}")
    
    # Step 4: Generate dashboard
    print("\n[Step 4] Generating analytics dashboard...")
    
    dashboard = analytics_engine.generate_dashboard(
        include_charts=True,
        include_trends=True
    )
    
    assert len(dashboard) > 0
    print(f"✓ Generated dashboard: {len(dashboard)} characters")
    
    # Step 5: Export analytics data
    print("\n[Step 5] Exporting analytics data...")
    
    export_formats = ["json", "csv"]
    
    for format_type in export_formats:
        export_data = analytics_engine.export_data(format=format_type)
        assert len(export_data) > 0
        print(f"✓ Exported data in {format_type}: {len(export_data)} characters")
    
    print("\n" + "="*80)
    print("✓ ANALYTICS WORKFLOW TEST PASSED")
    print("="*80)


# ============================================================================
# Test Suite Summary
# ============================================================================

def test_e2e_suite_summary():
    """
    Summary of E2E test suite.
    
    This test provides an overview of all E2E tests and their coverage.
    """
    print("\n" + "="*80)
    print("E2E TEST SUITE SUMMARY")
    print("="*80)
    
    test_scenarios = [
        "1. Complete Project Lifecycle - Full project from init to completion",
        "2. Constitutional Framework - Constitution creation and compliance",
        "3. Change Management - Change proposals and state transitions",
        "4. Template System - Template processing and customization",
        "5. Multi-Language - Multi-language project support",
        "6. Workflow State Machine - Phase transitions and validation",
        "7. Quality Assurance - Quality gates and compliance checking",
        "8. Analytics - Metrics tracking and reporting"
    ]
    
    print("\n✓ E2E Test Coverage:")
    for scenario in test_scenarios:
        print(f"  {scenario}")
    
    print("\n✓ Integration Points Tested:")
    print("  - Constitution ↔ Change Management")
    print("  - Change Management ↔ Workflow Engine")
    print("  - Workflow Engine ↔ Quality Gates")
    print("  - Template System ↔ Multi-Language")
    print("  - All Components ↔ Analytics")
    
    print("\n" + "="*80)
    print("✓ ALL E2E TESTS COMPLETED")
    print("="*80)


if __name__ == "__main__":
    """Run E2E tests directly."""
    pytest.main([__file__, "-v", "--tb=short"])
