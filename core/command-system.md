# 🎯 AGOY Command System

**Version:** 2.3.0  
**Purpose:** Language-agnostic command structure for universal AI assistant

> **📌 Design Note:** This documentation includes examples from multiple programming languages to demonstrate command versatility across different tech stacks. When generating user bundles, only selected language adapters are customized for specific projects.

---

## 📋 Command Structure

### Universal Format
```
/agoy.<category>.<action> [parameters]
```

**Components:**
- `agoy` - Command prefix (namespace identifier)
- `category` - Command group (analisis, ask, spec, generate, refactor)
- `action` - Specific operation within category
- `parameters` - Optional flags with values

**Example:**
```bash
/agoy.analisis.code --files="src/**/*.py" --depth=deep
```

---

## 🗂️ Command Categories

### 1. **analisis** - Code & Architecture Analysis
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

### 2. **ask** - Interactive Questions & Recommendations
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

### 3. **spec** - Specification Management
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

### 4. **generate** - Code Generation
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

### 5. **refactor** - Code Improvement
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

## 🎯 Command-Specific Parameters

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

### Example 1: Comprehensive Code Review
```bash
# Quick scan
/agoy.analisis.code --files="src/**" --depth=quick

# Deep dive on security
/agoy.analisis.security --files="src/auth/**" --severity=medium --owasp=yes
```

---

### Example 2: Feature Development Workflow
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

1. **Be Specific with Patterns**
   ```bash
   ✅ /agoy.analisis.code --files="src/auth/**/*.ts"
   ❌ /agoy.analisis.code
   ```

2. **Use Appropriate Depth**
   ```bash
   ✅ Quick first, then deep on problems
   ❌ Always deep (wastes time)
   ```

3. **Combine Focus Areas**
   ```bash
   ✅ --focus=security,performance
   ❌ Multiple separate commands
   ```

---

### ❌ DON'T

1. **Don't Overuse Deep Analysis** - Reserve for critical code
2. **Don't Ignore Context** - Use `--context` for better results
3. **Don't Skip Parameters** - Parameters guide analysis focus
4. **Don't Mix Languages** - Analyze separately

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

---

**Last Updated:** October 30, 2025  
**Version:** 2.3.0  
**Status:** ✅ Production Ready

---

