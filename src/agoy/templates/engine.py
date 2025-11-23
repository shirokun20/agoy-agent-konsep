"""
AGOY Agent v3.0 - Template Engine

Enhanced template engine with variable substitution, conditional blocks,
and multi-language support.
"""

import re
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from .models import Template, TemplateMetadata, TemplateVariable, VariableType


class TemplateEngine:
    """
    Enhanced template rendering engine.
    
    Supports:
    - Variable substitution: {{variable_name}} or {{variable_name|default}}
    - Conditional blocks: {#if condition}...{/if}
    - List iteration: {#for item in items}...{/for}
    - Language-specific content selection
    """
    
    def __init__(self):
        """Initialize template engine"""
        self.templates: Dict[str, Template] = {}
    
    def register_template(self, template: Template):
        """
        Register a template.
        
        Args:
            template: Template to register
        """
        self.templates[template.metadata.template_id] = template
    
    def get_template(self, template_id: str) -> Optional[Template]:
        """
        Get a registered template.
        
        Args:
            template_id: Template identifier
            
        Returns:
            Template if found, None otherwise
        """
        return self.templates.get(template_id)
    
    def render(
        self,
        template: Template,
        variables: Dict[str, Any],
        language: Optional[str] = None
    ) -> str:
        """
        Render a template with variables.
        
        Args:
            template: Template to render
            variables: Variable values
            language: Optional programming language for language-specific content
            
        Returns:
            Rendered content
            
        Raises:
            ValueError: If required variables are missing
        """
        # Check required variables
        missing = self._check_required_variables(template, variables)
        if missing:
            raise ValueError(f"Missing required variables: {', '.join(missing)}")
        
        # Get template content (language-specific if available)
        content = template.get_content(language)
        
        # Add default variables
        variables = self._add_default_variables(variables)
        
        # Process conditional blocks
        content = self._process_conditionals(content, variables)
        
        # Process loops
        content = self._process_loops(content, variables)
        
        # Substitute variables
        content = self._substitute_variables(content, variables)
        
        return content
    
    def render_by_id(
        self,
        template_id: str,
        variables: Dict[str, Any],
        language: Optional[str] = None
    ) -> str:
        """
        Render a template by ID.
        
        Args:
            template_id: Template identifier
            variables: Variable values
            language: Optional programming language
            
        Returns:
            Rendered content
            
        Raises:
            ValueError: If template not found or required variables missing
        """
        template = self.get_template(template_id)
        if not template:
            raise ValueError(f"Template not found: {template_id}")
        
        return self.render(template, variables, language)
    
    def _check_required_variables(
        self,
        template: Template,
        variables: Dict[str, Any]
    ) -> List[str]:
        """Check for missing required variables"""
        missing = []
        for var in template.get_required_variables():
            if var.name not in variables:
                # Check if has default value
                if var.default is None:
                    missing.append(var.name)
        return missing
    
    def _add_default_variables(self, variables: Dict[str, Any]) -> Dict[str, Any]:
        """Add default system variables"""
        defaults = {
            'current_date': datetime.now().strftime('%Y-%m-%d'),
            'current_datetime': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'current_year': str(datetime.now().year),
            'agoy_version': '3.0.0',
        }
        
        # Don't override existing variables
        for key, value in defaults.items():
            if key not in variables:
                variables[key] = value
        
        return variables
    
    def _substitute_variables(
        self,
        content: str,
        variables: Dict[str, Any]
    ) -> str:
        """
        Substitute variables in content.
        
        Supports:
        - Simple: {{variable_name}}
        - With default: {{variable_name|default_value}}
        """
        def replace_variable(match):
            var_expr = match.group(1)
            
            # Check for default value
            if '|' in var_expr:
                var_name, default = var_expr.split('|', 1)
                var_name = var_name.strip()
                default = default.strip()
            else:
                var_name = var_expr.strip()
                default = f"{{{{{var_name}}}}}"  # Keep placeholder if not found
            
            # Get value
            value = variables.get(var_name, default)
            
            # Convert to string
            if isinstance(value, list):
                return ', '.join(str(v) for v in value)
            elif isinstance(value, dict):
                return str(value)
            else:
                return str(value)
        
        # Replace {{variable_name}} or {{variable_name|default}}
        pattern = r'\{\{([^}]+)\}\}'
        return re.sub(pattern, replace_variable, content)
    
    def _process_conditionals(
        self,
        content: str,
        variables: Dict[str, Any]
    ) -> str:
        """
        Process conditional blocks.
        
        Syntax: {#if variable}...{/if}
        """
        pattern = r'\{#if\s+(\w+)\}(.*?)\{/if\}'
        
        def replace_conditional(match):
            var_name = match.group(1)
            block_content = match.group(2)
            
            # Check if variable is truthy
            if variables.get(var_name):
                return block_content
            return ''
        
        return re.sub(pattern, replace_conditional, content, flags=re.DOTALL)
    
    def _process_loops(
        self,
        content: str,
        variables: Dict[str, Any]
    ) -> str:
        """
        Process loop blocks.
        
        Syntax: {#for item in items}...{/for}
        """
        pattern = r'\{#for\s+(\w+)\s+in\s+(\w+)\}(.*?)\{/for\}'
        
        def replace_loop(match):
            item_var = match.group(1)
            list_var = match.group(2)
            block_content = match.group(3)
            
            # Get list from variables
            items = variables.get(list_var, [])
            if not isinstance(items, list):
                return ''
            
            # Render block for each item
            result = []
            for item in items:
                # Create context with item variable
                item_context = variables.copy()
                item_context[item_var] = item
                
                # Substitute variables in block
                rendered = self._substitute_variables(block_content, item_context)
                result.append(rendered)
            
            return ''.join(result)
        
        return re.sub(pattern, replace_loop, content, flags=re.DOTALL)
    
    def list_templates(
        self,
        category: Optional[str] = None,
        language: Optional[str] = None
    ) -> List[TemplateMetadata]:
        """
        List available templates.
        
        Args:
            category: Filter by category
            language: Filter by supported language
            
        Returns:
            List of template metadata
        """
        templates = []
        
        for template in self.templates.values():
            # Filter by category
            if category and template.metadata.category.value != category:
                continue
            
            # Filter by language
            if language and language not in template.metadata.languages:
                continue
            
            templates.append(template.metadata)
        
        return templates
    
    def render_constitution_template(self, template_type: str) -> str:
        """
        Render a constitution template.
        
        Args:
            template_type: Type of constitution template (startup, enterprise, opensource)
            
        Returns:
            Rendered constitution content
        """
        # Basic constitution templates
        templates = {
            'startup': """# {{PROJECT_NAME}} Constitution

## Core Principles

### I. Library-First Principle
Every feature MUST begin as a standalone library.
No feature shall be implemented directly within application code.

### II. Test-First (NON-NEGOTIABLE)
TDD mandatory: Tests written → User approved → Tests fail → Then implement.

### III. Multi-Language Excellence
All features MUST support detected programming languages with:
- Language-specific best practices
- Framework-aware analysis
- Idiomatic code suggestions

## Development Standards

### Code Quality
- All code must pass automated quality gates
- Code coverage minimum 80%
- No critical security vulnerabilities

### Documentation
- All features must be documented
- API changes require documentation updates
- User-facing changes require changelog entries

## Governance

### Decision Making
- Technical decisions by consensus
- Major changes require design review
- Breaking changes require stakeholder approval

### Compliance
- All development must comply with this constitution
- Constitution can be amended by team consensus
- Violations must be addressed immediately
""",
            'enterprise': """# {{PROJECT_NAME}} Enterprise Constitution

## Core Principles

### I. Security First
All features MUST implement security best practices.
Security reviews required for all changes.

### II. Scalability & Performance
All features MUST be designed for scale.
Performance benchmarks required.

### III. Compliance & Auditability
All changes MUST be auditable.
Compliance with industry standards mandatory.

## Enterprise Standards

### Quality Assurance
- Automated testing required for all features
- Performance testing mandatory
- Security testing required

### Documentation & Training
- Comprehensive documentation required
- Training materials for all features
- Support documentation maintained

## Governance

### Change Management
- All changes require change request
- Impact analysis mandatory
- Rollback plans required

### Compliance Monitoring
- Regular compliance audits
- Constitution compliance monitoring
- Automated policy enforcement
""",
            'opensource': """# {{PROJECT_NAME}} Open Source Constitution

## Core Principles

### I. Community First
All decisions consider community impact.
Community feedback incorporated in development.

### II. Transparency
All development processes transparent.
Decision rationale documented and shared.

### III. Accessibility
Features accessible to all users.
Inclusive design principles followed.

## Open Source Standards

### Code Quality
- Automated testing for all contributions
- Code review required for all changes
- Documentation for all public APIs

### Community Engagement
- Issues responded to within 48 hours
- Pull requests reviewed within 1 week
- Community feedback actively sought

## Governance

### Contribution Process
- Contributor license agreement required
- Code of conduct enforced
- Merit-based decision making

### Release Management
- Regular release schedule maintained
- Backward compatibility preserved
- Security updates prioritized
"""
        }
        
        template_content = templates.get(template_type, templates['startup'])
        
        # Basic variable substitution
        variables = {
            'PROJECT_NAME': 'AGOY Project',
            'current_date': datetime.now().strftime('%Y-%m-%d'),
            'agoy_version': '3.0.0'
        }
        
        return self._substitute_variables(template_content, variables)
