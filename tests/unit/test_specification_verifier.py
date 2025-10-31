"""
Unit tests for SpecificationVerifier - Phase 2 Week 6 Task 3

Tests AST-based code verification that matches specifications to implementation.
"""

import pytest
from pathlib import Path
from datetime import datetime

from agoy.specifications import (
    Specification,
    SpecificationType,
    SpecificationStatus,
    Requirement,
    RequirementPriority,
    AcceptanceCriteria,
    SpecificationVerifier,
    CodeElement,
    CodeElementType,
    VerificationCategory,
    VerificationReport,
    RequirementCoverage,
)


@pytest.fixture
def temp_python_files(tmp_path):
    """Create temporary Python files for testing"""
    impl_dir = tmp_path / "implementation"
    impl_dir.mkdir()
    
    test_dir = tmp_path / "tests"
    test_dir.mkdir()
    
    # Create implementation file with requirement references
    impl_file = impl_dir / "auth.py"
    impl_file.write_text('''
"""
Authentication module.

Implements user authentication with OAuth 2.0 (REQ-001)
"""

class UserAuthenticator:
    """
    User authentication class implementing REQ-001.
    
    Handles OAuth 2.0 authentication flow.
    """
    
    def __init__(self, oauth_config):
        self.oauth_config = oauth_config
    
    def authenticate_user(self, username, password):
        """
        Authenticate user with username and password.
        
        Implements REQ-001 acceptance criteria.
        
        Args:
            username: User's username
            password: User's password
            
        Returns:
            Authentication token
        """
        # Implementation here
        return "token"
    
    def validate_token(self, token):
        """Validate authentication token (REQ-001)"""
        return True

def get_user_profile(user_id):
    """
    Get user profile information (REQ-002).
    
    Args:
        user_id: Unique user identifier
        
    Returns:
        User profile data
    """
    return {"id": user_id, "name": "User"}
''')
    
    # Create test file
    test_file = test_dir / "test_auth.py"
    test_file.write_text('''
"""Tests for authentication module"""

import pytest

def test_authenticate_user():
    """Test user authentication (REQ-001)"""
    from implementation.auth import UserAuthenticator
    
    auth = UserAuthenticator({})
    token = auth.authenticate_user("user", "pass")
    assert token is not None

def test_validate_token():
    """Test token validation for REQ-001"""
    from implementation.auth import UserAuthenticator
    
    auth = UserAuthenticator({})
    assert auth.validate_token("token")

class TestUserProfile:
    """Tests for user profile (REQ-002)"""
    
    def test_get_user_profile(self):
        """Test getting user profile"""
        from implementation.auth import get_user_profile
        
        profile = get_user_profile("123")
        assert profile["id"] == "123"
''')
    
    return {
        'impl_dir': impl_dir,
        'test_dir': test_dir,
        'impl_file': impl_file,
        'test_file': test_file,
    }


@pytest.fixture
def sample_specification():
    """Create a sample specification with requirements"""
    return Specification(
        id="SPEC-AUTH",
        title="Authentication System",
        version="1.0.0",
        type=SpecificationType.FEATURE,
        status=SpecificationStatus.DRAFT,
        summary="User authentication with OAuth 2.0",
        authors=["Developer"],
        requirements=[
            Requirement(
                id="REQ-001",
                description="User authentication with OAuth 2.0",
                priority=RequirementPriority.MUST_HAVE,
                rationale="Security is critical",
                acceptance_criteria=[
                    AcceptanceCriteria(
                        scenario="User authentication with OAuth 2.0",
                        given="User provides valid OAuth 2.0 credentials",
                        when="User attempts to authenticate",
                        then="System SHALL authenticate user and return token"
                    ),
                    AcceptanceCriteria(
                        scenario="Token validation",
                        given="User has authentication token",
                        when="System validates the token",
                        then="System SHALL confirm token validity"
                    ),
                ]
            ),
            Requirement(
                id="REQ-002",
                description="User profile management",
                priority=RequirementPriority.SHOULD_HAVE,
                rationale="Users need to view their profiles",
                acceptance_criteria=[
                    AcceptanceCriteria(
                        scenario="User profile retrieval",
                        given="User is authenticated",
                        when="User requests their profile",
                        then="System SHALL retrieve and return profile data"
                    ),
                ]
            ),
            Requirement(
                id="REQ-003",
                description="Password reset functionality",
                priority=RequirementPriority.COULD_HAVE,
                rationale="Users may forget passwords",
                acceptance_criteria=[
                    AcceptanceCriteria(
                        scenario="Password reset functionality",
                        given="User has forgotten password",
                        when="User requests password reset",
                        then="System SHALL send reset email"
                    ),
                ]
            ),
        ],
    )


