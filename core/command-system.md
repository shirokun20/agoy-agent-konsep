# 🎯 AGOY Command System

**Version:** 3.0.0-beta  
**Purpose:** Language-agnostic command structure for universal AI assistant

> **📌 Design Note:** This documentation includes examples from multiple programming languages to demonstrate command versatility across different tech stacks. When generating user bundles, only selected language adapters are customized for specific projects.

> **🆕 Phase 3 Update:** Added Constitutional Framework, Change Management, Workflow Control, Quality Assurance, Analytics & Reporting, and Project Management commands.

---

## 📋 Command Structure

### Universal Format
```
/agoy.<category>.<action> [parameters]
```

**Components:**
- `agoy` - Command prefix (namespace identifier)
- `category` - Command group (constitution, change, workflow, quality, analytics, etc.)
- `action` - Specific operation within category
- `parameters` - Optional flags with values

**Example:**
```bash
/agoy.analisis.code --files="src/**/*.py" --depth=deep
/agoy.constitution.create --source="interactive" --review=yes
```

---

## 🗂️ Command Categories

### Phase 3 Categories (v3.x)

### 1. **constitution** - Constitutional Framework
Project constitution and governance management.

**Actions:**
- `create` - Create new project constitution
- `validate` - Validate project compliance
- `update` - Update constitution principles
- `report` - Generate compliance report
- `history` - View constitution change history
- `compare` - Compare constitution versions
- `export` - Export constitution document

**Quick Examples:**
```bash
/agoy.constitution.create --source=interactive --review=yes
/agoy.constitution.validate --strict --report
/agoy.constitution.export --format=pdf --output=constitution.pdf
```

---

### 2. **change** - Change Management
Track and manage project changes.

**Actions:**
- `track` - Track code change patterns
- `submit` - Submit change for review
- `review` - Review pending changes
- `approve` - Approve change request
- `reject` - Reject change request
- `history` - View change history
- `rollback` - Rollback to previous version

**Quick Examples:**
```bash
/agoy.change.track --files="src/**" --period=7
/agoy.change.submit --type=feature --scope=authentication
/agoy.change.approve --id=CR-123 --reviewer="lead-dev"
```

---

### 3. **workflow** - Workflow Control
Manage development workflow phases.

**Actions:**
- `start` - Start new workflow phase
- `transition` - Move to next phase
- `status` - Show workflow status
- `validate` - Validate phase requirements
- `dashboard` - Show workflow dashboard

**Quick Examples:**
```bash
/agoy.workflow.start --phase=constitution
/agoy.workflow.transition --from=design --to=implementation
/agoy.workflow.dashboard --view=detailed
```

---

### 4. **quality** - Quality Assurance
Quality validation and metrics.

**Actions:**
- `validate` - Run quality validation
- `gates` - Check quality gates
- `metrics` - Display quality metrics
- `test` - Run automated tests
- `report` - Generate quality report

**Quick Examples:**
```bash
/agoy.quality.validate --scope=comprehensive --fix
/agoy.quality.gates --phase=implementation --status
/agoy.quality.metrics --view=trends --period=7
```

---

### 5. **analytics** - Analytics & Reporting
Project analytics and insights.

**Actions:**
- `dashboard` - Display analytics dashboard
- `metrics` - Display detailed metrics
- `trends` - Analyze trends and patterns
- `report` - Generate analytics report
- `compare` - Compare metrics across versions

**Quick Examples:**
```bash
/agoy.analytics.dashboard --view=overview
/agoy.analytics.trends --metric=quality --forecast=14
/agoy.analytics.compare --baseline=v2.0.0 --target=v3.0.0
```

---

### 6. **project** - Project Management
Project-level operations and reporting.

**Actions:**
- `status` - Show project status
- `summary` - Generate project summary
- `plan` - Create project plan
- `archive` - Archive project phase

**Quick Examples:**
```bash
/agoy.project.status --detailed
/agoy.project.summary --period=sprint
/agoy.project.archive --phase=implementation
```

---

### 7. **migrate** - Migration Tools (v2→v3)
Migration between AGOY versions.

**Actions:**
- `check` - Check migration compatibility
- `plan` - Generate migration plan
- `execute` - Execute migration
- `verify` - Verify migration results
- `rollback` - Rollback migration

**Quick Examples:**
```bash
/agoy.migrate.check --from=v2.3.0 --to=v3.0.0
/agoy.migrate.execute --backup --dry-run
/agoy.migrate.verify --full
```

---

### Phase 2 Categories (v2.x - Still Supported)

