#!/usr/bin/env python3
"""
AGOY Agent v3.0 - Template System Tests

Tests for Week 4: Template System Enhancement
- Template rendering
- Variable substitution
- Conditional blocks
- Loop processing
- Multi-language support
"""

import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))

from agoy.templates import (
    Template,
    TemplateCategory,
    TemplateEngine,
    TemplateMetadata,
    TemplateVariable,
    VariableType,
)


def print_header(text: str):
    """Print a formatted header"""
    print()
    print("=" * 60)
    print(text)
    print("=" * 60)
    print()


def test_basic_variable_substitution():
    """Test 1: Basic variable substitution"""
    print_header("TEST 1: Basic Variable Substitution")
    
    engine = TemplateEngine()
    
    # Create simple template
    metadata = TemplateMetadata(
        template_id="test-simple",
        name="Simple Test",
        description="A simple test template",
        category=TemplateCategory.DOCUMENTATION,
        variables=[
            TemplateVariable(
                name="project_name",
                type=VariableType.STRING,
                description="Project name"
            ),
            TemplateVariable(
                name="version",
                type=VariableType.STRING,
                description="Project version"
            ),
        ]
    )
    
    template = Template(
        metadata=metadata,
        content="# {{project_name}}\n\nVersion: {{version}}\nGenerated: {{current_date}}"
    )
    
    # Render template
    result = engine.render(template, {
        "project_name": "My Awesome Project",
        "version": "1.0.0"
    })
    
    print("✓ Template rendered:")
    print(result)
    print()
    
    # Verify substitution
    assert "My Awesome Project" in result
    assert "1.0.0" in result
    print("✓ Variable substitution working correctly")
    print()


def test_default_values():
    """Test 2: Default values in templates"""
    print_header("TEST 2: Default Values")
    
    engine = TemplateEngine()
    
    metadata = TemplateMetadata(
        template_id="test-defaults",
        name="Defaults Test",
        description="Test default values",
        category=TemplateCategory.DOCUMENTATION,
    )
    
    template = Template(
        metadata=metadata,
        content="Status: {{status|Draft}}\nPriority: {{priority|Medium}}\n"
    )
    
    # Render without providing variables
    result = engine.render(template, {})
    
    print("✓ Template with defaults:")
    print(result)
    print()
    
    assert "Draft" in result
    assert "Medium" in result
    print("✓ Default values applied correctly")
    print()


def test_conditional_blocks():
    """Test 3: Conditional blocks"""
    print_header("TEST 3: Conditional Blocks")
    
    engine = TemplateEngine()
    
    metadata = TemplateMetadata(
        template_id="test-conditionals",
        name="Conditionals Test",
        description="Test conditional blocks",
        category=TemplateCategory.DOCUMENTATION,
    )
    
    template = Template(
        metadata=metadata,
        content="""# Project: {{project_name}}

{#if has_tests}
## Testing
Tests are included in this project.
{/if}

{#if has_docs}
## Documentation
Documentation is available.
{/if}"""
    )
    
    # Render with tests, without docs
    result1 = engine.render(template, {
        "project_name": "Test Project",
        "has_tests": True,
        "has_docs": False,
    })
    
    print("✓ With tests, without docs:")
    print(result1)
    print()
    
    assert "Testing" in result1
    assert "Documentation" not in result1
    print("✓ Conditional blocks working correctly")
    print()


def test_loop_processing():
    """Test 4: Loop processing"""
    print_header("TEST 4: Loop Processing")
    
    engine = TemplateEngine()
    
    metadata = TemplateMetadata(
        template_id="test-loops",
        name="Loops Test",
        description="Test loop processing",
        category=TemplateCategory.DOCUMENTATION,
    )
    
    template = Template(
        metadata=metadata,
        content="""# Features

{#for feature in features}
- {{feature}}
{/for}

# Contributors

{#for person in contributors}
- {{person}}
{/for}"""
    )
    
    # Render with lists
    result = engine.render(template, {
        "features": ["Authentication", "Authorization", "API Gateway"],
        "contributors": ["Alice", "Bob", "Charlie"],
    })
    
    print("✓ Template with loops:")
    print(result)
    print()
    
    assert "Authentication" in result
    assert "Alice" in result
    print("✓ Loop processing working correctly")
    print()