@pytest.fixture
def verifier():
    """Create specification verifier instance"""
    return SpecificationVerifier()


class TestCodeAnalyzer:
    """Test CodeAnalyzer for AST parsing"""
    
    def test_parse_file_extracts_functions(self, temp_python_files, verifier):
        """Test parsing file extracts functions"""
        impl_file = temp_python_files['impl_file']
        
        elements = verifier.analyzer.parse_file(impl_file)
        
        # Should extract class and its methods, plus module function
        function_names = [elem.name for elem in elements if elem.type == CodeElementType.FUNCTION]
        assert 'get_user_profile' in function_names
    
    def test_parse_file_extracts_classes(self, temp_python_files, verifier):
        """Test parsing file extracts classes"""
        impl_file = temp_python_files['impl_file']
        
        elements = verifier.analyzer.parse_file(impl_file)
        
        class_names = [elem.name for elem in elements if elem.type == CodeElementType.CLASS]
        assert 'UserAuthenticator' in class_names
    
    def test_parse_file_extracts_methods(self, temp_python_files, verifier):
        """Test parsing file extracts class methods"""
        impl_file = temp_python_files['impl_file']
        
        elements = verifier.analyzer.parse_file(impl_file)
        
        methods = [elem for elem in elements if elem.type == CodeElementType.METHOD]
        method_names = [m.name for m in methods]
        
        assert 'authenticate_user' in method_names
        assert 'validate_token' in method_names
    
    def test_parse_file_extracts_docstrings(self, temp_python_files, verifier):
        """Test parsing extracts docstrings"""
        impl_file = temp_python_files['impl_file']
        
        elements = verifier.analyzer.parse_file(impl_file)
        
        class_elem = next(e for e in elements if e.name == 'UserAuthenticator')
        assert class_elem.docstring is not None
        assert 'OAuth 2.0' in class_elem.docstring
    
    def test_parse_file_extracts_requirement_refs(self, temp_python_files, verifier):
        """Test parsing extracts requirement references"""
        impl_file = temp_python_files['impl_file']
        
        elements = verifier.analyzer.parse_file(impl_file)
        
        # Class should reference REQ-001
        class_elem = next(e for e in elements if e.name == 'UserAuthenticator')
        assert 'REQ-001' in class_elem.requirement_refs
        
        # Method should also reference REQ-001
        method_elem = next(e for e in elements if e.name == 'authenticate_user')
        assert 'REQ-001' in method_elem.requirement_refs
    
    def test_parse_file_identifies_test_functions(self, temp_python_files, verifier):
        """Test parsing identifies test functions"""
        test_file = temp_python_files['test_file']
        
        elements = verifier.analyzer.parse_file(test_file)
        
        test_functions = [e for e in elements if e.is_test]
        assert len(test_functions) > 0
        
        test_names = [t.name for t in test_functions]
        assert 'test_authenticate_user' in test_names
    
    def test_parse_file_handles_syntax_errors(self, tmp_path, verifier):
        """Test parsing handles files with syntax errors"""
        bad_file = tmp_path / "bad.py"
        bad_file.write_text("def broken(\n  # Missing closing paren")
        
        # Should return empty list instead of raising exception
        elements = verifier.analyzer.parse_file(bad_file)
        assert elements == []


class TestRequirementMatcher:
    """Test RequirementMatcher for matching requirements to code"""
    
    def test_match_by_requirement_id(self, sample_specification, temp_python_files, verifier):
        """Test matching by explicit requirement ID reference"""
        impl_file = temp_python_files['impl_file']
        elements = verifier.analyzer.parse_file(impl_file)
        
        matches = verifier.matcher.match_requirements(
            sample_specification.requirements,
            elements
        )
        
        # REQ-001 should match multiple elements (class + methods)
        assert 'REQ-001' in matches
        assert len(matches['REQ-001']) > 0
        
        # REQ-002 should match get_user_profile function
        assert 'REQ-002' in matches
        assert len(matches['REQ-002']) > 0
    
    def test_match_by_keywords(self, sample_specification, temp_python_files, verifier):
        """Test matching by keywords in descriptions"""
        impl_file = temp_python_files['impl_file']
        elements = verifier.analyzer.parse_file(impl_file)
        
        matches = verifier.matcher.match_requirements(
            sample_specification.requirements,
            elements
        )
        
        # REQ-002 mentions "profile" which should match get_user_profile
        req002_matches = matches.get('REQ-002', [])
        match_names = [m.name for m in req002_matches]
        assert 'get_user_profile' in match_names
    
    def test_unmatched_requirement(self, sample_specification, temp_python_files, verifier):
        """Test requirement with no implementation"""
        impl_file = temp_python_files['impl_file']
        elements = verifier.analyzer.parse_file(impl_file)
        
        matches = verifier.matcher.match_requirements(
            sample_specification.requirements,
            elements
        )
        
        # REQ-003 (password reset) has no implementation
        assert 'REQ-003' in matches
        assert len(matches['REQ-003']) == 0
    
    def test_calculate_coverage(self, sample_specification, temp_python_files, verifier):
        """Test coverage calculation"""
        impl_file = temp_python_files['impl_file']
        elements = verifier.analyzer.parse_file(impl_file)
        
        matches = verifier.matcher.match_requirements(
            sample_specification.requirements,
            elements
        )
        
        coverage = verifier.matcher.calculate_coverage(
            sample_specification.requirements,
            matches
        )
        
        # 2 out of 3 requirements implemented = 66.7%
        assert 60 <= coverage <= 70


