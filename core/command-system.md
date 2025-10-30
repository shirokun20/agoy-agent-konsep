# 🎯 AGOY Command System

**Version:** 2.0.0  
**Purpose:** Language-agnostic command structure untuk universal AI assistant

---

## 📋 Command Structure

### Universal Format
```
/agoy.<category>.<action> [parameters]
```

**Components:**
- `agoy`: Command prefix (identifier)
- `category`: Command category (analisis, ask, spec, etc.)
- `action`: Specific action within category
- `parameters`: Optional flags dan values

---

## 🗂️ Command Categories

### 1. **analisis** (Analysis)
Deep analysis commands untuk berbagai aspect

**Available Actions:**
- `code` - Code quality analysis
- `data` - Data structure analysis  
- `architecture` - System architecture analysis
- `performance` - Performance bottleneck analysis
- `security` - Security audit analysis
- `dependency` - Dependency analysis

### 2. **ask** (Questions)
Interactive commands untuk clarification dan recommendations

**Available Actions:**
- `clarify` - Clarify requirements
- `recommendation` - Get options dengan pros/cons
- `expertise` - Ask about best practices
- `impact` - Analyze change impact

### 3. **spec** (Specification)
Spec-driven development commands

**Available Actions:**
- `create` - Create new specification
- `validate` - Validate implementation vs spec
- `update` - Update existing spec
- `review` - Review spec quality

### 4. **report** (Reporting)
Generate various reports

**Available Actions:**
- `generate` - Generate comprehensive report
- `status` - Project status report
- `summary` - Executive summary

### 5. **plan** (Planning)
Implementation planning commands

**Available Actions:**
- `create` - Create implementation plan
- `estimate` - Estimate effort
- `breakdown` - Break down tasks

### 6. **refactor** (Refactoring)
Code improvement commands

**Available Actions:**
- `suggest` - Suggest refactoring opportunities
- `analyze` - Analyze technical debt
- `prioritize` - Prioritize refactoring tasks

---

## 🔧 Parameter System

### Standard Parameters

All commands support these standard parameters:

#### `--lang` or `--language`
Specify programming language (auto-detected if not provided)
```
/agoy.analisis.code --lang=kotlin
/agoy.analisis.code --lang=javascript
/agoy.analisis.code --lang=python
```

**Supported:** kotlin, javascript, typescript, python, java, go, rust, php, ruby, swift, c, cpp, csharp

---

#### `--files`
Target files atau patterns
```
/agoy.analisis.code --files="src/**/*.kt"
/agoy.analisis.code --files="app.py,utils.py"
/agoy.analisis.code --files="src/main/**"
```

**Formats:**
- Comma-separated list
- Glob patterns
- Directory paths

---

#### `--depth`
Analysis depth level
```
/agoy.analisis.code --depth=quick
/agoy.analisis.code --depth=standard
/agoy.analisis.code --depth=deep
```

**Levels:**
- `quick`: Fast overview (2-3 min)
- `standard`: Balanced analysis (5-10 min)
- `deep`: Comprehensive analysis (15-30 min)

---

#### `--focus`
Focus areas (comma-separated)
```
/agoy.analisis.code --focus=quality
/agoy.analisis.code --focus=security,performance
/agoy.analisis.code --focus=maintainability,scalability
```

**Areas:**
- `quality`: Code quality dan best practices
- `security`: Security vulnerabilities
- `performance`: Performance issues
- `maintainability`: Maintenance concerns
- `scalability`: Scalability issues
- `testability`: Testing concerns

---

#### `--format`
Output format
```
/agoy.analisis.code --format=markdown
/agoy.analisis.code --format=json
/agoy.analisis.code --format=html
```

**Formats:**
- `markdown`: Markdown report (default)
- `json`: JSON structured data
- `html`: HTML report

---

#### `--ui-lang` or `--output-lang`
Output language untuk report
```
/agoy.analisis.code --ui-lang=id
/agoy.analisis.code --ui-lang=en
/agoy.analisis.code --ui-lang=es
```

**Supported:** id (Indonesian), en (English), es (Spanish), ja (Japanese)

---

### Command-Specific Parameters

#### Analysis Commands

**`/agoy.analisis.code`**
```
--files: Target files
--depth: Analysis depth
--focus: Focus areas
--lang: Programming language
--rules: Custom rules file
--ignore: Patterns to ignore
```

**`/agoy.analisis.architecture`**
```
--scope: full | module | layer
--target: Target module/package
--visualize: yes | no (generate diagrams)
--depth: quick | standard | deep
```

**`/agoy.analisis.performance`**
```
--scope: full | critical-paths | hotspots
--benchmark: Benchmark file
--threshold: Performance threshold
```

**`/agoy.analisis.security`**
```
--severity: low | medium | high | critical
--owasp: OWASP Top 10 check
--cve: CVE database check
```

---

#### Ask Commands

**`/agoy.ask.recommendation`**
```
--context: Context description
--options-count: Number of options (default: 3)
--criteria: Decision criteria
--constraints: Constraints to consider
```

**`/agoy.ask.impact`**
```
--change: Change description
--scope: Impact scope
--risk-level: Risk assessment level
```

---

#### Spec Commands

**`/agoy.spec.create`**
```
--feature: Feature name
--type: ui | api | data | full
--detail-level: brief | standard | comprehensive
--template: Custom template file
```

**`/agoy.spec.validate`**
```
--spec-file: Spec file path
--impl-files: Implementation files
--strict: yes | no (strict validation)
--report: Validation report output
```

---

## 🎨 Command Examples

