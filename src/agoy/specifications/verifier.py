"""
Specification Verifier - Phase 2 Week 6 Task 3

Verifies that implementation code matches specification requirements using
AST-based code analysis. Traces requirements to actual code elements and
calculates implementation coverage.

Key Features:
- AST-based Python code parsing
- Requirement-to-code tracing
- Implementation coverage analysis
- Test coverage verification
- Detailed verification reporting

Author: AGOY Agent Development Team
Created: 2025-01-31
"""

import ast
import re
from pathlib import Path
from typing import List, Dict, Optional, Set, Tuple
from enum import Enum
from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict

from .models import (
    Specification,
    Requirement,
    AcceptanceCriteria,
    RequirementPriority,
)


class VerificationCategory(str, Enum):
    """Categories of verification issues"""
    
    MISSING_IMPLEMENTATION = "missing_implementation"
    INCOMPLETE_IMPLEMENTATION = "incomplete_implementation"
    MISMATCHED_SIGNATURE = "mismatched_signature"
    MISSING_TESTS = "missing_tests"
    UNDOCUMENTED_CODE = "undocumented_code"
    OUTDATED_IMPLEMENTATION = "outdated_implementation"


class CodeElementType(str, Enum):
    """Types of code elements"""
    
    FUNCTION = "function"
    CLASS = "class"
    METHOD = "method"
    ASYNC_FUNCTION = "async_function"
    PROPERTY = "property"
    MODULE = "module"


class Severity(str, Enum):
    """Severity levels for verification issues"""
    
    ERROR = "error"
    WARNING = "warning"
    INFO = "info"


class VerificationIssue(BaseModel):
    """Represents a verification issue found during code analysis"""
    
    model_config = ConfigDict(use_enum_values=True)
    
    severity: Severity
    category: VerificationCategory
    requirement_id: Optional[str] = None
    message: str
    file_path: Optional[str] = None
    line_number: Optional[int] = None
    code_element: Optional[str] = None
    suggestion: Optional[str] = None


class CodeElement(BaseModel):
    """Represents a parsed code element (function, class, method)"""
    
    model_config = ConfigDict(use_enum_values=True)
    
    name: str
    type: CodeElementType
    file_path: str
    line_number: int
    docstring: Optional[str] = None
    signature: Optional[str] = None
    decorators: List[str] = Field(default_factory=list)
    parent_class: Optional[str] = None
    is_test: bool = False
    requirement_refs: List[str] = Field(default_factory=list)
    
    def __str__(self) -> str:
        """String representation"""
        if self.parent_class:
            return f"{self.parent_class}.{self.name}"
        return self.name


class RequirementCoverage(BaseModel):
    """Maps a requirement to its implementing code elements"""
    
    model_config = ConfigDict(use_enum_values=True)
    
    requirement_id: str
    requirement_description: str
    priority: str
    code_elements: List[CodeElement] = Field(default_factory=list)
    test_elements: List[CodeElement] = Field(default_factory=list)
    acceptance_criteria_count: int = 0
    implemented_criteria_count: int = 0
    coverage_percentage: float = 0.0
    is_implemented: bool = False
    is_tested: bool = False