class TestSpecificationVerifier:
    """Test main SpecificationVerifier functionality"""
    
    def test_verify_generates_report(self, sample_specification, temp_python_files, verifier):
        """Test verification generates comprehensive report"""
        impl_dir = temp_python_files['impl_dir']
        test_dir = temp_python_files['test_dir']
        
        report = verifier.verify(
            sample_specification,
            [impl_dir],
            [test_dir]
        )
        
        assert isinstance(report, VerificationReport)
        assert report.specification_id == "SPEC-AUTH"
        assert report.total_requirements == 3
    
    def test_verify_calculates_implementation_coverage(
        self, sample_specification, temp_python_files, verifier
    ):
        """Test verification calculates implementation coverage"""
        impl_dir = temp_python_files['impl_dir']
        
        report = verifier.verify(
            sample_specification,
            [impl_dir]
        )
        
        # 2 out of 3 requirements implemented
        assert report.implemented_requirements == 2
        assert 60 <= report.implementation_coverage <= 70
    
    def test_verify_calculates_test_coverage(
        self, sample_specification, temp_python_files, verifier
    ):
        """Test verification calculates test coverage"""
        impl_dir = temp_python_files['impl_dir']
        test_dir = temp_python_files['test_dir']
        
        report = verifier.verify(
            sample_specification,
            [impl_dir],
            [test_dir]
        )
        
        # REQ-001 and REQ-002 have tests
        assert report.tested_requirements >= 2
        assert report.test_coverage >= 60
    
    def test_verify_detects_missing_implementation(
        self, sample_specification, temp_python_files, verifier
    ):
        """Test verification detects missing implementations"""
        impl_dir = temp_python_files['impl_dir']
        
        report = verifier.verify(
            sample_specification,
            [impl_dir]
        )
        
        # Should have issue for REQ-003 (password reset)
        missing_issues = [
            i for i in report.issues
            if i.category == VerificationCategory.MISSING_IMPLEMENTATION
            and i.requirement_id == 'REQ-003'
        ]
        assert len(missing_issues) > 0
    
    def test_verify_detects_missing_tests(
        self, sample_specification, temp_python_files, verifier
    ):
        """Test verification detects missing tests for critical requirements"""
        impl_dir = temp_python_files['impl_dir']
        # Don't provide test_dir to simulate missing tests
        
        report = verifier.verify(
            sample_specification,
            [impl_dir]
        )
        
        # REQ-001 is critical and should have test warning if tests not found
        # (depends on whether tests are extracted from impl_dir)
        assert len(report.issues) > 0
    
    def test_verify_generates_requirement_coverage(
        self, sample_specification, temp_python_files, verifier
    ):
        """Test verification generates detailed requirement coverage"""
        impl_dir = temp_python_files['impl_dir']
        test_dir = temp_python_files['test_dir']
        
        report = verifier.verify(
            sample_specification,
            [impl_dir],
            [test_dir]
        )
        
        assert len(report.requirement_coverage) == 3
        
        # REQ-001 should be implemented
        req001_cov = next(c for c in report.requirement_coverage if c.requirement_id == 'REQ-001')
        assert req001_cov.is_implemented
        assert len(req001_cov.code_elements) > 0
    
    def test_verify_passes_with_good_coverage(self, temp_python_files, verifier):
        """Test verification passes with adequate coverage"""
        # Create spec with only implemented requirements
        spec = Specification(
            id="SPEC-SIMPLE",
            title="Simple Spec",
            version="1.0.0",
            type=SpecificationType.FEATURE,
            status=SpecificationStatus.DRAFT,
            summary="Simple specification",
            authors=["Developer"],
            requirements=[
                Requirement(
                    id="REQ-001",
                    description="User authentication with OAuth 2.0",
                    priority=RequirementPriority.MUST_HAVE,
                    rationale="Security",
                    acceptance_criteria=[
                        AcceptanceCriteria(
                            scenario="User authentication",
                            given="User provides credentials",
                            when="User authenticates",
                            then="System authenticates user"
                        ),
                    ]
                ),
                Requirement(
                    id="REQ-002",
                    description="User profile management",
                    priority=RequirementPriority.SHOULD_HAVE,
                    rationale="Profile viewing",
                    acceptance_criteria=[
                        AcceptanceCriteria(
                            scenario="Get user profile",
                            given="User is authenticated",
                            when="User requests profile",
                            then="System returns profile"
                        ),
                    ]
                ),
            ],
        )
        
        impl_dir = temp_python_files['impl_dir']
        test_dir = temp_python_files['test_dir']
        
        report = verifier.verify(spec, [impl_dir], [test_dir])
        
        # Should pass with 100% implementation and >60% test coverage
        assert report.implementation_coverage == 100.0
        assert report.test_coverage >= 60.0