### Example 1: Quick Code Review
```bash
/agoy.analisis.code \
  --files="src/auth/**/*.ts" \
  --depth=quick \
  --focus=security \
  --ui-lang=id
```

**Output:** Quick security-focused review dalam Bahasa Indonesia

---

### Example 2: Deep Architecture Analysis
```bash
/agoy.analisis.architecture \
  --scope=full \
  --visualize=yes \
  --depth=deep \
  --lang=python
```

**Output:** Comprehensive architecture analysis dengan diagrams

---

### Example 3: Get Recommendations
```bash
/agoy.ask.recommendation \
  --context="State management untuk aplikasi e-commerce" \
  --options-count=4 \
  --criteria="Scalability, maintainability" \
  --ui-lang=id
```

**Output:** 4 options dengan detailed pros/cons dalam Bahasa Indonesia

---

### Example 4: Create Feature Spec
```bash
/agoy.spec.create \
  --feature="User Authentication" \
  --type=full \
  --detail-level=comprehensive \
  --lang=kotlin
```

**Output:** Complete spec untuk authentication feature

---

### Example 5: Validate Implementation
```bash
/agoy.spec.validate \
  --spec-file="specs/authentication.md" \
  --impl-files="src/auth/**/*.go" \
  --strict=yes \
  --lang=go
```

**Output:** Validation report dengan compliance score

---

## 🔀 Command Chaining

Commands bisa di-chain untuk complex workflows:

### Workflow 1: Complete Code Review
```bash
# Step 1: Quick overview
/agoy.analisis.code --files="src/**" --depth=quick

# Step 2: Deep dive on issues
/agoy.analisis.code --files="[problem-files]" --depth=deep

# Step 3: Get refactoring suggestions
/agoy.refactor.suggest --files="[problem-files]"

# Step 4: Create improvement plan
/agoy.plan.create --based-on="analysis-results"
```

---

### Workflow 2: Spec-Driven Feature Development
```bash
# Step 1: Create spec
/agoy.spec.create --feature="Payment Gateway" --type=full

# Step 2: During development - validate incrementally
/agoy.spec.validate --spec-file="specs/payment.md" --impl-files="src/payment/**"

# Step 3: Final validation
/agoy.spec.validate --spec-file="specs/payment.md" --strict=yes
```

---

### Workflow 3: Architecture Improvement
```bash
# Step 1: Analyze current architecture
/agoy.analisis.architecture --scope=full --visualize=yes

# Step 2: Identify issues
/agoy.analisis.code --focus=maintainability,scalability

# Step 3: Get recommendations
/agoy.ask.recommendation --context="Address architecture issues"

# Step 4: Create improvement plan
/agoy.plan.create --based-on="architecture-analysis"
```

---

## 🧩 Extensibility

### Adding Custom Commands

Custom commands bisa ditambahkan dengan format:

```
/agoy.<custom-category>.<custom-action> [parameters]
```

**Example:**
```
/agoy.company.audit --type=security
/agoy.team.onboard --member="new-developer"
/agoy.project.setup --framework=nextjs
```

### Adding Custom Parameters

Custom parameters untuk specific project needs:

```
/agoy.analisis.code \
  --custom-rules="company-standards.yaml" \
  --team-size=5 \
  --sprint-duration=2weeks
```

---

## 🎯 Best Practices

### DO ✅

1. **Be Specific** - Use parameters untuk fokus analysis
   ```
   ✅ /agoy.analisis.code --files="src/auth/*.js" --focus=security
   ❌ /agoy.analisis.code
   ```

2. **Use Appropriate Depth** - Start quick, then deep dive
   ```
   ✅ Quick overview first → Deep analysis on issues
   ❌ Always deep analysis (waste time)
   ```

3. **Chain Commands** - Build complex workflows
   ```
   ✅ Analyze → Recommend → Plan → Implement
   ❌ Single command for everything
   ```

4. **Specify Language** - When auto-detection might fail
   ```
   ✅ /agoy.analisis.code --lang=typescript
   ❌ Assume language (might detect wrong)
   ```

---

### DON'T ❌

1. **Don't Overuse Deep Analysis**
   - Deep analysis is expensive (time)
   - Use for critical areas only

2. **Don't Ignore Parameters**
   - Parameters focus the analysis
   - Generic commands = generic results

3. **Don't Skip Context**
   - Provide context untuk better recommendations
   - Use `--context` parameter

4. **Don't Mix Languages**
   - One language per command
   - Separate analysis for polyglot projects

---

## 📊 Command Response Format

Setiap command mengikuti standard response format:

```markdown
[Acknowledgment] [Command Echo]

🔍 [Progress Updates]
...

📊 [Results/Report]
...

💡 [Recommendations]
...

✅ [Next Steps]
...
```

See `response-protocol.md` untuk details tentang acknowledgments dan formats.

---

## 🌍 Language Support

AGOY Command System mendukung:

### Programming Languages
- Kotlin
- JavaScript/TypeScript
- Python
- Java
- Go
- Rust
- PHP
- Ruby
- Swift
- C/C++
- C#

### Output Languages
- Indonesia (id)
- English (en)
- Spanish (es)
- Japanese (ja)

Lihat `language-detection.md` untuk automatic detection system.

---

## 🔗 Related Documentation

- **Response Protocol:** `response-protocol.md`
- **Language Detection:** `language-detection.md`
- **AI Tool Compatibility:** `ai-tool-compatibility.md`
- **Language Adapters:** `../languages/`
- **i18n Support:** `../i18n/`

---

**Last Updated:** October 30, 2025  
**Version:** 2.0.0  
**Status:** ✅ Production Ready
