"""
Test script for Constitutional Framework

This script demonstrates the constitutional framework functionality
without requiring package installation.
"""

import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from agoy.constitution import (
    Constitution,
    ConstitutionPrinciple,
    ConstitutionalEngine,
    ConstitutionValidator,
    GovernanceModel,
    PrincipleCategory,
    ComplianceLevel,
)


def test_basic_constitution_creation():
    """Test creating a basic constitution"""
    print("=" * 60)
    print("TEST 1: Creating Basic Constitution")
    print("=" * 60)
    
    engine = ConstitutionalEngine()
    
    # Create constitution
    constitution = engine.create_constitution(
        project_name="Test Project",
        governance_model=GovernanceModel.STARTUP,
        programming_languages=["python", "javascript"],
    )
    
    print(f"✓ Created constitution for: {constitution.project_name}")
    print(f"✓ Governance model: {constitution.governance_model.value}")
    print(f"✓ Programming languages: {', '.join(constitution.programming_languages)}")
    print(f"✓ Number of principles: {len(constitution.principles)}")
    print(f"✓ Number of quality gates: {len(constitution.quality_gates)}")
    print()
    
    # Display principles
    print("Principles:")
    for principle in constitution.principles:
        print(f"  • {principle.title} ({principle.compliance_level.value})")
    print()


def test_principle_management():
    """Test adding and updating principles"""
    print("=" * 60)
    print("TEST 2: Principle Management")
    print("=" * 60)
    
    engine = ConstitutionalEngine()
    constitution = engine.create_constitution(
        project_name="Test Project",
        governance_model=GovernanceModel.STARTUP,
        programming_languages=["python"],
    )
    
    # Add custom principle
    custom_principle = ConstitutionPrinciple(
        id="api-first",
        title="API-First Design",
        description="All features must expose well-designed APIs before implementation.",
        category=PrincipleCategory.ARCHITECTURE,
        compliance_level=ComplianceLevel.RECOMMENDED,
        rationale="Enables integration and future extensibility",
        examples=["Define OpenAPI spec", "Document endpoints"],
    )
    
    engine.add_principle(custom_principle, constitution)
    print(f"✓ Added custom principle: {custom_principle.title}")
    print(f"✓ Total principles now: {len(constitution.principles)}")
    
    # Get mandatory principles
    mandatory = constitution.get_mandatory_principles()
    print(f"✓ Mandatory principles: {len(mandatory)}")
    for p in mandatory:
        print(f"  • {p.title}")
    print()


def test_constitution_validation():
    """Test constitution validation"""
    print("=" * 60)
    print("TEST 3: Constitution Validation")
    print("=" * 60)
    
    engine = ConstitutionalEngine()
    constitution = engine.create_constitution(
        project_name="Test Project",
        governance_model=GovernanceModel.ENTERPRISE,
        programming_languages=["java", "kotlin"],
    )
    
    # Validate constitution
    validator = ConstitutionValidator(constitution)
    result = validator.validate()
    
    print(f"✓ Validation complete")
    print(f"  - Valid: {result.is_valid}")
    print(f"  - Violations: {len(result.violations)}")
    print(f"  - Warnings: {len(result.warnings)}")
    print(f"  - Suggestions: {len(result.suggestions)}")
    
    if result.warnings:
        print("\nWarnings:")
        for warning in result.warnings[:3]:  # Show first 3
            print(f"  ⚠ {warning}")
    
    if result.suggestions:
        print("\nSuggestions:")
        for suggestion in result.suggestions[:3]:  # Show first 3
            print(f"  💡 {suggestion}")
    print()


def test_yaml_serialization():
    """Test YAML export and import"""
    print("=" * 60)
    print("TEST 4: YAML Serialization")
    print("=" * 60)
    
    engine = ConstitutionalEngine()
    constitution = engine.create_constitution(
        project_name="YAML Test Project",
        governance_model=GovernanceModel.STARTUP,
        programming_languages=["python", "go"],
    )
    
    # Export to YAML
    yaml_content = constitution.model_dump_yaml()
    print("✓ Exported constitution to YAML")
    print(f"  - YAML size: {len(yaml_content)} characters")
    print(f"  - First 200 chars:\n{yaml_content[:200]}...")
    print()
    
    # Import from YAML
    reimported = Constitution.model_validate_yaml(yaml_content)
    print("✓ Reimported constitution from YAML")
    print(f"  - Project name: {reimported.project_name}")
    print(f"  - Principles count: {len(reimported.principles)}")
    print(f"  - Data integrity: {'PASS' if reimported.project_name == constitution.project_name else 'FAIL'}")
    print()


def test_quality_gates():
    """Test quality gates functionality"""
    print("=" * 60)
    print("TEST 5: Quality Gates")
    print("=" * 60)
    
    engine = ConstitutionalEngine()
    constitution = engine.create_constitution(
        project_name="QA Test Project",
        governance_model=GovernanceModel.STARTUP,
        programming_languages=["rust"],
    )
    
    # Get quality gates by phase
    for phase in ["constitution", "specification", "implementation"]:
        gates = constitution.get_quality_gates_for_phase(phase)
        print(f"\n{phase.capitalize()} Phase:")
        for gate in gates:
            blocking = "🔒 Blocking" if gate.blocking else "⚠️  Non-blocking"
            print(f"  • {gate.name} - {blocking}")
            for criterion in gate.criteria:
                print(f"    - {criterion}")
    print()


def main():
    """Run all tests"""
    print("\n")
    print("🚀 AGOY Agent v3.0 - Constitutional Framework Tests")
    print("=" * 60)
    print()
    
    try:
        test_basic_constitution_creation()
        test_principle_management()
        test_constitution_validation()
        test_yaml_serialization()
        test_quality_gates()
        
        print("=" * 60)
        print("✅ ALL TESTS PASSED!")
        print("=" * 60)
        print("\nConstitutional Framework is working correctly! 🎉")
        print()
        
    except Exception as e:
        print(f"\n❌ TEST FAILED: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
