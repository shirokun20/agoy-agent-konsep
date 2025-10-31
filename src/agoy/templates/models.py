"""
AGOY Agent v3.0 - Template System Models

Data models for enhanced template system with multi-language support.
"""

from enum import Enum
from typing import Dict, List, Optional

from pydantic import BaseModel, Field


class TemplateCategory(str, Enum):
    """Template categories"""
    
    SPECIFICATION = "specification"
    DESIGN = "design"
    IMPLEMENTATION = "implementation"
    TESTING = "testing"
    DOCUMENTATION = "documentation"
    REPORT = "report"


class VariableType(str, Enum):
    """Variable types for templates"""
    
    STRING = "string"
    INTEGER = "integer"
    BOOLEAN = "boolean"
    LIST = "list"
    DICT = "dict"
    DATE = "date"


class TemplateVariable(BaseModel):
    """A variable in a template"""
    
    name: str = Field(..., description="Variable name")
    type: VariableType = Field(..., description="Variable type")
    description: str = Field(..., description="Variable description")
    required: bool = Field(default=True, description="Whether variable is required")
    default: Optional[str] = Field(None, description="Default value")
    example: Optional[str] = Field(None, description="Example value")


class TemplateMetadata(BaseModel):
    """Template metadata"""
    
    template_id: str = Field(..., description="Unique template identifier")
    name: str = Field(..., description="Template name")
    description: str = Field(..., description="Template description")
    category: TemplateCategory = Field(..., description="Template category")
    languages: List[str] = Field(default_factory=list, description="Supported programming languages")
    variables: List[TemplateVariable] = Field(default_factory=list, description="Template variables")
    tags: List[str] = Field(default_factory=list, description="Template tags")
    version: str = Field(default="1.0.0", description="Template version")


class Template(BaseModel):
    """A template with content and metadata"""
    
    metadata: TemplateMetadata = Field(..., description="Template metadata")
    content: str = Field(..., description="Template content with variable placeholders")
    language_overrides: Dict[str, str] = Field(
        default_factory=dict,
        description="Language-specific content overrides"
    )
    
    def get_content(self, language: Optional[str] = None) -> str:
        """
        Get template content, optionally for specific language.
        
        Args:
            language: Programming language for language-specific content
            
        Returns:
            Template content
        """
        if language and language in self.language_overrides:
            return self.language_overrides[language]
        return self.content
    
    def get_required_variables(self) -> List[TemplateVariable]:
        """Get list of required variables"""
        return [var for var in self.metadata.variables if var.required]
    
    def get_variable_names(self) -> List[str]:
        """Get list of variable names"""
        return [var.name for var in self.metadata.variables]
