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
    
    def create_template_from_file(
        self,
        template_id: str,
        file_path: Path,
        metadata: TemplateMetadata
    ) -> Template:
        """
        Create a template from a file.
        
        Args:
            template_id: Template identifier
            file_path: Path to template file
            metadata: Template metadata
            
        Returns:
            Template instance
        """
        with open(file_path, 'r') as f:
            content = f.read()
        
        template = Template(
            metadata=metadata,
            content=content
        )
        
        self.register_template(template)
        return template