### 8. **analisis** - Code & Architecture Analysis
Deep technical analysis commands for various aspects.

**Actions:**
- `code` - Code quality analysis with best practices validation
- `architecture` - System architecture review and patterns
- `data` - Database/data structure analysis
- `performance` - Performance bottleneck identification
- `security` - Security vulnerability audit
- `dependency` - Dependency tree and outdated package analysis

**Quick Examples:**
```bash
/agoy.analisis.code --files="src/**" --focus=quality,security
/agoy.analisis.architecture --scope=full --visualize=yes
```

---

### 9. **ask** - Interactive Questions & Recommendations
Query commands for clarifications and recommendations.

**Actions:**
- `clarify` - Clarify ambiguous requirements
- `recommendation` - Get multiple options with pros/cons analysis
- `expertise` - Ask about best practices and patterns
- `impact` - Analyze change impact before implementation

**Quick Examples:**
```bash
/agoy.ask.recommendation --context="state management for React app"
/agoy.ask.impact --change="migrate from REST to GraphQL"
```

---

### 10. **spec** - Specification Management
Spec-driven development commands.

**Actions:**
- `create` - Generate new feature specification
- `validate` - Validate implementation against spec
- `update` - Update existing specification
- `review` - Review spec completeness and quality

**Quick Examples:**
```bash
/agoy.spec.create --feature="User Authentication" --type=api
/agoy.spec.validate --spec-file="specs/auth.md" --impl-files="src/auth/**"
```

---

### 11. **generate** - Code Generation
Generate boilerplate, tests, and documentation.

**Actions:**
- `component` - Generate UI component with tests
- `api` - Generate API endpoints with validation
- `test` - Generate test cases from implementation
- `docs` - Generate documentation from code

**Quick Examples:**
```bash
/agoy.generate.component --name="ProductCard" --type=react
/agoy.generate.test --files="src/utils/*.ts" --coverage=unit
```

---

### 12. **refactor** - Code Improvement
Identify and suggest refactoring opportunities.

**Actions:**
- `suggest` - Suggest refactoring opportunities
- `analyze` - Analyze technical debt
- `prioritize` - Prioritize refactoring tasks by impact

**Quick Examples:**
```bash
/agoy.refactor.suggest --files="src/legacy/**" --strategy=incremental
/agoy.refactor.analyze --debt-threshold=medium
```

---

## 🔧 Standard Parameters

All commands support these universal parameters:

### `--lang` or `--language`
Specify programming language (auto-detected if omitted).

```bash
/agoy.analisis.code --lang=python
/agoy.analisis.code --lang=kotlin
```

**Supported:** kotlin, javascript, typescript, python, java, go, rust, php, ruby, swift, dart, c, cpp, csharp

---

### `--files`
Target files or glob patterns.

```bash
# Single pattern
/agoy.analisis.code --files="src/**/*.py"

# Multiple patterns
/agoy.analisis.code --files="src/**/*.{ts,tsx}"

# Specific files
/agoy.analisis.code --files="app.py,utils.py,models.py"
```

---

### `--depth`
Analysis depth level.

```bash
--depth=quick     # Fast overview (2-5 min)
--depth=standard  # Balanced analysis (5-15 min) [default]
--depth=deep      # Comprehensive analysis (15-30 min)
```

---

### `--focus`
Focus areas (comma-separated).

```bash
--focus=quality              # Code quality only
--focus=security,performance # Multiple areas
```

**Available:** quality, security, performance, maintainability, scalability, testability

---

### `--format`
Output format.

```bash
--format=markdown  # Markdown report [default]
--format=json      # JSON structured data
--format=html      # HTML report
--format=pdf       # PDF report (Phase 3)
```

---

### `--ui-lang` or `--output-lang`
Response language for reports.

```bash
--ui-lang=id  # Bahasa Indonesia
--ui-lang=en  # English [default]
--ui-lang=es  # Español
--ui-lang=ja  # 日本語
```

---

### Phase 3 Parameters

#### `--scope`
Command execution scope.

```bash
--scope=quick          # Quick validation
--scope=standard       # Standard execution [default]
--scope=comprehensive  # Full comprehensive execution
```

#### `--strict`
Enable strict mode for validation commands.

```bash
--strict              # Enable strict validation
--strict=false        # Disable strict mode
```

#### `--period`
Time period for analytics and trends.

```bash
--period=7            # Last 7 days
--period=30           # Last 30 days [default]
--period=90           # Last 90 days
```

#### `--phase`
Workflow phase specification.

