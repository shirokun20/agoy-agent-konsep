# 🏛️ Constitutional Framework Commands

## Overview

Constitutional Framework commands help you establish and maintain project governance, principles, and compliance standards. These commands enable you to create a "project constitution" that defines how your project should be developed and maintained.

---

## Commands

### `/agoy.constitution.create`

**Purpose:** Create a new project constitution with governance principles

**Parameters:**
- `--template <type>` - Constitution template (startup|enterprise|opensource|custom)
- `--governance <model>` - Governance model (democratic|benevolent|committee)
- `--principles <list>` - Comma-separated core principles
- `--lang <code>` - Output language (id|en|es|ja)

**Usage Examples:**

```bash
# Create startup constitution with basic principles
/agoy.constitution.create --template=startup --governance=benevolent --lang=en

# Create enterprise constitution with specific principles
/agoy.constitution.create --template=enterprise --principles="test-first,code-review,documentation" --lang=id

# Create custom constitution
/agoy.constitution.create --template=custom --governance=committee --lang=en
```

**Output:**
- Creates `agoy-constitution.yaml` or `agoy-constitution.md` in project root
- Includes: project name, governance model, core principles, quality gates, compliance rules

---

### `/agoy.constitution.update`

**Purpose:** Update existing constitution principles or governance model

**Parameters:**
- `--add-principle <text>` - Add new principle
- `--remove-principle <name>` - Remove existing principle
- `--governance <model>` - Change governance model
- `--quality-gate <name>` - Add quality gate

**Usage Examples:**

```bash
# Add new principle
/agoy.constitution.update --add-principle="All APIs must be versioned"

# Change governance model
/agoy.constitution.update --governance=democratic

# Add quality gate
/agoy.constitution.update --quality-gate="80% test coverage required"
```

---

### `/agoy.constitution.validate`

**Purpose:** Check project compliance with constitution

**Parameters:**
- `--scope <level>` - Validation scope (full|specs|changes|code)
- `--strict` - Enable strict compliance checking
- `--report` - Generate detailed compliance report
- `--fix` - Auto-fix violations where possible

**Usage Examples:**

```bash
# Quick validation
/agoy.constitution.validate

# Full strict validation with report
/agoy.constitution.validate --scope=full --strict --report

# Validate changes only
/agoy.constitution.validate --scope=changes --report
```

**Output:**
- Compliance status (✅ Compliant / ⚠️ Warnings / ❌ Violations)
- List of violations with locations
- Recommendations for fixes
- Compliance percentage

---

### `/agoy.constitution.show`

**Purpose:** Display current constitution details

**Parameters:**
- `--format <type>` - Output format (table|json|yaml|markdown)
- `--section <name>` - Show specific section only

**Usage Examples:**

```bash
# Show full constitution
/agoy.constitution.show

# Show as JSON
/agoy.constitution.show --format=json

# Show principles only
/agoy.constitution.show --section=principles
```

---

### `/agoy.constitution.enforce`

**Purpose:** Apply governance rules and enable compliance checking

**Parameters:**
- `--mode <level>` - Enforcement mode (advisory|warning|blocking)
- `--auto-fix` - Automatically fix violations
- `--notify <channel>` - Notification channel for violations

**Usage Examples:**

```bash
# Enable enforcement in warning mode
/agoy.constitution.enforce --mode=warning

# Block commits that violate constitution
/agoy.constitution.enforce --mode=blocking

# Advisory mode with auto-fix
/agoy.constitution.enforce --mode=advisory --auto-fix
```

---

### `/agoy.constitution.export`

**Purpose:** Export constitution to different formats

**Parameters:**
- `--format <type>` - Export format (pdf|html|markdown|json|yaml)
- `--output <path>` - Output file path
- `--template <name>` - Export template style

**Usage Examples:**

```bash
# Export to PDF
/agoy.constitution.export --format=pdf --output=docs/constitution.pdf

# Export to HTML with custom template
/agoy.constitution.export --format=html --template=modern --output=constitution.html

# Export to YAML
/agoy.constitution.export --format=yaml --output=constitution.yaml
```

---

### `/agoy.constitution.import`

**Purpose:** Import constitution from file

**Parameters:**
- `--file <path>` - Path to constitution file
- `--merge` - Merge with existing constitution
- `--overwrite` - Overwrite existing constitution

**Usage Examples:**

```bash
# Import new constitution
/agoy.constitution.import --file=constitution.yaml

# Merge with existing
/agoy.constitution.import --file=new-principles.yaml --merge

# Force overwrite
/agoy.constitution.import --file=constitution.yaml --overwrite
```

---

## Best Practices

### 1. Start Simple
Begin with 3-5 core principles that are specific and measurable:
```yaml
principles:
  - "All code must have unit tests"
  - "Code review required before merge"
  - "Documentation updated with code changes"
```

### 2. Choose Appropriate Governance
- **Benevolent**: Single maintainer makes final decisions (good for small teams)
- **Democratic**: Team votes on major decisions (good for medium teams)
- **Committee**: Core team makes decisions (good for large organizations)

### 3. Define Clear Quality Gates
```yaml
quality_gates:
  constitution:
    - "Constitution file exists"
    - "At least 3 principles defined"
  specification:
    - "All requirements documented"
    - "Acceptance criteria defined"
```

### 4. Regular Validation
Run compliance checks regularly:
```bash
# In CI/CD pipeline
/agoy.constitution.validate --scope=full --strict
```

### 5. Evolve Your Constitution
Update principles as project matures:
```bash
# Add new principle as team grows
/agoy.constitution.update --add-principle="API versioning required"
```

---

## Common Use Cases

### Startup Project
```bash
# Quick setup for new project
/agoy.constitution.create --template=startup --governance=benevolent --lang=en
```

### Enterprise Project
```bash
# Comprehensive setup with strict compliance
/agoy.constitution.create --template=enterprise --governance=committee --lang=en
/agoy.constitution.enforce --mode=blocking
```

### Open Source Project
```bash
# Community-friendly constitution
/agoy.constitution.create --template=opensource --governance=democratic --lang=en
```

---

## Troubleshooting

### Constitution file not found
```bash
# Check project structure
/agoy.project.validate

# Recreate constitution
/agoy.constitution.create --template=startup
```

### Validation failures
```bash
# Get detailed report
/agoy.constitution.validate --scope=full --report

# Auto-fix violations
/agoy.constitution.validate --fix
```

### Import errors
```bash
# Validate file format first
cat constitution.yaml | yamllint

# Try merge instead of overwrite
/agoy.constitution.import --file=constitution.yaml --merge
```

---

## Related Commands

- `/agoy.project.init` - Initialize AGOY project structure
- `/agoy.workflow.init` - Initialize workflow with constitution
- `/agoy.quality.validate` - Validate quality including constitutional compliance
- `/agoy.change.propose` - Create change proposal (requires constitutional compliance)

---

**Version:** 3.0.0-beta  
**Last Updated:** 2025-11-11  
**Category:** Constitutional Framework
