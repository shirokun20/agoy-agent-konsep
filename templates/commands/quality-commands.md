# ✅ Quality Assurance Commands

## Overview

Quality Assurance commands provide comprehensive quality validation, metrics tracking, and automated testing for your AGOY projects. They integrate with quality gates, constitutional compliance, and code coverage tools.

---

## Commands

### `/agoy.quality.validate`

**Purpose:** Run comprehensive quality validation

**Parameters:**
- `--scope <level>` - Validation scope (quick|standard|comprehensive)
- `--fix` - Auto-fix issues where possible
- `--report` - Generate detailed quality report
- `--threshold <percent>` - Minimum quality threshold (default: 80%)

**Usage Examples:**

```bash
# Quick validation
/agoy.quality.validate

# Comprehensive validation with report
/agoy.quality.validate --scope=comprehensive --report

# Auto-fix and validate
/agoy.quality.validate --fix --threshold=85
```

**Output:**
```
Quality Validation Report
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Overall Score: 87/100 ✅

📊 Category Scores:
  Code Quality:        92/100 ✅
  Test Coverage:       78/100 ⚠️
  Documentation:       85/100 ✅
  Constitutional:      95/100 ✅
  Security:           88/100 ✅

🔍 Issues Found: 12
  ❌ Critical:   0
  ⚠️  Warning:   5
  ℹ️  Info:      7

📋 Top Recommendations:
  1. Increase test coverage to 80%+ (currently 78%)
  2. Add docstrings to 3 public functions
  3. Update README with new features
```

---

### `/agoy.quality.gates`

**Purpose:** Check quality gates for workflow phases

**Parameters:**
- `--phase <name>` - Phase to check (default: current)
- `--list` - List all gates for phase
- `--status` - Show gate pass/fail status
- `--enforce` - Enable/disable gate enforcement

**Usage Examples:**

```bash
# Check current phase gates
/agoy.quality.gates

# List all gates for implementation phase
/agoy.quality.gates --phase=implementation --list

# Check gate status
/agoy.quality.gates --status

# Enforce quality gates
/agoy.quality.gates --enforce=true
```

**Output:**
```
Quality Gates: Implementation Phase
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Required Gates:
  ✅ Code quality standards met
  ✅ Test coverage adequate (78% ≥ 70%)
  ⚠️  Documentation completeness (85% < 90%)
  ✅ Spec compliance verified
  ❌ No critical security issues (1 found)

Status: ⚠️  Warning (4/5 gates passed)
Can proceed: Yes (non-blocking failures only)
```

---

### `/agoy.quality.metrics`

**Purpose:** Display quality metrics dashboard

**Parameters:**
- `--view <type>` - View type (summary|detailed|trends|comparison)
- `--format <format>` - Output format (table|json|chart)
- `--period <days>` - Time period for trends (default: 30)

**Usage Examples:**

```bash
# Summary metrics
/agoy.quality.metrics

# Detailed view
/agoy.quality.metrics --view=detailed

# Trend analysis for last 7 days
/agoy.quality.metrics --view=trends --period=7

# Export as JSON
/agoy.quality.metrics --format=json
```

**Output:**
```
┌─────────────────────────────────────────────┐
│  📊 Quality Metrics Dashboard               │
├─────────────────────────────────────────────┤
│  Code Quality                               │
│  Complexity:      ████████░░  8.2/10       │
│  Maintainability: █████████░  9.1/10       │
│  Reliability:     ████████░░  8.5/10       │
│                                             │
│  Test Coverage                              │
│  Unit Tests:      ████████░░  78%          │
│  Integration:     ██████░░░░  65%          │
│  E2E Tests:       █████░░░░░  52%          │
│                                             │
│  Documentation                              │
│  Code Comments:   ████████░░  82%          │
│  API Docs:        █████████░  90%          │
│  README:          ████████░░  85%          │
│                                             │
│  Compliance                                 │
│  Constitutional:  █████████░  92%          │
│  Security:        ████████░░  88%          │
│  Best Practices:  ████████░░  86%          │
└─────────────────────────────────────────────┘

Trend: ↗️  Improving (+5% this week)
```

