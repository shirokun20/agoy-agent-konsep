# 📋 Workflow Control Commands

## Overview

Workflow Control commands manage the multi-phase development workflow in AGOY Agent. They help you navigate through Constitution → Specification → Planning → Implementation → Validation → Archive phases with automated quality gates and progress tracking.

---

## Commands

### `/agoy.workflow.init`

**Purpose:** Initialize AGOY workflow for a project

**Parameters:**
- `--project-name <name>` - Project name
- `--start-phase <phase>` - Starting phase (default: constitution)
- `--template <type>` - Workflow template (agile|waterfall|custom)

**Usage Examples:**

```bash
# Initialize with defaults
/agoy.workflow.init --project-name="My App"

# Start from specification phase
/agoy.workflow.init --project-name="My App" --start-phase=specification

# Use agile workflow template
/agoy.workflow.init --project-name="My App" --template=agile
```

**Output:**
- Creates `.agoy/workflow/state.json`
- Initializes phase tracking
- Sets up quality gates
- Creates progress metrics

---

### `/agoy.workflow.status`

**Purpose:** Show current workflow phase and progress

**Parameters:**
- `--detail <level>` - Detail level (summary|detailed|full)
- `--format <type>` - Output format (table|json|markdown)

**Usage Examples:**

```bash
# Quick status
/agoy.workflow.status

# Detailed status
/agoy.workflow.status --detail=detailed

# JSON output for automation
/agoy.workflow.status --format=json
```

**Output:**
```
┌─────────────────────────────────────┐
│  🚀 Workflow Status                 │
├─────────────────────────────────────┤
│  Current Phase: Implementation      │
│  Progress: 65%                      │
│  Started: 2025-11-01                │
│  ETA: 2025-11-25                    │
├─────────────────────────────────────┤
│  Phase Breakdown:                   │
│  ✅ Constitution    (100%)          │
│  ✅ Specification   (100%)          │
│  ✅ Planning        (100%)          │
│  🔄 Implementation  (65%)           │
│  ⏳ Validation      (0%)            │
│  ⏳ Archive         (0%)            │
└─────────────────────────────────────┘
```

---

### `/agoy.workflow.next`

**Purpose:** Advance to next workflow phase

**Parameters:**
- `--force` - Skip quality gate validation
- `--skip-validation` - Skip phase validation
- `--reason <text>` - Reason for advancement

**Usage Examples:**

```bash
# Advance to next phase (with validation)
/agoy.workflow.next

# Force advance (skip quality gates)
/agoy.workflow.next --force --reason="Urgent release"

# Advance without validation
/agoy.workflow.next --skip-validation
```

**Behavior:**
- Validates current phase requirements
- Checks quality gates
- Updates phase progress
- Triggers phase-specific actions
- Creates phase transition log

---

### `/agoy.workflow.validate`

**Purpose:** Validate current phase requirements

**Parameters:**
- `--phase <name>` - Validate specific phase (default: current)
- `--fix` - Auto-fix issues where possible
- `--report` - Generate validation report

**Usage Examples:**

```bash
# Validate current phase
/agoy.workflow.validate

# Validate specific phase
/agoy.workflow.validate --phase=specification

# Validate with auto-fix
/agoy.workflow.validate --fix --report
```

**Output:**
```
Phase Validation: Implementation
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ Code quality standards met
✅ Test coverage adequate (85%)
✅ Documentation updated
⚠️  1 constitutional violation found
❌ 2 quality gate failures

Recommendations:
1. Fix constitutional violation in src/auth.py
2. Add missing integration tests
3. Update API documentation
```

---

### `/agoy.workflow.dashboard`

**Purpose:** Show interactive project dashboard

**Parameters:**
- `--view <type>` - Dashboard view (overview|detailed|progress|quality|timeline)
- `--refresh <seconds>` - Auto-refresh interval
- `--export <format>` - Export dashboard (png|pdf|html)

**Usage Examples:**

```bash
# Show overview dashboard
/agoy.workflow.dashboard

# Detailed view with auto-refresh
/agoy.workflow.dashboard --view=detailed --refresh=5

# Export to HTML
/agoy.workflow.dashboard --export=html
```

**Dashboard Views:**

**Overview:**
```
┌───────────────────────────────────────────────────┐
│  🚀 AGOY Project Dashboard                        │
├───────────────────────────────────────────────────┤
│  📊 Project: My Application                       │
│  Current Phase: Implementation (65%)              │
│  Health: ⚠️  Warning                              │
│                                                   │
│  🔄 Active Changes: 3                             │
│  • add-authentication    [████████  ] 80%        │
│  • refactor-database     [██████    ] 60%        │
│  • update-ui             [████      ] 40%        │
│                                                   │
│  📋 Quality Metrics                               │
│  Spec Coverage:  █████████░ 85%                  │
│  Test Coverage:  ████████░░ 78%                  │
│  Compliance:     █████████░ 92%                  │
│                                                   │
│  ⏱️  Timeline                                     │
│  Started:    2025-11-01                          │
│  Current:    2025-11-11 (Day 10/30)             │
│  ETA:        2025-11-25 (14 days remaining)     │
└───────────────────────────────────────────────────┘
```

---

## Workflow Phases