```bash
--phase=constitution
--phase=implementation
--phase=testing
```

---

## 🎯 Command-Specific Parameters

### Constitutional Commands

#### `/agoy.constitution.create`
```bash
--source         # interactive | file | template
--template       # Template name for quick start
--review         # yes | no (review before save)
--format         # markdown | yaml | json
```

#### `/agoy.constitution.validate`
```bash
--strict         # yes | no (strict validation)
--fix            # yes | no (auto-fix violations)
--report         # yes | no (generate report)
```

---

### Change Management Commands

#### `/agoy.change.track`
```bash
--files          # Target files (required)
--period         # Days to analyze (default: 7)
--detailed       # yes | no (show details)
```

#### `/agoy.change.submit`
```bash
--type           # feature | bugfix | refactor | docs
--scope          # Affected scope/module
--description    # Change description
--impact         # low | medium | high
```

---

### Workflow Commands

#### `/agoy.workflow.start`
```bash
--phase          # Phase name (constitution | design | etc)
--force          # yes | no (force phase start)
```

#### `/agoy.workflow.dashboard`
```bash
--view           # summary | detailed | compact
--refresh        # Auto-refresh interval (seconds)
```

---

### Quality Commands

#### `/agoy.quality.validate`
```bash
--scope          # quick | standard | comprehensive
--fix            # yes | no (auto-fix issues)
--report         # yes | no (generate report)
--threshold      # Minimum quality threshold (%)
```

#### `/agoy.quality.test`
```bash
--type           # unit | integration | e2e | all
--coverage       # yes | no (generate coverage)
--fail-fast      # yes | no (stop on first failure)
--parallel       # yes | no (parallel execution)
```

---

### Analytics Commands

#### `/agoy.analytics.dashboard`
```bash
--view           # overview | development | quality | team | custom
--period         # Time period in days
--refresh        # Refresh rate (seconds)
--export         # Export format (png | pdf | html)
```

#### `/agoy.analytics.trends`
```bash
--metric         # Metric to analyze
--period         # Analysis period (days)
--forecast       # Forecast future values (days)
--compare        # Compare with baseline (date/tag)
```

---

### Migration Commands

#### `/agoy.migrate.check`
```bash
--from           # Source version (e.g., v2.3.0)
--to             # Target version (e.g., v3.0.0)
--detailed       # yes | no (detailed check)
```

#### `/agoy.migrate.execute`
```bash
--backup         # yes | no (create backup)
--dry-run        # yes | no (simulation mode)
--auto-fix       # yes | no (auto-fix issues)
```

---

### Analysis Commands

#### `/agoy.analisis.code`
```bash
--files          # Target files (required)
--depth          # Analysis depth
--focus          # Focus areas
--lang           # Programming language
--rules          # Custom rules file path
--ignore         # Patterns to ignore
--threshold      # Quality threshold (1-10)
```

#### `/agoy.analisis.architecture`
```bash
--scope          # full | module | layer
--target         # Target module/package
--visualize      # yes | no (generate diagrams)
--depth          # quick | standard | deep
```

#### `/agoy.analisis.security`
```bash
--severity       # low | medium | high | critical
--owasp          # yes | no (OWASP Top 10 check)
--cve            # yes | no (CVE database check)
```

---

### Ask Commands

#### `/agoy.ask.recommendation`
```bash
--context        # Context description (required)
--options-count  # Number of options (default: 3)
--criteria       # Decision criteria
```

#### `/agoy.ask.impact`
```bash
--change         # Change description (required)
--scope          # Impact scope (code | data | api | all)
--risk-level     # low | medium | high
```

---

### Spec Commands

#### `/agoy.spec.create`
```bash
--feature        # Feature name (required)
--type           # ui | api | data | full
--detail-level   # brief | standard | comprehensive
```

#### `/agoy.spec.validate`
```bash
--spec-file      # Spec file path (required)
--impl-files     # Implementation files (required)
--strict         # yes | no (strict validation)
```

---

## 💡 Practical Examples

### Example 1: Phase 3 Workflow
```bash
# Create constitution
/agoy.constitution.create --source=interactive --review=yes

# Start development workflow
/agoy.workflow.start --phase=constitution

# Validate quality
/agoy.quality.validate --scope=comprehensive

# Check workflow dashboard
/agoy.workflow.dashboard --view=detailed
```

---