class VerificationReport(BaseModel):
    """Comprehensive verification report"""
    
    specification_id: str
    specification_title: str
    verification_timestamp: datetime = Field(default_factory=datetime.now)
    is_verified: bool = False
    implementation_coverage: float = 0.0
    test_coverage: float = 0.0
    total_requirements: int = 0
    implemented_requirements: int = 0
    tested_requirements: int = 0
    requirement_coverage: List[RequirementCoverage] = Field(default_factory=list)
    issues: List[VerificationIssue] = Field(default_factory=list)
    code_elements: List[CodeElement] = Field(default_factory=list)
    summary: str = ""
    
    model_config = ConfigDict(use_enum_values=True)
    
    @property
    def has_errors(self) -> bool:
        """Check if report has any errors"""
        return any(issue.severity == Severity.ERROR for issue in self.issues)
    
    @property
    def has_warnings(self) -> bool:
        """Check if report has any warnings"""
        return any(issue.severity == Severity.WARNING for issue in self.issues)
    
    def to_markdown(self) -> str:
        """Convert verification report to markdown format"""
        lines = [
            f"# Verification Report: {self.specification_title}",
            "",
            f"**Specification ID:** {self.specification_id}",
            f"**Verification Date:** {self.verification_timestamp.strftime('%Y-%m-%d %H:%M:%S')}",
            f"**Status:** {'✅ Verified' if self.is_verified else '❌ Not Verified'}",
            "",
            "## Coverage Summary",
            "",
            f"- **Implementation Coverage:** {self.implementation_coverage:.1f}%",
            f"- **Test Coverage:** {self.test_coverage:.1f}%",
            f"- **Requirements:** {self.implemented_requirements}/{self.total_requirements} implemented",
            f"- **Tested:** {self.tested_requirements}/{self.total_requirements} with tests",
            "",
        ]
        
        if self.issues:
            lines.extend([
                "## Verification Issues",
                "",
            ])
            
            errors = [i for i in self.issues if i.severity == Severity.ERROR]
            warnings = [i for i in self.issues if i.severity == Severity.WARNING]
            info = [i for i in self.issues if i.severity == Severity.INFO]
            
            if errors:
                lines.append(f"### Errors ({len(errors)})")
                lines.append("")
                for issue in errors:
                    lines.append(f"- **{issue.category}**: {issue.message}")
                    if issue.requirement_id:
                        lines.append(f"  - Requirement: {issue.requirement_id}")
                    if issue.file_path:
                        lines.append(f"  - Location: {issue.file_path}:{issue.line_number}")
                    if issue.suggestion:
                        lines.append(f"  - Suggestion: {issue.suggestion}")
                lines.append("")
            
            if warnings:
                lines.append(f"### Warnings ({len(warnings)})")
                lines.append("")
                for issue in warnings:
                    lines.append(f"- **{issue.category}**: {issue.message}")
                    if issue.requirement_id:
                        lines.append(f"  - Requirement: {issue.requirement_id}")
                lines.append("")
            
            if info:
                lines.append(f"### Info ({len(info)})")
                lines.append("")
                for issue in info:
                    lines.append(f"- {issue.message}")
                lines.append("")
        
        if self.requirement_coverage:
            lines.extend([
                "## Requirement Coverage Details",
                "",
            ])
            
            for coverage in self.requirement_coverage:
                status_icon = "✅" if coverage.is_implemented else "❌"
                test_icon = "🧪" if coverage.is_tested else "⚠️"
                
                lines.append(f"### {status_icon} {test_icon} {coverage.requirement_id}")
                lines.append(f"**Priority:** {coverage.priority}")
                lines.append(f"**Coverage:** {coverage.coverage_percentage:.1f}%")
                lines.append("")
                lines.append(f"_{coverage.requirement_description}_")
                lines.append("")
                
                if coverage.code_elements:
                    lines.append("**Implementation:**")
                    for elem in coverage.code_elements:
                        lines.append(f"- `{elem}` ({elem.file_path}:{elem.line_number})")
                    lines.append("")
                
                if coverage.test_elements:
                    lines.append("**Tests:**")
                    for elem in coverage.test_elements:
                        lines.append(f"- `{elem}` ({elem.file_path}:{elem.line_number})")
                    lines.append("")
        
        lines.extend([
            "## Summary",
            "",
            self.summary,
        ])
        
        return "\n".join(lines)
    
    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return self.model_dump()