---

### `/agoy.quality.test`

**Purpose:** Run automated quality tests

**Parameters:**
- `--type <test>` - Test type (unit|integration|e2e|all)
- `--coverage` - Generate coverage report
- `--fail-fast` - Stop on first failure
- `--parallel` - Run tests in parallel

**Usage Examples:**

```bash
# Run all tests
/agoy.quality.test --type=all

# Run unit tests with coverage
/agoy.quality.test --type=unit --coverage

# Fast parallel execution
/agoy.quality.test --parallel --fail-fast
```

**Output:**
```
Test Execution Report
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🧪 Tests Run: 247
✅ Passed:    242 (98%)
❌ Failed:    3   (1.2%)
⏭️  Skipped:  2   (0.8%)

⏱️  Duration: 12.4s

Coverage Summary:
  Lines:    78% (1,245 / 1,598)
  Branches: 72% (384 / 533)
  Functions: 85% (127 / 149)

Failed Tests:
  ❌ test_authentication_timeout
  ❌ test_database_connection_retry
  ❌ test_api_rate_limiting
```

---

### `/agoy.quality.report`

**Purpose:** Generate comprehensive quality assessment report

**Parameters:**
- `--format <type>` - Report format (pdf|html|markdown|json)
- `--output <path>` - Output file path
- `--include <sections>` - Sections to include (comma-separated)
- `--period <days>` - Historical period to analyze

**Usage Examples:**

```bash
# Generate PDF report
/agoy.quality.report --format=pdf --output=quality-report.pdf

# HTML report with specific sections
/agoy.quality.report --format=html --include="metrics,tests,compliance"

# Monthly report
/agoy.quality.report --period=30 --format=pdf
```

**Report Sections:**
1. **Executive Summary** - Overall quality score and trends
2. **Code Quality** - Complexity, maintainability, reliability metrics
3. **Test Coverage** - Unit, integration, E2E coverage details
4. **Documentation** - Completeness and quality of documentation
5. **Constitutional Compliance** - Adherence to project principles
6. **Security Analysis** - Vulnerability and security best practices
7. **Performance Metrics** - Build times, test execution, resource usage
8. **Recommendations** - Prioritized improvement suggestions
9. **Trend Analysis** - Historical quality trends
10. **Appendix** - Detailed findings and raw data

---

## Quality Categories

### 1. Code Quality
**Metrics:**
- Cyclomatic Complexity
- Code Duplication
- Maintainability Index
- Technical Debt Ratio

**Validation:**
```bash
# Check code quality
/agoy.quality.validate --scope=standard

# View complexity trends
/agoy.quality.metrics --view=trends
```

**Best Practices:**
- Keep functions under 50 lines
- Limit cyclomatic complexity to 10
- Avoid code duplication (DRY principle)
- Maintain clean architecture

---

### 2. Test Coverage
**Metrics:**
- Line Coverage
- Branch Coverage
- Function Coverage
- Mutation Score

**Validation:**
```bash
# Run tests with coverage
/agoy.quality.test --type=all --coverage

# Check coverage threshold
/agoy.quality.validate --threshold=80
```

**Best Practices:**
- Aim for 80%+ line coverage
- Cover critical paths with integration tests
- Write E2E tests for user workflows
- Use mutation testing for test quality

---

### 3. Documentation
**Metrics:**
- Code Comment Density
- API Documentation Coverage
- README Completeness
- Example Quality

**Validation:**
```bash
# Validate documentation
/agoy.quality.validate --scope=comprehensive

# Generate documentation report
/agoy.quality.report --include="documentation"
```

**Best Practices:**
- Document public APIs
- Maintain up-to-date README
- Include code examples
- Write clear commit messages

---

### 4. Constitutional Compliance
**Metrics:**
- Principle Adherence
- Governance Compliance
- Quality Gate Pass Rate
- Violation Count

**Validation:**
```bash
# Check constitutional compliance
/agoy.constitution.validate --strict

# Review violations
/agoy.quality.gates --status
```

