# 🔧 AGOY Agent Troubleshooting Guide

**Type:** Problem-Solving Guide  
**Last Updated:** 2025-01-31

---

## 📖 Overview

This comprehensive troubleshooting guide helps you diagnose and fix common issues with AGOY Agent. Whether you're experiencing installation problems, workflow errors, or quality gate failures, you'll find solutions here.

### How to Use This Guide

1. **Identify Your Problem Category** (Installation, CLI, Workflow, etc.)
2. **Find Your Specific Issue** using the symptoms
3. **Follow the Solution Steps** in order
4. **Verify the Fix** using validation commands
5. **Prevent Future Issues** with recommended practices

---

## 🚨 Quick Diagnostics

Before diving into specific issues, run these commands to diagnose your setup:

```bash
# Check AGOY version
agoy --version

# Check Python version
python --version

# Check installation
pip show agoy-agent

# Check project status
agoy status

# Run validation
agoy validate
```

---

## 📑 Table of Contents

- [Installation Issues](#installation-issues)
- [CLI Command Errors](#cli-command-errors)
- [Constitution Problems](#constitution-problems)
- [Change Management Issues](#change-management-issues)
- [Workflow Errors](#workflow-errors)
- [Quality Gate Failures](#quality-gate-failures)
- [Integration Issues](#integration-issues)
- [Performance Problems](#performance-problems)
- [Common Error Messages](#common-error-messages)

---

## Installation Issues

### Issue: `agoy: command not found`

**Symptoms:**
- Running `agoy` returns "command not found"
- Fresh installation doesn't work

**Diagnosis:**

```bash
# Check if agoy is installed
pip show agoy-agent

# Check PATH
echo $PATH
```

**Solution 1: Reinstall in Virtual Environment**

```bash
# Create virtual environment
python -m venv agoy-env

# Activate (macOS/Linux)
source agoy-env/bin/activate

# Activate (Windows)
agoy-env\Scripts\activate

# Install AGOY
pip install agoy-agent

# Verify
agoy --version
```

**Solution 2: Add pip Install Directory to PATH**

```bash
# Find pip install directory
python -m site --user-base

# Add to PATH (macOS/Linux - add to ~/.bashrc or ~/.zshrc)
export PATH="$PATH:$(python -m site --user-base)/bin"

# Reload shell
source ~/.zshrc  # or ~/.bashrc
```

**Solution 3: Use python -m**

```bash
# Run AGOY via python module
python -m agoy --version
python -m agoy status
```

**Verification:**

```bash
agoy --version
# Should show: AGOY Agent v3.0.0
```

---

### Issue: `ModuleNotFoundError: No module named 'agoy'`

**Symptoms:**
- Import errors when using AGOY
- Python can't find agoy module

**Diagnosis:**

```bash
# Check Python environment
which python
which pip

# List installed packages
pip list | grep agoy
```

**Solution: Ensure Correct Python Environment**

```bash
# Verify you're in the right environment
python -c "import sys; print(sys.executable)"

# Install in current Python environment
pip install --upgrade agoy-agent

# Verify installation
python -c "import agoy; print(agoy.__version__)"
```

**Common Cause:** Multiple Python installations

**Prevention:**
- Always use virtual environments
- Document your Python version in project README
- Use `python -m pip` instead of `pip` directly

---

### Issue: `Permission denied` during installation

**Symptoms:**
- Installation fails with permission errors
- "Access is denied" or "Permission denied" messages

**Solution:**

```bash
# Install for current user only (no sudo needed)
pip install --user agoy-agent

# Or use virtual environment (recommended)
python -m venv agoy-env
source agoy-env/bin/activate
pip install agoy-agent
```

**Prevention:**
- Never use `sudo pip install` on macOS/Linux
- Always use virtual environments for project dependencies

---

### Issue: `Failed to build wheels` or compilation errors

**Symptoms:**
- Installation fails during wheel building
- Errors mentioning gcc, compiler, or build tools

**Diagnosis:**

```bash
# Check Python version
python --version

# Ensure pip and setuptools are updated
pip install --upgrade pip setuptools wheel
```

**Solution:**

```bash
# Update build dependencies
pip install --upgrade pip setuptools wheel

# Try installation again
pip install agoy-agent

# If still failing, install dependencies first
pip install pyyaml jinja2 click rich
pip install agoy-agent
```

**Platform-Specific Solutions:**

**macOS:**
```bash
# Install Xcode Command Line Tools
xcode-select --install

# Install AGOY
pip install agoy-agent
```

**Ubuntu/Debian:**
```bash
# Install build essentials
sudo apt-get update
sudo apt-get install build-essential python3-dev

# Install AGOY
pip install agoy-agent
```

**Windows:**
```bash
# Install Visual C++ Build Tools from:
# https://visualstudio.microsoft.com/visual-cpp-build-tools/

# Then install AGOY
pip install agoy-agent
```

---

## CLI Command Errors

### Issue: `Error: Not an AGOY project`

**Symptoms:**
- Commands fail with "Not an AGOY project"
- No `.agoy/` directory found

**Diagnosis:**

```bash
# Check for .agoy directory
ls -la | grep .agoy

# Check current directory
pwd
```

**Solution:**

```bash
# Initialize AGOY in current directory
agoy init

# Or navigate to correct project directory
cd /path/to/your/project
agoy status
```

**Common Causes:**
- Running commands in wrong directory
- Project not initialized
- `.agoy/` directory deleted

**Prevention:**
- Always run AGOY commands from project root
- Don't delete `.agoy/` directory
- Add `.agoy/` to version control (except sensitive data)

---

### Issue: `Invalid command` or `Unknown command`

**Symptoms:**
- Command not recognized
- "Unknown command" error

**Diagnosis:**

```bash
# List available commands
agoy --help

# Check specific command help
agoy [command] --help
```

**Solution:**

Check command spelling and structure:

**Correct:**
```bash
agoy change propose --title="Feature"
agoy workflow status
agoy constitution validate
```

**Incorrect:**
```bash
agoy propose change  # Wrong order
agoy workflows       # Should be singular
agoy validate-constitution  # Wrong format
```

**Common Command Patterns:**

```bash
# Constitution
agoy constitution [validate|info|export]

# Changes
agoy change [propose|start|validate|complete|list]

# Workflow
agoy workflow [status|advance|complete|reset]

# General
agoy [init|status|validate|help]
```

---

### Issue: Required argument missing

**Symptoms:**
- "Missing option" or "Required argument" errors
- Command doesn't execute

**Example Error:**
```
Error: Missing option '--title' / '-t'
```

**Solution:**

Always provide required arguments:

```bash
# Check required arguments
agoy change propose --help

# Correct usage
agoy change propose --title="Add feature" --type=feature

# Alternative: Interactive mode
agoy change propose
# Will prompt for missing arguments
```

**Tip:** Use `--help` flag to see all required and optional arguments.

---

## Constitution Problems

### Issue: Constitution validation fails

**Symptoms:**
- `agoy constitution validate` returns errors
- Missing sections or invalid structure

**Common Errors:**

**Error 1: Missing required sections**

```
❌ Constitution Validation Failed

Missing sections:
  - Core Principles
  - Development Rules
```

**Solution:**

```markdown
# Ensure your constitution has all required sections:

# Project Constitution

## Core Principles

### I. First Principle
Description...

## Development Rules

### Code Quality
- Rule 1
- Rule 2

## Quality Gates

### Pre-Implementation
- [ ] Check 1
```

**Error 2: Invalid principle format**

**Problem:**
```markdown
## Core Principles

Principle 1: API First  # Wrong format
Principle 2: Testing   # Wrong format
```

**Solution:**
```markdown
## Core Principles

### I. API First Development
Description of the principle...

### II. Test Coverage Requirement
Description of the principle...
```

**Error 3: Empty sections**

**Diagnosis:**

```bash
# Validate with verbose output
agoy constitution validate --verbose
```

**Solution:**

Ensure all sections have content:

```markdown
## Development Rules

### Code Quality
- Use TypeScript
- Follow ESLint rules
- Maximum function length: 50 lines

### Testing
- 80% minimum coverage
- Unit tests required
- Integration tests for APIs
```

**Verification:**

```bash
agoy constitution validate
# Should show: ✅ Constitution Validation: PASS
```

---

### Issue: Constitution not being enforced

**Symptoms:**
- Changes pass validation despite violating constitution
- Quality gates not checking constitutional rules

**Diagnosis:**

```bash
# Check quality gate configuration
cat .agoy/config.json

# Check if constitutional enforcement is enabled
agoy status
```

**Solution:**

Enable constitutional enforcement:

```bash
# Edit .agoy/config.json
{
  "constitutional_enforcement": true,
  "quality_gates": {
    "enabled": true,
    "constitution_validation": true
  }
}
```

**Verify enforcement:**

```bash
# Try to complete a change that violates constitution
agoy change validate [change-name]
# Should fail if rules violated
```

---

### Issue: Constitutional changes not taking effect

**Symptoms:**
- Modified constitution
- Old rules still being enforced

**Solution:**

```bash
# Reload constitution
agoy constitution reload

# Or restart AGOY daemon if running
agoy daemon restart

# Validate new constitution
agoy constitution validate
```

**Common Cause:** Cached configuration

**Prevention:**
- Always validate after constitutional changes
- Document constitution version in file
- Communicate changes to team

---

## Change Management Issues

### Issue: Cannot create change proposal

**Symptoms:**
- `agoy change propose` fails
- "Invalid change" errors

**Diagnosis:**

```bash
# Check change management status
agoy change list

# Check for existing changes with same name
ls agoy-changes/
```

**Common Errors:**

**Error 1: Change name conflict**

```
Error: Change 'add-feature' already exists
```

**Solution:**
```bash
# Use different name
agoy change propose --title="Add feature v2" --type=feature

# Or remove old change
rm -rf agoy-changes/add-feature
```

**Error 2: Invalid change type**

```
Error: Invalid type 'enhancement'. Must be: feature, fix, refactor, docs, test
```

**Solution:**
```bash
# Use valid change type
agoy change propose --title="Add feature" --type=feature
```

**Error 3: Missing required fields**

**Solution:**
```bash
# Provide all required information
agoy change propose \
  --title="Add user authentication" \
  --type=feature \
  --description="Implement JWT-based auth" \
  --affected-specs="api,auth"
```

---

### Issue: Change validation fails

**Symptoms:**
- `agoy change validate` returns errors
- Change cannot be completed

**Diagnosis:**

```bash
# Run validation with verbose output
agoy change validate [change-name] --verbose

# Check change status
agoy change status [change-name]
```

**Common Failures:**

**Failure 1: Incomplete tasks**

```
❌ Validation Failed

Tasks incomplete: 3/10 (30%)
  - [ ] Write tests
  - [ ] Update documentation
  - [ ] Add examples
```

**Solution:**

Complete all tasks in `agoy-changes/[change-name]/tasks.md`:

```markdown
## Tasks

- [x] Implement feature
- [x] Write tests          ← Mark complete
- [x] Update documentation ← Mark complete
- [x] Add examples        ← Mark complete
```

**Failure 2: Specification not updated**

```
❌ Validation Failed

Constitutional requirement: API-First Development
  ✗ Specification not updated for affected APIs
```

**Solution:**

Update relevant specifications:

```bash
# Update API spec
vim agoy-specs/api/spec.md

# Add new endpoint documentation
# Include: method, URL, params, responses

# Validate again
agoy change validate [change-name]
```

**Failure 3: Quality gate failure**

```
❌ Quality Gate Failed

Test Coverage: 65% (required: 80%)
Constitutional Compliance: FAIL
```

**Solution:**

```bash
# Run tests and check coverage
pytest --cov=. --cov-report=term

# Add more tests to reach 80% coverage
# Verify constitutional compliance

# Validate again
agoy change validate [change-name]
```

---

### Issue: Change stuck in transition

**Symptoms:**
- Change won't advance to next state
- "Invalid state transition" errors

**Diagnosis:**

```bash
# Check current state
agoy change status [change-name]

# View state history
cat agoy-changes/[change-name]/.state-history.json
```

**Solution:**

```bash
# Reset change state
agoy change reset [change-name]

# Or force state transition (use carefully)
agoy change force-state [change-name] --state=in-progress
```

**Prevention:**
- Follow proper change workflow
- Don't manually edit state files
- Complete all validations before advancing

---

## Workflow Errors

### Issue: Cannot advance workflow phase

**Symptoms:**
- `agoy workflow advance` fails
- "Quality gate not passed" errors

**Diagnosis:**

```bash
# Check current workflow status
agoy workflow status

# Check quality gates
agoy workflow gates
```

**Common Blockers:**

**Blocker 1: Quality gates not passed**

```
❌ Cannot Advance

Quality Gates Failed:
  ✗ Test coverage below 80%
  ✗ Specification incomplete
  ✓ Code review approved
```

**Solution:**

Address each failed gate:

```bash
# Increase test coverage
pytest --cov=. --cov-report=html
# Add tests until coverage ≥ 80%

# Complete specifications
vim agoy-specs/[spec-name]/spec.md
# Fill in missing sections

# Verify gates pass
agoy workflow gates

# Advance workflow
agoy workflow advance
```

**Blocker 2: Previous phase incomplete**

```
❌ Cannot Advance

Current phase: Implementation
Status: 65% complete

Remaining tasks:
  - Feature implementation
  - Unit tests
```

**Solution:**

Complete current phase before advancing:

```bash
# List incomplete tasks
agoy workflow tasks

# Complete tasks
# ...

# Mark phase complete
agoy workflow complete-phase

# Advance
agoy workflow advance
```

---

### Issue: Workflow stuck or frozen

**Symptoms:**
- Workflow won't advance or reset
- Commands hang or timeout

**Diagnosis:**

```bash
# Check workflow state
cat .agoy/workflow-state.json

# Check for locks
ls -la .agoy/*.lock
```

**Solution:**

```bash
# Remove stale locks
rm .agoy/*.lock

# Reset workflow
agoy workflow reset

# Reinitialize if needed
agoy workflow init
```

**Prevention:**
- Don't kill AGOY processes abruptly
- Don't manually edit state files
- Use proper shutdown commands

---

### Issue: Quality gates not triggering

**Symptoms:**
- Workflow advances without quality checks
- Gates always pass

**Diagnosis:**

```bash
# Check quality gate configuration
agoy workflow gates --config

# Verify gates are enabled
cat .agoy/config.json | grep quality_gates
```

**Solution:**

Enable quality gates in configuration:

```json
{
  "quality_gates": {
    "enabled": true,
    "strict_mode": true,
    "gates": {
      "constitution": {
        "enabled": true,
        "blocking": true
      },
      "testing": {
        "enabled": true,
        "blocking": true,
        "coverage_threshold": 80
      },
      "review": {
        "enabled": true,
        "blocking": false,
        "required_approvals": 1
      }
    }
  }
}
```

**Verification:**

```bash
# Test quality gates
agoy workflow gates --test

# Should show gates being checked
```

---

## Quality Gate Failures

### Issue: Test coverage gate fails

**Symptoms:**
- "Test coverage below threshold" error
- Cannot complete workflow

**Diagnosis:**

```bash
# Check current coverage
pytest --cov=. --cov-report=term

# See detailed coverage
pytest --cov=. --cov-report=html
open htmlcov/index.html
```

**Solution:**

**Step 1: Identify uncovered code**

```bash
# Generate coverage report
pytest --cov=. --cov-report=term-missing

# Shows:
# file.py    75%    10-15, 20-25  ← Missing lines
```

**Step 2: Add tests for uncovered code**

```python
# Add tests for missing coverage
def test_uncovered_function():
    result = uncovered_function(input)
    assert result == expected
```

**Step 3: Verify coverage**

```bash
# Run tests again
pytest --cov=. --cov-report=term

# Should show ≥ 80% coverage
```

**Alternative: Adjust threshold (if justified)**

```json
{
  "quality_gates": {
    "testing": {
      "coverage_threshold": 75  // Lower if needed
    }
  }
}
```

**Documentation required:** Explain why lower threshold is acceptable.

---

### Issue: Constitution validation gate fails

**Symptoms:**
- "Constitutional violation" errors
- Changes blocked by constitutional rules

**Diagnosis:**

```bash
# Check which rule is violated
agoy constitution validate --verbose

# See specific violations
agoy change validate [change-name] --constitutional-check
```

**Common Violations:**

**Violation 1: API-First principle**

```
❌ Constitutional Violation

Principle: API-First Development
Requirement: API specification must exist before implementation
Found: Implementation without specification
```

**Solution:**

```bash
# Create API specification
mkdir -p agoy-specs/api
vim agoy-specs/api/spec.md

# Document API endpoints
# Include: methods, params, responses

# Validate again
agoy constitution validate
```

**Violation 2: Test coverage requirement**

```
❌ Constitutional Violation

Principle: Test Coverage Requirement
Requirement: Minimum 80% coverage
Found: 65% coverage
```

**Solution:**

Add tests until coverage threshold met (see previous section).

**Violation 3: Documentation requirement**

```
❌ Constitutional Violation

Principle: Documentation First
Requirement: Feature must be documented
Found: No documentation in specifications
```

**Solution:**

```bash
# Add documentation
vim agoy-specs/[feature-name]/spec.md

# Include:
# - Overview
# - Requirements
# - Implementation details
# - Examples
```

---

### Issue: Code review gate never completes

**Symptoms:**
- Review gate shows "pending"
- Cannot advance workflow

**Diagnosis:**

```bash
# Check review status
agoy workflow gates --show-review

# Check GitHub integration
agoy status --integration
```

**Solution:**

**Manual approval:**

```bash
# Manually approve review
agoy workflow approve-gate review --approver="reviewer-name"
```

**GitHub integration:**

```bash
# Configure GitHub integration
agoy config set integrations.github.enabled true
agoy config set integrations.github.token "your-token"

# Sync review status
agoy workflow sync-reviews
```

**Prevention:**
- Configure integrations before starting workflow
- Document approval process in constitution
- Use manual approval for small teams

---

## Integration Issues

### Issue: Git integration not working

**Symptoms:**
- AGOY can't detect git changes
- "Not a git repository" errors

**Diagnosis:**

```bash
# Check if git is initialized
git status

# Check AGOY git integration
agoy config get integrations.git.enabled
```

**Solution:**

```bash
# Initialize git if needed
git init

# Enable git integration in AGOY
agoy config set integrations.git.enabled true

# Verify integration
agoy status --integration
```

---

### Issue: CI/CD pipeline integration fails

**Symptoms:**
- AGOY commands fail in CI
- Validation doesn't run automatically

**Diagnosis:**

Check CI configuration:

**GitHub Actions:**
```yaml
# .github/workflows/agoy.yml
name: AGOY Validation

on: [push, pull_request]

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
      - run: pip install agoy-agent
      - run: agoy validate
```

**Solution:**

**Fix 1: Install dependencies**

```yaml
- run: pip install agoy-agent pyyaml jinja2
```

**Fix 2: Set up environment**

```yaml
- run: |
    agoy --version
    agoy status
    agoy validate
```

**Fix 3: Handle errors properly**

```yaml
- run: agoy validate || exit 1
```

---

### Issue: VS Code extension not working

**Symptoms:**
- AGOY commands not available in VS Code
- Extension shows errors

**Solution:**

```bash
# Install VS Code extension
code --install-extension agoy-agent.agoy-vscode

# Restart VS Code

# Configure extension settings
# Settings → Extensions → AGOY Agent
# Set: agoy.path = "path/to/agoy"
```

**Alternative: Use Command Palette**

```
Cmd+Shift+P → "AGOY: Validate Project"
```

---

## Performance Problems

### Issue: AGOY commands are slow

**Symptoms:**
- Commands take >5 seconds
- Validation times out

**Diagnosis:**

```bash
# Run with timing
time agoy validate

# Check project size
du -sh .

# Check number of files
find . -type f | wc -l
```

**Solutions:**

**Solution 1: Exclude unnecessary files**

Add to `.agoy/config.json`:

```json
{
  "exclude_patterns": [
    "node_modules/",
    "venv/",
    "__pycache__/",
    "*.pyc",
    ".git/",
    "dist/",
    "build/"
  ]
}
```

**Solution 2: Use caching**

```bash
# Enable caching
agoy config set cache.enabled true
agoy config set cache.ttl 3600

# Clear cache if stale
agoy cache clear
```

**Solution 3: Optimize validation**

```bash
# Validate only changed files
agoy validate --changed-only

# Skip expensive checks
agoy validate --skip-tests
```

---

### Issue: High memory usage

**Symptoms:**
- AGOY process uses excessive memory
- System slows down during validation

**Solution:**

```bash
# Limit memory usage
agoy config set performance.max_memory_mb 512

# Process files in batches
agoy config set performance.batch_size 50

# Disable analytics if not needed
agoy config set analytics.enabled false
```

---

## Common Error Messages

### `ValueError: Invalid configuration`

**Cause:** Malformed `.agoy/config.json`

**Solution:**

```bash
# Validate JSON syntax
cat .agoy/config.json | python -m json.tool

# Or regenerate config
mv .agoy/config.json .agoy/config.json.backup
agoy init --reconfigure
```

---

### `FileNotFoundError: constitution not found`

**Cause:** Missing `agoy-constitution.md`

**Solution:**

```bash
# Generate new constitution
agoy constitution create

# Or restore from backup
git checkout agoy-constitution.md
```

---

### `RuntimeError: Workflow state corrupted`

**Cause:** State file corrupted or manually edited

**Solution:**

```bash
# Backup current state
cp .agoy/workflow-state.json .agoy/workflow-state.json.backup

# Reset workflow
agoy workflow reset

# Or restore from git
git checkout .agoy/workflow-state.json
```

---

### `PermissionError: Cannot write to .agoy/`

**Cause:** Permission issues

**Solution:**

```bash
# Fix permissions
chmod -R u+rw .agoy/

# Verify
ls -la .agoy/
```

---

## 🛡️ Prevention Best Practices

### 1. Use Virtual Environments

```bash
# Always create virtual environment
python -m venv agoy-env
source agoy-env/bin/activate
pip install agoy-agent
```

### 2. Version Control

```bash
# Add to .gitignore
.agoy/cache/
.agoy/*.lock
__pycache__/

# Keep in version control
.agoy/config.json
agoy-constitution.md
agoy-project.md
agoy-specs/
agoy-changes/
```

### 3. Regular Validation

```bash
# Validate frequently
agoy validate

# Add pre-commit hook
# .git/hooks/pre-commit
#!/bin/bash
agoy validate || exit 1
```

### 4. Document Configuration

```markdown
# README.md

## AGOY Setup

- Python 3.8+
- AGOY Agent v3.0
- Virtual environment required

## Validation

Run `agoy validate` before committing.
```

### 5. Monitor Performance

```bash
# Check project health
agoy health

# View metrics
agoy metrics

# Analyze bottlenecks
agoy analyze --performance
```

---

## 🆘 Getting Help

### Still Stuck?

1. **Check Documentation**
   - [Getting Started Tutorial](../tutorials/getting-started.md)
   - [FAQ](../../guides/FAQ.md)

2. **Search Issues**
   - [GitHub Issues](https://github.com/agoy/agoy-agent/issues)

3. **Ask Community**
   - [Discussions](https://github.com/agoy/agoy-agent/discussions)

4. **Report Bug**
   - [File Issue](https://github.com/agoy/agoy-agent/issues/new)

### Diagnostic Report

When reporting issues, include:

```bash
# Generate diagnostic report
agoy diagnose --output=agoy-report.txt

# Include:
# - AGOY version
# - Python version
# - OS and environment
# - Error messages
# - Steps to reproduce
```

---

**Guide Version:** 1.0  
**Last Updated:** 2025-01-31  
**Covers:** AGOY Agent v3.0+
