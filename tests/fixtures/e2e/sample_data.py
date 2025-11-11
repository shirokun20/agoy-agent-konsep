"""
E2E Test Fixtures

Sample data and configurations for end-to-end testing.
"""

# Sample project configurations
SAMPLE_PROJECTS = {
    "web_app": {
        "name": "E-commerce Platform",
        "type": "web",
        "languages": ["python", "javascript", "typescript"],
        "frameworks": ["django", "react"],
        "description": "Full-stack e-commerce application"
    },
    "microservices": {
        "name": "Payment System",
        "type": "backend",
        "languages": ["java", "python"],
        "frameworks": ["spring-boot", "fastapi"],
        "description": "Microservices-based payment processing"
    },
    "mobile_app": {
        "name": "Social Media App",
        "type": "mobile",
        "languages": ["kotlin", "swift"],
        "frameworks": ["android", "ios"],
        "description": "Cross-platform social media application"
    }
}

# Sample specifications
SAMPLE_SPECIFICATIONS = {
    "user_authentication": """# User Authentication Specification

## Overview
Implement secure user authentication system.

## Requirements
- User registration with email verification
- Secure password hashing (bcrypt)
- JWT token-based authentication
- Session management
- Password reset functionality

## Acceptance Criteria
- Users can register with email and password
- Passwords are hashed before storage
- Login returns JWT token
- Protected routes validate tokens
- Tokens expire after configurable time
- Users can reset forgotten passwords

## Security Considerations
- Use HTTPS for all auth endpoints
- Implement rate limiting
- Log authentication attempts
- Use secure password requirements
""",
    
    "payment_gateway": """# Payment Gateway Specification

## Overview
Integrate payment processing capability.

## Requirements
- Support multiple payment methods (credit card, PayPal)
- PCI DSS compliance
- Transaction history
- Refund capability
- Webhook notifications

## Acceptance Criteria
- Users can securely enter payment information
- Transactions are processed securely
- Payment status is tracked
- Refunds can be issued
- Failed payments are handled gracefully

## Integration Points
- Stripe API
- PayPal SDK
- Database for transaction records
""",
    
    "api_documentation": """# API Documentation Specification

## Overview
Comprehensive API documentation for all endpoints.

## Requirements
- OpenAPI 3.0 specification
- Interactive API explorer
- Code examples in multiple languages
- Authentication documentation
- Rate limiting documentation

## Acceptance Criteria
- All endpoints documented
- Request/response schemas defined
- Error codes documented
- Examples provided
- Interactive testing available
"""
}

# Sample change proposals
SAMPLE_CHANGES = {
    "add_payment": {
        "title": "Add Payment Gateway Integration",
        "type": "feature",
        "impact": "high",
        "description": "Integrate Stripe for payment processing",
        "affected_specs": ["payment_gateway"],
        "breaking_changes": False
    },
    
    "fix_auth_bug": {
        "title": "Fix Session Timeout Bug",
        "type": "bugfix",
        "impact": "medium",
        "description": "Users getting logged out prematurely",
        "affected_specs": ["user_authentication"],
        "breaking_changes": False
    },
    
    "refactor_database": {
        "title": "Refactor Database Layer",
        "type": "refactor",
        "impact": "high",
        "description": "Extract database logic to separate module",
        "affected_specs": ["data_layer"],
        "breaking_changes": True
    },
    
    "update_api": {
        "title": "Update API to v2",
        "type": "architecture",
        "impact": "breaking",
        "description": "Major API version upgrade with breaking changes",
        "affected_specs": ["api_documentation"],
        "breaking_changes": True
    }
}

# Sample constitution principles
SAMPLE_PRINCIPLES = [
    {
        "title": "Test-First Development",
        "description": "All code must have tests written before implementation",
        "category": "development_process",
        "compliance_level": "mandatory",
        "rationale": "Ensure code quality and prevent regressions",
        "examples": ["Write unit tests first", "Aim for 80%+ coverage"],
        "validation_rules": ["Check test coverage reports"]
    },
    {
        "title": "API-First Design",
        "description": "Design API contracts before implementation",
        "category": "technical_standards",
        "compliance_level": "mandatory",
        "rationale": "Enable parallel development and clear contracts",
        "examples": ["Create OpenAPI spec first", "Review API design"],
        "validation_rules": ["Check for API documentation"]
    },
    {
        "title": "Security by Default",
        "description": "Security must be built-in, not added later",
        "category": "security",
        "compliance_level": "mandatory",
        "rationale": "Protect user data and prevent breaches",
        "examples": ["Use HTTPS", "Validate all inputs"],
        "validation_rules": ["Run security scans"]
    },
    {
        "title": "Code Review Required",
        "description": "All code must be reviewed before merging",
        "category": "quality_assurance",
        "compliance_level": "mandatory",
        "rationale": "Maintain code quality and share knowledge",
        "examples": ["At least one approval required", "Address all comments"],
        "validation_rules": ["Check PR approval status"]
    },
    {
        "title": "Documentation Updated",
        "description": "Documentation must be updated with code changes",
        "category": "development_process",
        "compliance_level": "mandatory",
        "rationale": "Keep documentation in sync with code",
        "examples": ["Update README", "Update API docs"],
        "validation_rules": ["Check for doc updates in PR"]
    }
]

# Sample quality gates
SAMPLE_QUALITY_GATES = {
    "planning": [
        "Requirements are clear and complete",
        "Acceptance criteria defined",
        "Technical design reviewed",
        "Dependencies identified"
    ],
    "implementation": [
        "Code follows style guidelines",
        "Tests written and passing",
        "Code review completed",
        "No critical security issues"
    ],
    "validation": [
        "All tests passing",
        "Code coverage >= 80%",
        "Documentation updated",
        "Performance requirements met"
    ]
}

# Sample workflow phases
WORKFLOW_PHASES = [
    "initialization",
    "constitution",
    "specification",
    "planning",
    "implementation",
    "validation",
    "deployment",
    "archive"
]

# Sample analytics data
SAMPLE_ANALYTICS = {
    "changes_by_type": {
        "feature": 15,
        "bugfix": 8,
        "refactor": 5,
        "architecture": 2
    },
    "changes_by_impact": {
        "low": 10,
        "medium": 12,
        "high": 7,
        "breaking": 1
    },
    "completion_times": {
        "feature": 7.5,  # days
        "bugfix": 2.3,
        "refactor": 5.8,
        "architecture": 14.2
    },
    "quality_metrics": {
        "test_coverage": 82.5,
        "code_quality_score": 8.7,
        "compliance_rate": 94.3
    }
}

# Sample template variables
SAMPLE_TEMPLATE_VARS = {
    "project_name": "Test Project",
    "author": "Test User",
    "version": "1.0.0",
    "programming_languages": ["Python", "JavaScript"],
    "frameworks": ["Django", "React"],
    "description": "Sample project for testing",
    "license": "MIT",
    "repository": "https://github.com/test/project"
}