def test_multi_language_support():
    """Test 5: Multi-language template support"""
    print_header("TEST 5: Multi-Language Support")
    
    engine = TemplateEngine()
    
    metadata = TemplateMetadata(
        template_id="test-multilang",
        name="Multi-Language Test",
        description="Test language-specific content",
        category=TemplateCategory.IMPLEMENTATION,
        languages=["python", "javascript", "typescript"],
    )
    
    template = Template(
        metadata=metadata,
        content="# Implementation for {{language}}\n\nDefault implementation guide.",
        language_overrides={
            "python": "# Python Implementation\n\nUse type hints and follow PEP 8.",
            "javascript": "# JavaScript Implementation\n\nUse ES6+ features and async/await.",
            "typescript": "# TypeScript Implementation\n\nLeverage strong typing and interfaces.",
        }
    )
    
    # Register template
    engine.register_template(template)
    
    # Render for Python
    result_python = engine.render(template, {"language": "Python"}, language="python")
    print("✓ Python version:")
    print(result_python[:50] + "...")
    assert "PEP 8" in result_python
    print()
    
    # Render for JavaScript
    result_js = engine.render(template, {"language": "JavaScript"}, language="javascript")
    print("✓ JavaScript version:")
    print(result_js[:50] + "...")
    assert "async/await" in result_js
    print()
    
    # Render default
    result_default = engine.render(template, {"language": "Go"})
    print("✓ Default version:")
    print(result_default[:50] + "...")
    assert "Default implementation" in result_default
    print()
    
    print("✓ Multi-language support working correctly")
    print()


def test_required_variables_validation():
    """Test 6: Required variables validation"""
    print_header("TEST 6: Required Variables Validation")
    
    engine = TemplateEngine()
    
    metadata = TemplateMetadata(
        template_id="test-validation",
        name="Validation Test",
        description="Test required variables",
        category=TemplateCategory.SPECIFICATION,
        variables=[
            TemplateVariable(
                name="title",
                type=VariableType.STRING,
                description="Document title",
                required=True
            ),
            TemplateVariable(
                name="author",
                type=VariableType.STRING,
                description="Document author",
                required=True
            ),
            TemplateVariable(
                name="optional_field",
                type=VariableType.STRING,
                description="Optional field",
                required=False
            ),
        ]
    )
    
    template = Template(
        metadata=metadata,
        content="# {{title}}\nBy: {{author}}\n{{optional_field}}"
    )
    
    # Try to render without required variables
    try:
        engine.render(template, {"optional_field": "Some value"})
        print("✗ Should have raised error for missing required variables")
    except ValueError as e:
        print(f"✓ Validation error caught: {{e}}")
        assert "title" in str(e)
        assert "author" in str(e)
    print()
    
    # Render with all required variables
    result = engine.render(template, {
        "title": "Test Document",
        "author": "John Doe"
    })
    
    print("✓ Template rendered with required variables:")
    print(result)
    print()