### Example 2: Quality & Analytics
```bash
# Run quality validation
/agoy.quality.validate --scope=comprehensive --fix

# Check quality gates
/agoy.quality.gates --status

# View analytics dashboard
/agoy.analytics.dashboard --view=quality --period=30

# Analyze trends
/agoy.analytics.trends --metric=quality --forecast=14
```

---

### Example 3: Migration from v2 to v3
```bash
# Check migration compatibility
/agoy.migrate.check --from=v2.3.0 --to=v3.0.0

# Generate migration plan
/agoy.migrate.plan --detailed

# Execute with backup
/agoy.migrate.execute --backup --dry-run

# Verify migration
/agoy.migrate.verify --full
```

---

### Example 4: Comprehensive Code Review (v2 commands)
```bash
# Quick scan
/agoy.analisis.code --files="src/**" --depth=quick

# Deep dive on security
/agoy.analisis.security --files="src/auth/**" --severity=medium --owasp=yes
```

---

### Example 5: Feature Development Workflow
```bash
# Create spec
/agoy.spec.create --feature="Payment Gateway" --type=full

# Get recommendations
/agoy.ask.recommendation --context="Payment gateway for e-commerce"

# Validate implementation
/agoy.spec.validate --spec-file="specs/payment.md" --impl-files="src/payment/**"
```

---

## 🎨 Best Practices

### ✅ DO

1. **Use Workflow Phases (v3)**
   ```bash
   ✅ /agoy.workflow.start --phase=constitution
   ✅ /agoy.quality.gates --status
   ```

2. **Be Specific with Patterns**
   ```bash
   ✅ /agoy.analisis.code --files="src/auth/**/*.ts"
   ❌ /agoy.analisis.code
   ```

3. **Use Appropriate Depth**
   ```bash
   ✅ Quick first, then deep on problems
   ❌ Always deep (wastes time)
   ```

4. **Combine Focus Areas**
   ```bash
   ✅ --focus=security,performance
   ❌ Multiple separate commands
   ```

5. **Track Changes (v3)**
   ```bash
   ✅ /agoy.change.track --period=7
   ✅ /agoy.change.submit --type=feature
   ```

---

### ❌ DON'T

1. **Don't Skip Constitutional Setup** - Start with `/agoy.constitution.create`
2. **Don't Overuse Deep Analysis** - Reserve for critical code
3. **Don't Ignore Context** - Use `--context` for better results
4. **Don't Skip Parameters** - Parameters guide analysis focus
5. **Don't Mix Languages** - Analyze separately
6. **Don't Skip Quality Gates** - Validate before transitioning phases

---

## 🧩 Extensibility

### Custom Commands
```bash
/agoy.company.audit --type=compliance
/agoy.team.onboard --member="new-dev"
```

### Custom Parameters
```bash
/agoy.analisis.code --custom-rules="company-standards.yaml"
/agoy.quality.validate --custom-threshold=85
```

---

## 🔄 Version Compatibility

### v3.x Features (Phase 3)
- Constitutional Framework
- Change Management
- Workflow Control
- Quality Gates
- Advanced Analytics
- Migration Tools

### v2.x Commands (Still Supported)
- All analysis commands (`analisis.*`)
- Ask commands (`ask.*`)
- Spec commands (`spec.*`)
- Generate commands (`generate.*`)
- Refactor commands (`refactor.*`)

### Backward Compatibility
```bash
# v2 command still works in v3
/agoy.analisis.code --files="src/**"

# v3 command with compatibility mode
/agoy.quality.validate --compat-mode=v2
```

---

## 📊 Response Format

All commands follow standard response protocol:

```markdown
[Acknowledgment] [Command Echo]
🔍 [Progress Updates]
📊 [Structured Results]
💡 [Recommendations]
✅ [Next Steps]
```

See `response-protocol.md` for detailed specifications.

---

## 🔗 Related Documentation

- **Response Protocol:** `response-protocol.md` - Response formats
- **Language Detection:** `language-detection.md` - Auto-detection system
- **AI Tool Compatibility:** `ai-tool-compatibility.md` - Integration guides
- **Language Adapters:** `../languages/*.md` - Language-specific guides
- **Phase 3 Guides:**
  - `../docs/guides/PHASE3-CONSTITUTION.md` - Constitutional Framework
  - `../docs/guides/PHASE3-WORKFLOW.md` - Workflow Management
  - `../docs/guides/PHASE3-QUALITY.md` - Quality Assurance
  - `../docs/guides/MIGRATION-V2-TO-V3.md` - Migration Guide

---

**Last Updated:** November 11, 2025  
**Version:** 3.0.0-beta  
**Status:** ✅ Production Ready

---