### 1. Constitution Phase
**Purpose:** Establish project governance and principles

**Entry Criteria:**
- Project initialized

**Exit Criteria:**
- Constitution file created
- Core principles defined (minimum 3)
- Governance model specified
- Quality gates defined

**Key Commands:**
```bash
/agoy.constitution.create --template=startup
/agoy.constitution.validate
/agoy.workflow.next
```

---

### 2. Specification Phase
**Purpose:** Define requirements and user stories

**Entry Criteria:**
- Constitution phase completed
- Constitution approved

**Exit Criteria:**
- All requirements documented
- Acceptance criteria defined
- Stakeholder approval obtained
- Constitutional compliance verified

**Key Commands:**
```bash
/agoy.spec.create --feature="User Authentication"
/agoy.spec.validate
/agoy.workflow.next
```

---

### 3. Planning Phase
**Purpose:** Create technical implementation plans

**Entry Criteria:**
- Specifications completed
- Requirements approved

**Exit Criteria:**
- Technical design complete
- Implementation plan detailed
- Resource allocation defined
- Risk analysis complete

**Key Commands:**
```bash
/agoy.change.propose --title="Add OAuth2"
/agoy.change.plan
/agoy.workflow.next
```

---

### 4. Implementation Phase
**Purpose:** Build features according to plans

**Entry Criteria:**
- Planning completed
- Change proposals approved

**Exit Criteria:**
- Code implemented
- Tests written and passing
- Documentation updated
- Code review completed

**Key Commands:**
```bash
/agoy.change.track --progress=50
/agoy.quality.validate
/agoy.workflow.next
```

---

### 5. Validation Phase
**Purpose:** Verify implementation against specifications

**Entry Criteria:**
- Implementation completed
- All tests passing

**Exit Criteria:**
- Spec compliance verified
- Quality gates passed
- Constitutional compliance confirmed
- Acceptance criteria met

**Key Commands:**
```bash
/agoy.spec.verify
/agoy.constitution.validate --strict
/agoy.workflow.next
```

---

### 6. Archive Phase
**Purpose:** Document and archive completed work

**Entry Criteria:**
- Validation passed
- All quality gates cleared

**Exit Criteria:**
- Changes archived
- Documentation finalized
- Metrics recorded
- Lessons learned documented

**Key Commands:**
```bash
/agoy.change.archive
/agoy.analytics.report
/agoy.workflow.init  # Start new cycle
```

---

## Best Practices

### 1. Validate Before Advancing
```bash
# Always check if ready for next phase
/agoy.workflow.validate
/agoy.workflow.next
```

### 2. Monitor Progress Regularly
```bash
# Check dashboard daily
/agoy.workflow.dashboard --view=overview

# Review quality metrics
/agoy.quality.metrics
```

### 3. Track Changes Within Phases
```bash
# Update change progress
/agoy.change.track --change="add-auth" --progress=75

# List active changes
/agoy.change.list --state=active
```

### 4. Document Phase Transitions
```bash
# Add reason when advancing
/agoy.workflow.next --reason="All acceptance criteria met"
```

### 5. Use Quality Gates
```bash
# Enforce quality gates
/agoy.quality.gates --enforce

# Review gate status
/agoy.quality.gates --status
```

---

## Common Use Cases

### Starting New Project
```bash
# Initialize project workflow
/agoy.project.init --name="My App"
/agoy.workflow.init --project-name="My App"

# Create constitution
/agoy.constitution.create --template=startup

# Check status
/agoy.workflow.status
```

### Mid-Project Status Check
```bash
# View dashboard
/agoy.workflow.dashboard --view=overview

# Validate current phase
/agoy.workflow.validate

# Check if ready to advance
/agoy.workflow.validate && /agoy.workflow.next
```

### Release Preparation
```bash
# Validate all phases
for phase in constitution specification planning implementation validation; do
  /agoy.workflow.validate --phase=$phase
done

# Generate reports
/agoy.analytics.report --format=pdf
```

---

## Troubleshooting

### Cannot advance to next phase
```bash
# Check what's blocking
/agoy.workflow.validate --report

# Fix issues or force advance
/agoy.workflow.next --force --reason="Explanation"
```

### Quality gate failures
```bash
# View gate requirements
/agoy.quality.gates --phase=current --detail

# Auto-fix where possible
/agoy.quality.validate --fix
```

### Lost workflow state
```bash
# Reinitialize workflow
/agoy.workflow.init --project-name="My App"

# Set current phase manually
/agoy.workflow.init --start-phase=implementation
```

---

## Integration

### With CI/CD
```yaml
# .github/workflows/quality.yml
name: Quality Gates
on: [push]
jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Validate Workflow Phase
        run: /agoy.workflow.validate
```

### With Git Hooks
```bash
# .git/hooks/pre-commit
#!/bin/bash
/agoy.workflow.validate || exit 1
```

---

## Related Commands

- `/agoy.project.init` - Initialize project structure
- `/agoy.quality.gates` - Manage quality gates
- `/agoy.change.track` - Track change progress
- `/agoy.analytics.dashboard` - View analytics
- `/agoy.constitution.validate` - Constitutional compliance

---

**Version:** 3.0.0-beta  
**Last Updated:** 2025-11-11  
**Category:** Workflow Control