def test_template_registration_and_listing():
    """Test 7: Template registration and listing"""
    print_header("TEST 7: Template Registration & Listing")
    
    engine = TemplateEngine()
    
    # Register multiple templates
    templates_to_register = [
        Template(
            metadata=TemplateMetadata(
                template_id="spec-1",
                name="Feature Spec",
                description="Feature specification",
                category=TemplateCategory.SPECIFICATION,
                languages=["python", "javascript"],
            ),
            content="Feature spec template"
        ),
        Template(
            metadata=TemplateMetadata(
                template_id="design-1",
                name="Architecture Design",
                description="Architecture design doc",
                category=TemplateCategory.DESIGN,
                languages=["python"],
            ),
            content="Design template"
        ),
        Template(
            metadata=TemplateMetadata(
                template_id="impl-1",
                name="Implementation Guide",
                description="Implementation guide",
                category=TemplateCategory.IMPLEMENTATION,
                languages=["javascript", "typescript"],
            ),
            content="Implementation template"
        ),
    ]
    
    for template in templates_to_register:
        engine.register_template(template)
    
    print(f"✓ Registered {{len(templates_to_register)}} templates")
    print()
    
    # List all templates
    all_templates = engine.list_templates()
    print(f"✓ Total templates: {{len(all_templates)}}")
    for tmpl in all_templates:
        print(f"  - {{tmpl.name}} ({{tmpl.category.value}})")
    print()
    
    # List by category
    spec_templates = engine.list_templates(category="specification")
    print(f"✓ Specification templates: {{len(spec_templates)}}")
    for tmpl in spec_templates:
        print(f"  - {{tmpl.name}}")
    print()
    
    # List by language
    python_templates = engine.list_templates(language="python")
    print(f"✓ Python templates: {{len(python_templates)}}")
    for tmpl in python_templates:
        print(f"  - {{tmpl.name}}")
    print()


def test_complex_template_rendering():
    """Test 8: Complex template with all features"""
    print_header("TEST 8: Complex Template Rendering")
    
    engine = TemplateEngine()
    
    metadata = TemplateMetadata(
        template_id="complex-spec",
        name="Complex Specification",
        description="Complex template with all features",
        category=TemplateCategory.SPECIFICATION,
        variables=[
            TemplateVariable(name="title", type=VariableType.STRING, description="Title", required=True),
            TemplateVariable(name="version", type=VariableType.STRING, description="Version", required=True),
        ]
    )
    
    template = Template(
        metadata=metadata,
        content="""# {{title}}

**Version:** {{version}}  
**Status:** {{status|Draft}}  
**Date:** {{current_date}}

## Features

{#for feature in features}
### {{feature}}
{/for}

{#if has_breaking_changes}
## ⚠️ Breaking Changes
This release contains breaking changes.

{#for change in breaking_changes}
- {{change}}
{/for}
{/if}

{#if has_contributors}
## Contributors

{#for contributor in contributors}
- {{contributor}}
{/for}
{/if}

---
Generated by AGOY Agent v{{agoy_version}}"""
    )
    
    # Render with complex data
    result = engine.render(template, {
        "title": "API v2.0 Specification",
        "version": "2.0.0",
        "features": ["New authentication", "GraphQL support", "Rate limiting"],
        "has_breaking_changes": True,
        "breaking_changes": ["Changed auth format", "Removed deprecated endpoints"],
        "has_contributors": True,
        "contributors": ["Alice Smith", "Bob Johnson"],
    })
    
    print("✓ Complex template rendered:")
    print(result)
    print()
    
    # Verify all elements
    assert "API v2.0 Specification" in result
    assert "2.0.0" in result
    assert "New authentication" in result
    assert "Breaking Changes" in result
    assert "Alice Smith" in result
    print("✓ All template features working correctly")
    print()


def main():
    """Run all tests"""
    print()
    print("🚀 AGOY Agent v3.0 - Template System Tests")
    print("=" * 60)
    
    try:
        test_basic_variable_substitution()
        test_default_values()
        test_conditional_blocks()
        test_loop_processing()
        test_multi_language_support()
        test_required_variables_validation()
        test_template_registration_and_listing()
        test_complex_template_rendering()
        
        print()
        print("=" * 60)
        print("✅ ALL TESTS PASSED!")
        print("=" * 60)
        print()
        print("Template System Enhancement is working correctly! 🎉")
        print()
        
    except Exception as e:
        print()
        print("=" * 60)
        print(f"❌ TEST FAILED: {{e}}")
        print("=" * 60)
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