class TestVerificationReport:
    """Test VerificationReport functionality"""
    
    def test_to_markdown_generates_report(self, sample_specification, temp_python_files, verifier):
        """Test report can be converted to markdown"""
        impl_dir = temp_python_files['impl_dir']
        
        report = verifier.verify(
            sample_specification,
            [impl_dir]
        )
        
        markdown = report.to_markdown()
        
        assert isinstance(markdown, str)
        assert "Verification Report" in markdown
        assert "Coverage Summary" in markdown
        assert "SPEC-AUTH" in markdown
    
    def test_to_markdown_includes_issues(self, sample_specification, temp_python_files, verifier):
        """Test markdown report includes verification issues"""
        impl_dir = temp_python_files['impl_dir']
        
        report = verifier.verify(
            sample_specification,
            [impl_dir]
        )
        
        markdown = report.to_markdown()
        
        if report.issues:
            assert "Verification Issues" in markdown
            # Should mention REQ-003 as missing
            assert "REQ-003" in markdown
    
    def test_to_markdown_includes_requirement_details(
        self, sample_specification, temp_python_files, verifier
    ):
        """Test markdown report includes requirement coverage details"""
        impl_dir = temp_python_files['impl_dir']
        
        report = verifier.verify(
            sample_specification,
            [impl_dir]
        )
        
        markdown = report.to_markdown()
        
        assert "Requirement Coverage Details" in markdown
        assert "REQ-001" in markdown
        assert "REQ-002" in markdown
    
    def test_has_errors_property(self, sample_specification, temp_python_files, verifier):
        """Test has_errors property"""
        impl_dir = temp_python_files['impl_dir']
        
        report = verifier.verify(
            sample_specification,
            [impl_dir]
        )
        
        # Will have errors if critical requirements missing
        # REQ-001 is critical and implemented, but REQ-003 might be critical
        assert isinstance(report.has_errors, bool)
    
    def test_has_warnings_property(self, sample_specification, temp_python_files, verifier):
        """Test has_warnings property"""
        impl_dir = temp_python_files['impl_dir']
        
        report = verifier.verify(
            sample_specification,
            [impl_dir]
        )
        
        # Should have warnings for missing implementations
        assert report.has_warnings
    
    def test_to_dict_conversion(self, sample_specification, temp_python_files, verifier):
        """Test report can be converted to dictionary"""
        impl_dir = temp_python_files['impl_dir']
        
        report = verifier.verify(
            sample_specification,
            [impl_dir]
        )
        
        data = report.to_dict()
        
        assert isinstance(data, dict)
        assert 'specification_id' in data
        assert 'implementation_coverage' in data
        assert 'requirement_coverage' in data


class TestCodeElement:
    """Test CodeElement model"""
    
    def test_str_representation_function(self):
        """Test string representation of function"""
        elem = CodeElement(
            name="my_function",
            type=CodeElementType.FUNCTION,
            file_path="/path/to/file.py",
            line_number=10,
        )
        
        assert str(elem) == "my_function"
    
    def test_str_representation_method(self):
        """Test string representation of method"""
        elem = CodeElement(
            name="my_method",
            type=CodeElementType.METHOD,
            file_path="/path/to/file.py",
            line_number=20,
            parent_class="MyClass",
        )
        
        assert str(elem) == "MyClass.my_method"


class TestRequirementCoverage:
    """Test RequirementCoverage model"""
    
    def test_creates_coverage_with_defaults(self):
        """Test creating coverage with default values"""
        coverage = RequirementCoverage(
            requirement_id="REQ-001",
            requirement_description="Test requirement",
            priority="must_have",
        )
        
        assert coverage.requirement_id == "REQ-001"
        assert coverage.code_elements == []
        assert coverage.test_elements == []
        assert coverage.coverage_percentage == 0.0
        assert not coverage.is_implemented
        assert not coverage.is_tested