**Best Practices:**
- Regular compliance checks
- Auto-fix violations when possible
- Update constitution as project evolves
- Enforce quality gates in CI/CD

---

### 5. Security
**Metrics:**
- Vulnerability Count
- Security Score
- Dependency Vulnerabilities
- Best Practices Adherence

**Validation:**
```bash
# Security validation
/agoy.quality.validate --scope=comprehensive

# Security-focused report
/agoy.quality.report --include="security"
```

**Best Practices:**
- Regular dependency updates
- SAST/DAST scanning
- Security code reviews
- Follow OWASP guidelines

---

## Integration Examples

### CI/CD Integration
```yaml
# .github/workflows/quality.yml
name: Quality Checks
on: [push, pull_request]

jobs:
  quality:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Run Quality Validation
        run: /agoy.quality.validate --scope=comprehensive --threshold=80
      
      - name: Check Quality Gates
        run: /agoy.quality.gates --status
      
      - name: Run Tests
        run: /agoy.quality.test --type=all --coverage
      
      - name: Generate Report
        if: always()
        run: /agoy.quality.report --format=html --output=quality-report.html
      
      - name: Upload Report
        if: always()
        uses: actions/upload-artifact@v2
        with:
          name: quality-report
          path: quality-report.html
```

### Pre-commit Hook
```bash
#!/bin/bash
# .git/hooks/pre-commit

echo "Running quality checks..."

# Quick validation
/agoy.quality.validate --scope=quick

if [ $? -ne 0 ]; then
  echo "❌ Quality validation failed. Commit aborted."
  echo "Run '/agoy.quality.validate --fix' to auto-fix issues."
  exit 1
fi

echo "✅ Quality checks passed!"
exit 0
```

### Daily Quality Report
```bash
#!/bin/bash
# scripts/daily-quality-check.sh

# Generate daily report
/agoy.quality.report \
  --format=pdf \
  --output=reports/quality-$(date +%Y-%m-%d).pdf \
  --period=7

# Send to team (optional)
# mail -s "Daily Quality Report" team@example.com < reports/quality-$(date +%Y-%m-%d).pdf
```

---

## Best Practices

### 1. Automate Quality Checks
```bash
# In CI/CD
/agoy.quality.validate --scope=comprehensive --fail-fast

# Pre-commit
/agoy.quality.validate --scope=quick --fix
```

### 2. Monitor Trends
```bash
# Weekly trend analysis
/agoy.quality.metrics --view=trends --period=7

# Compare with baseline
/agoy.quality.metrics --view=comparison
```

### 3. Set Realistic Thresholds
```bash
# Start with achievable threshold
/agoy.quality.validate --threshold=70

# Gradually increase
/agoy.quality.validate --threshold=80

# Target excellence
/agoy.quality.validate --threshold=90
```

### 4. Fix Issues Promptly
```bash
# Auto-fix where possible
/agoy.quality.validate --fix

# Review and fix manually
/agoy.quality.report --format=html
```

### 5. Regular Reporting
```bash
# Weekly reports
/agoy.quality.report --format=pdf --period=7

# Monthly reviews
/agoy.quality.report --format=pdf --period=30
```

---

## Troubleshooting

### Low test coverage
```bash
# Identify untested code
/agoy.quality.test --coverage --report

# Focus on critical paths first
# Add tests for high-risk areas
```

### Quality gate failures
```bash
# View detailed gate requirements
/agoy.quality.gates --list

# Check what's failing
/agoy.quality.gates --status

# Fix issues
/agoy.quality.validate --fix
```

### Slow test execution
```bash
# Run in parallel
/agoy.quality.test --parallel

# Run subset first
/agoy.quality.test --type=unit --fail-fast
```

---

## Related Commands

- `/agoy.workflow.validate` - Workflow phase validation
- `/agoy.constitution.validate` - Constitutional compliance
- `/agoy.analytics.metrics` - Analytics and trends
- `/agoy.spec.verify` - Specification verification

---

**Version:** 3.0.0-beta  
**Last Updated:** 2025-11-11  
**Category:** Quality Assurance