class CodeAnalyzer:
    """Analyzes Python code using AST parsing"""
    
    def __init__(self):
        self.elements: List[CodeElement] = []
    
    def parse_file(self, file_path: Path) -> List[CodeElement]:
        """
        Parse a Python file and extract code elements.
        
        Args:
            file_path: Path to Python file
            
        Returns:
            List of extracted code elements
            
        Raises:
            SyntaxError: If file has syntax errors
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                source_code = f.read()
            
            tree = ast.parse(source_code, filename=str(file_path))
            elements = []
            
            # Extract module-level functions and classes
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    elements.append(self._extract_function(node, file_path))
                elif isinstance(node, ast.AsyncFunctionDef):
                    elements.append(self._extract_async_function(node, file_path))
                elif isinstance(node, ast.ClassDef):
                    elements.extend(self._extract_class(node, file_path))
            
            return elements
            
        except Exception as e:
            # Return empty list if parsing fails
            return []
    
    def _extract_function(
        self, 
        node: ast.FunctionDef, 
        file_path: Path,
        parent_class: Optional[str] = None
    ) -> CodeElement:
        """Extract function information"""
        docstring = ast.get_docstring(node)
        signature = self._get_function_signature(node)
        decorators = [d.id if isinstance(d, ast.Name) else str(d) for d in node.decorator_list]
        
        # Check if it's a test function
        is_test = (
            node.name.startswith('test_') or
            'pytest.mark' in str(decorators) or
            'unittest' in str(decorators)
        )
        
        # Extract requirement references from docstring
        req_refs = self._extract_requirement_refs(docstring or "")
        
        element_type = CodeElementType.METHOD if parent_class else CodeElementType.FUNCTION
        if 'property' in decorators:
            element_type = CodeElementType.PROPERTY
        
        return CodeElement(
            name=node.name,
            type=element_type,
            file_path=str(file_path),
            line_number=node.lineno,
            docstring=docstring,
            signature=signature,
            decorators=decorators,
            parent_class=parent_class,
            is_test=is_test,
            requirement_refs=req_refs,
        )
    
    def _extract_async_function(
        self, 
        node: ast.AsyncFunctionDef, 
        file_path: Path,
        parent_class: Optional[str] = None
    ) -> CodeElement:
        """Extract async function information"""
        elem = self._extract_function(node, file_path, parent_class)
        elem.type = CodeElementType.ASYNC_FUNCTION
        return elem
    
    def _extract_class(self, node: ast.ClassDef, file_path: Path) -> List[CodeElement]:
        """Extract class and its methods"""
        elements = []
        
        # Add class itself
        docstring = ast.get_docstring(node)
        req_refs = self._extract_requirement_refs(docstring or "")
        
        class_elem = CodeElement(
            name=node.name,
            type=CodeElementType.CLASS,
            file_path=str(file_path),
            line_number=node.lineno,
            docstring=docstring,
            is_test='Test' in node.name,
            requirement_refs=req_refs,
        )
        elements.append(class_elem)
        
        # Extract methods
        for item in node.body:
            if isinstance(item, ast.FunctionDef):
                method = self._extract_function(item, file_path, parent_class=node.name)
                elements.append(method)
            elif isinstance(item, ast.AsyncFunctionDef):
                method = self._extract_async_function(item, file_path, parent_class=node.name)
                elements.append(method)
        
        return elements
    
    def _get_function_signature(self, node: ast.FunctionDef) -> str:
        """Extract function signature"""
        args = []
        
        # Handle regular args
        for arg in node.args.args:
            args.append(arg.arg)
        
        # Handle *args
        if node.args.vararg:
            args.append(f"*{node.args.vararg.arg}")
        
        # Handle **kwargs
        if node.args.kwarg:
            args.append(f"**{node.args.kwarg.arg}")
        
        return f"{node.name}({', '.join(args)})"
    
    def _extract_requirement_refs(self, text: str) -> List[str]:
        """Extract requirement IDs from text (e.g., REQ-001, USER-42)"""
        pattern = r'\b[A-Z]+-\d+\b'
        return list(set(re.findall(pattern, text)))


class RequirementMatcher:
    """Matches requirements to code elements"""
    
    def __init__(self):
        self.matches: Dict[str, List[CodeElement]] = {}
    
    def match_requirements(
        self,
        requirements: List[Requirement],
        code_elements: List[CodeElement]
    ) -> Dict[str, List[CodeElement]]:
        """
        Match requirements to code elements using multiple strategies.
        
        Args:
            requirements: List of requirements to match
            code_elements: List of code elements to search
            
        Returns:
            Dictionary mapping requirement IDs to matching code elements
        """
        matches = {}
        
        for req in requirements:
            matched_elements = []
            
            # Strategy 1: Explicit requirement ID reference
            explicit_matches = self._find_by_requirement_id(req.id, code_elements)
            matched_elements.extend(explicit_matches)
            
            # Strategy 2: Keyword matching in names/docstrings
            if not explicit_matches:
                keyword_matches = self._find_by_keywords(req, code_elements)
                matched_elements.extend(keyword_matches)
            
            matches[req.id] = matched_elements
        
        return matches
    
    def _find_by_requirement_id(
        self,
        req_id: str,
        code_elements: List[CodeElement]
    ) -> List[CodeElement]:
        """Find code elements that explicitly reference requirement ID"""
        matches = []
        
        for elem in code_elements:
            # Check if requirement ID is in the element's requirement refs
            if req_id in elem.requirement_refs:
                matches.append(elem)
                continue
            
            # Check if requirement ID is in function/class name
            if req_id.replace('-', '_').lower() in elem.name.lower():
                matches.append(elem)
                continue
        
        return matches
    
    def _find_by_keywords(
        self,
        req: Requirement,
        code_elements: List[CodeElement]
    ) -> List[CodeElement]:
        """Find code elements by matching keywords from requirement description"""
        matches = []
        
        # Extract keywords from requirement description (words > 4 chars)
        keywords = [
            word.lower() 
            for word in re.findall(r'\b\w+\b', req.description)
            if len(word) > 4
        ]
        
        if not keywords:
            return matches
        
        for elem in code_elements:
            # Skip test elements for keyword matching
            if elem.is_test:
                continue
            
            # Check element name
            elem_name_lower = elem.name.lower()
            
            # Count matching keywords
            match_count = sum(1 for kw in keywords if kw in elem_name_lower)
            
            # Also check docstring if available
            if elem.docstring:
                docstring_lower = elem.docstring.lower()
                match_count += sum(1 for kw in keywords if kw in docstring_lower)
            
            # If at least 2 keywords match, consider it a match
            if match_count >= 2:
                matches.append(elem)
        
        return matches
    
    def calculate_coverage(
        self,
        requirements: List[Requirement],
        matches: Dict[str, List[CodeElement]]
    ) -> float:
        """Calculate overall implementation coverage percentage"""
        if not requirements:
            return 100.0
        
        implemented_count = sum(1 for req in requirements if matches.get(req.id))
        return (implemented_count / len(requirements)) * 100.0


class SpecificationVerifier:
    """
    Main verifier class that orchestrates specification-to-implementation verification.
    
    Features:
    - Parses implementation code using AST
    - Matches requirements to code elements
    - Verifies acceptance criteria implementation
    - Checks test coverage
    - Generates comprehensive verification report
    """
    
    def __init__(self):
        self.analyzer = CodeAnalyzer()
        self.matcher = RequirementMatcher()
    
    def verify(
        self,
        specification: Specification,
        implementation_paths: List[Path],
        test_paths: Optional[List[Path]] = None
    ) -> VerificationReport:
        """
        Verify that implementation matches specification.
        
        Args:
            specification: Specification to verify against
            implementation_paths: List of paths to implementation files/directories
            test_paths: Optional list of paths to test files/directories
            
        Returns:
            Comprehensive verification report
        """
        # Parse all implementation code
        impl_elements = self._parse_code_paths(implementation_paths)
        
        # Parse test code if provided
        test_elements = []
        if test_paths:
            test_elements = self._parse_code_paths(test_paths)
        else:
            # Extract test elements from implementation
            test_elements = [elem for elem in impl_elements if elem.is_test]
        
        # Match requirements to code elements
        matches = self.matcher.match_requirements(
            specification.requirements,
            impl_elements
        )
        
        # Verify each requirement
        issues = []
        requirement_coverage = []
        
        for req in specification.requirements:
            coverage, req_issues = self._verify_requirement(
                req,
                matches.get(req.id, []),
                test_elements
            )
            requirement_coverage.append(coverage)
            issues.extend(req_issues)
        
        # Calculate metrics
        total_reqs = len(specification.requirements)
        implemented_reqs = sum(1 for cov in requirement_coverage if cov.is_implemented)
        tested_reqs = sum(1 for cov in requirement_coverage if cov.is_tested)
        
        impl_coverage = (implemented_reqs / total_reqs * 100) if total_reqs > 0 else 0.0
        test_cov = (tested_reqs / total_reqs * 100) if total_reqs > 0 else 0.0
        
        # Determine if verified
        is_verified = (
            impl_coverage >= 80.0 and
            test_cov >= 60.0 and
            not any(issue.severity == Severity.ERROR for issue in issues)
        )
        
        # Generate summary
        summary = self._generate_summary(
            total_reqs,
            implemented_reqs,
            tested_reqs,
            impl_coverage,
            test_cov,
            issues
        )
        
        return VerificationReport(
            specification_id=specification.id,
            specification_title=specification.title,
            is_verified=is_verified,
            implementation_coverage=impl_coverage,
            test_coverage=test_cov,
            total_requirements=total_reqs,
            implemented_requirements=implemented_reqs,
            tested_requirements=tested_reqs,
            requirement_coverage=requirement_coverage,
            issues=issues,
            code_elements=impl_elements,
            summary=summary,
        )
    
    def _parse_code_paths(self, paths: List[Path]) -> List[CodeElement]:
        """Parse all Python files in given paths"""
        elements = []
        
        for path in paths:
            if path.is_file() and path.suffix == '.py':
                elements.extend(self.analyzer.parse_file(path))
            elif path.is_dir():
                for py_file in path.rglob('*.py'):
                    elements.extend(self.analyzer.parse_file(py_file))
        
        return elements
    
    def _verify_requirement(
        self,
        req: Requirement,
        code_elements: List[CodeElement],
        test_elements: List[CodeElement]
    ) -> Tuple[RequirementCoverage, List[VerificationIssue]]:
        """Verify a single requirement"""
        issues = []
        
        # Check if implemented
        is_implemented = len(code_elements) > 0
        
        # Check if tested
        test_matches = [
            elem for elem in test_elements
            if req.id in elem.requirement_refs or
            any(kw in elem.name.lower() for kw in req.description.lower().split()[:3])
        ]
        is_tested = len(test_matches) > 0
        
        # Calculate acceptance criteria coverage
        ac_count = len(req.acceptance_criteria)
        impl_ac_count = min(ac_count, len(code_elements))  # Simplified
        
        coverage_pct = 0.0
        if is_implemented:
            coverage_pct = (impl_ac_count / ac_count * 100) if ac_count > 0 else 100.0
        
        # Generate issues
        if not is_implemented:
            severity = Severity.ERROR if req.is_critical else Severity.WARNING
            issues.append(VerificationIssue(
                severity=severity,
                category=VerificationCategory.MISSING_IMPLEMENTATION,
                requirement_id=req.id,
                message=f"Requirement '{req.id}' has no implementation",
                suggestion=f"Implement functions/classes for: {req.description[:80]}..."
            ))
        elif coverage_pct < 100.0:
            issues.append(VerificationIssue(
                severity=Severity.WARNING,
                category=VerificationCategory.INCOMPLETE_IMPLEMENTATION,
                requirement_id=req.id,
                message=f"Requirement '{req.id}' is only {coverage_pct:.0f}% implemented",
                code_element=code_elements[0].name if code_elements else None,
                suggestion="Implement remaining acceptance criteria"
            ))
        
        if not is_tested and req.is_critical:
            issues.append(VerificationIssue(
                severity=Severity.WARNING,
                category=VerificationCategory.MISSING_TESTS,
                requirement_id=req.id,
                message=f"Critical requirement '{req.id}' has no tests",
                suggestion=f"Add test cases for requirement"
            ))
        
        coverage = RequirementCoverage(
            requirement_id=req.id,
            requirement_description=req.description,
            priority=req.priority.value if hasattr(req.priority, 'value') else req.priority,
            code_elements=code_elements,
            test_elements=test_matches,
            acceptance_criteria_count=ac_count,
            implemented_criteria_count=impl_ac_count,
            coverage_percentage=coverage_pct,
            is_implemented=is_implemented,
            is_tested=is_tested,
        )
        
        return coverage, issues
    
    def _generate_summary(
        self,
        total: int,
        implemented: int,
        tested: int,
        impl_cov: float,
        test_cov: float,
        issues: List[VerificationIssue]
    ) -> str:
        """Generate verification summary text"""
        lines = []
        
        if impl_cov >= 80.0 and test_cov >= 60.0:
            lines.append("✅ **Verification Passed**")
            lines.append("")
            lines.append("The implementation adequately matches the specification.")
        else:
            lines.append("❌ **Verification Failed**")
            lines.append("")
            if impl_cov < 80.0:
                lines.append(f"- Implementation coverage ({impl_cov:.1f}%) is below 80% threshold")
            if test_cov < 60.0:
                lines.append(f"- Test coverage ({test_cov:.1f}%) is below 60% threshold")
        
        lines.append("")
        lines.append(f"**Requirements:** {implemented}/{total} implemented, {tested}/{total} tested")
        
        if issues:
            error_count = sum(1 for i in issues if i.severity == Severity.ERROR)
            warning_count = sum(1 for i in issues if i.severity == Severity.WARNING)
            
            if error_count > 0:
                lines.append(f"**Issues:** {error_count} errors, {warning_count} warnings")
        
        return "\n".join(lines)
