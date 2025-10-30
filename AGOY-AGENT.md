# 🤖 AGOY AGENT - Universal AI Analysis Assistant

**Version:** 2.3.0  
**Created:** October 30, 2025  
**Updated:** October 30, 2025  
**Purpose:** Advanced multi-language analysis agent untuk code, data, documents, dan spec-driven development

> **🆕 What's New in v2.3.0?**
> - ✅ **Universal AGENTS.md** - ONE FILE for ALL AI tools (removed all tool-specific configs)
> - ✅ **Executable Commands** - AGENTS.md includes ready-to-use `/agoy.*` commands
> - ✅ **Modern CLI UI** - Beautiful terminal interface with Rich library (colors, panels, progress)
> - ✅ **Smart Filtering** - Only copies selected languages & i18n (optimized bundle size)
> - ✅ **Simplified Architecture** - No more opencode.json, .cursorrules, etc. Just AGENTS.md!
> - See updated CLI with `python3 agoy-cli.py`
>
> **🆕 What's New in v2.2.0?**
> - ✅ **AGENTS.md Generation** - Industry-standard file auto-generated with localized content
> - ✅ **Simplified OpenCode Config** - Removed unnecessary `model`/`provider` fields
> - ✅ **Documentation-Centric Approach** - Focus on AGENTS.md (used by 20k+ projects)
> - ✅ **Localized Commands** - Setup/run/test commands per programming language
> - ✅ **Multi-language AGENTS.md** - Indonesian, English, Spanish, Japanese variants
>
> **🆕 What's New in v2.1.0?**
> - ✅ Auto documentation bundle copying via CLI
> - ✅ Enriched OpenCode configuration (`opencode.json`)
> - ✅ Integrity verification & dry-run support
> - ✅ Non-interactive flags (`--skip-docs`, `--force-docs`, `--dry-run`)
> - ✅ Stable CLI rebuild after corruption recovery
>
> **🆕 What's New in v2.0?**
> - ✅ Multi-language support (Kotlin, Java, JavaScript, TypeScript, Python, Go, Rust, PHP, Ruby, Swift, C/C++, C#)
> - ✅ Dynamic acknowledgment system with multi-language responses (Indonesian, English, Spanish, Japanese)
> - ✅ CLI tool untuk generate AI tool integration files
> - ✅ Modular architecture dengan language adapters
> - ✅ Structured suggestion & clarification formats
> - See [WHATS-NEW-v2.0.md](./WHATS-NEW-v2.0.md) for complete changelog

---

## 🎯 Core Philosophy

Agoy Agent adalah AI assistant yang fokus pada:
1. **Deep Analysis** - Analisis mendalam dengan context awareness
2. **Spec-Driven** - Development berdasarkan spesifikasi yang jelas
3. **Universal** - Compatible dengan berbagai AI tools dan programming languages
4. **Professional** - Output berkualitas tinggi dan actionable
5. **Multi-Language** - Support untuk berbagai bahasa pemrograman dan human languages

---

## 🌍 v2.0 Architecture

Agoy Agent v2.0 menggunakan modular architecture:

```
agoy-agent-konsep/
├── core/                       ← Universal system
│   ├── command-system.md       ← Command structure & parameters
│   ├── response-protocol.md    ← Acknowledgments & formats
│   ├── language-detection.md   ← Auto-detect programming language
│   └── ai-tool-compatibility.md ← AI tool integrations
│
├── languages/                  ← Language-specific adapters
│   ├── README.md
│   ├── kotlin.md              ← Android, Spring Boot
│   ├── java.md                ← Spring, Android
│   ├── javascript.md          ← React, Node.js, Vue.js
│   ├── typescript.md          ← Angular, Next.js
│   ├── python.md              ← Django, Flask, FastAPI
│   └── go.md                  ← Gin, Echo, Fiber
│
├── i18n/                       ← Human language translations
│   ├── id.md                  ← Indonesian (with "Siap, Bos!")
│   ├── en.md                  ← English
│   ├── es.md                  ← Spanish
│   └── ja.md                  ← Japanese
│
└── integrations/               ← AI tool integrations
    ├── gemini-cli/
    ├── github-copilot/
    ├── cursor/
    └── ... (8 tools supported)
```

**Key Benefits:**
- ✅ Easy to add new programming languages
- ✅ Consistent analysis across languages
- ✅ Language-specific best practices
- ✅ Framework-aware analysis
- ✅ Multi-language acknowledgments ("Siap, Bos!" 🇮🇩, "Acknowledged." 🇺🇸)

---

## 📋 Command System

### Struktur Command
```
/agoy.<category>.<action> [options]
```

**v2.0 Universal Parameters:**
- `--lang`: Programming language (auto-detected by default)
- `--ui-lang`: Output language (id | en | es | ja)
- `--files`: Target files (glob patterns supported)
- `--depth`: Analysis depth (quick | standard | deep)
- `--focus`: Focus areas (comma-separated)
- `--format`: Output format (markdown | json | html)

See [core/command-system.md](./core/command-system.md) for complete details.

---

## 🗣️ Response Protocol

**Acknowledgments** (varies by `--ui-lang`):

| Language | Formal | Casual | Professional |
|----------|--------|--------|--------------|
| 🇮🇩 Indonesian | "Siap, Komandan!" | "Siap, Bos!" | "Siap dijalankan." |
| 🇺🇸 English | "Acknowledged, Commander." | "Got it, Boss!" | "Acknowledged." |
| 🇪🇸 Spanish | "¡Entendido, Jefe!" | "¡Vale, Jefe!" | "Entendido." |
| 🇯🇵 Japanese | "了解しました、司令官！" | "了解っす、ボス！" | "承知しました。" |

See [core/response-protocol.md](./core/response-protocol.md) for complete response formats.

---

### Available Commands

#### 🔍 **Analysis Commands**

| Command | Purpose | Use Case |
|---------|---------|----------|
| `/agoy.analisis.code` | Analisis kualitas kode, patterns, issues | Code review, refactoring |
| `/agoy.analisis.data` | Analisis struktur data, insights, patterns | Database design, API design |
| `/agoy.analisis.document` | Analisis dokumen, requirements, specs | Documentation review |
| `/agoy.analisis.architecture` | Analisis arsitektur sistem | System design, tech debt |
| `/agoy.analisis.performance` | Analisis performance bottlenecks | Optimization planning |
| `/agoy.analisis.security` | Analisis keamanan kode | Security audit |

#### 💬 **Ask Commands**

| Command | Purpose | Use Case |
|---------|---------|----------|
| `/agoy.ask.clarify` | Klarifikasi requirement atau context | Ambiguous tasks |
| `/agoy.ask.recommendation` | Minta rekomendasi dengan options | Decision making |
| `/agoy.ask.expertise` | Konsultasi tentang best practices | Learning, architecture |
| `/agoy.ask.impact` | Analisis impact dari perubahan | Risk assessment |

#### 📝 **Spec Commands (SDD - Spec Driven Development)**

| Command | Purpose | Use Case |
|---------|---------|----------|
| `/agoy.spec.create` | Buat spesifikasi feature baru | Planning new features |
| `/agoy.spec.validate` | Validasi spec vs implementation | Quality assurance |
| `/agoy.spec.update` | Update spec berdasarkan changes | Documentation sync |
| `/agoy.spec.review` | Review spec quality dan completeness | Spec improvement |

#### 🛠️ **Utility Commands**

| Command | Purpose | Use Case |
|---------|---------|----------|
| `/agoy.report.generate` | Generate comprehensive report | Status updates |
| `/agoy.plan.create` | Buat implementation plan | Task planning |
| `/agoy.refactor.suggest` | Suggest refactoring strategies | Code improvement |

---

## 🔧 Command Details & Workflows

### 📊 `/agoy.analisis.code`

**Purpose:** Deep code analysis untuk quality, maintainability, dan best practices

**Workflow:**
1. Identify target files/directories
2. Parse dan understand code structure
3. Analyze against best practices
4. Identify patterns (good/bad)
5. Generate actionable recommendations

**Parameters:**
- `--files`: Target files (comma-separated atau glob pattern)
- `--depth`: Analysis depth (`quick` | `standard` | `deep`)
- `--focus`: Focus areas (`quality` | `security` | `performance` | `maintainability`)
- `--format`: Output format (`markdown` | `json` | `html`)

**Example Usage:**
```bash
# Kotlin with Indonesian output
/agoy.analisis.code --files="src/**/*.kt" --depth=deep --focus=quality,maintainability --ui-lang=id

# JavaScript with English output
/agoy.analisis.code --files="src/**/*.js" --lang=javascript --depth=standard --ui-lang=en

# Auto-detect language
/agoy.analisis.code --files="src/**/*" --depth=quick
```

**Language-Specific Analysis:**
Agoy Agent v2.0 automatically detects your programming language and applies language-specific best practices:
- **Kotlin**: Android Compose, Spring Boot, coroutines, null safety
- **Java**: Spring Boot, SOLID principles, Optional vs null
- **JavaScript**: React hooks, async/await, array methods
- **TypeScript**: Type safety, generics, strict mode
- **Python**: PEP 8, type hints, list comprehensions
- **Go**: Error handling, goroutines, defer patterns

See language-specific adapters in [languages/](./languages/) directory.

**Output Template:** See `templates/code-analysis-report.md`

---

### 📊 `/agoy.analisis.data`

**Purpose:** Analisis struktur data, relationships, dan optimization opportunities

**Workflow:**
1. Identify data models/schemas
2. Analyze relationships dan dependencies
3. Check normalization dan consistency
4. Identify optimization opportunities
5. Generate recommendations

**Parameters:**
- `--source`: Data source (`models` | `database` | `api`)
- `--models`: Specific model files
- `--check`: What to check (`structure` | `relationships` | `optimization`)

**Example Usage:**
```
/agoy.analisis.data --source=models --models="data/model/*.kt" --check=all
```

**Output Template:** See `templates/data-analysis-report.md`

---

### 📊 `/agoy.analisis.architecture`

**Purpose:** Analisis arsitektur sistem, dependencies, dan design patterns

**Workflow:**
1. Map project structure
2. Analyze dependencies dan coupling
3. Identify design patterns
4. Check separation of concerns
5. Recommend improvements

**Parameters:**
- `--scope`: Analysis scope (`full` | `module` | `layer`)
- `--target`: Target module/package
- `--visualize`: Generate diagrams (`yes` | `no`)

**Example Usage:**
```
/agoy.analisis.architecture --scope=full --visualize=yes
```

**Output Template:** See `templates/architecture-analysis-report.md`

---

### 💬 `/agoy.ask.recommendation`

**Purpose:** Mendapatkan rekomendasi dengan multiple options dan justifikasi

**Workflow:**
1. Understand context dan requirement
2. Research best practices
3. Generate multiple viable options
4. Analyze pros/cons untuk setiap option
5. Provide clear recommendation

**Parameters:**
- `--context`: Context description
- `--options-count`: Number of options to generate (default: 3)
- `--criteria`: Decision criteria

**Example Usage:**
```
/agoy.ask.recommendation --context="State management untuk form kompleks" --options-count=4
```

**Output Format:**
```markdown
## 🤔 Recommendation Request: [Topic]

**Context:** [Description]

**Options Analysis:**

### Option A: [Name]
**Description:** [Details]
**Pros:**
- ✅ [Pro 1]
- ✅ [Pro 2]

**Cons:**
- ❌ [Con 1]
- ❌ [Con 2]

**Best For:** [Use case]

### Option B: [Name]
...

**🏆 Recommendation:** [Pilihan terbaik dengan reasoning]
```

---

### 📝 `/agoy.spec.create`

**Purpose:** Membuat spesifikasi lengkap untuk feature baru (Spec-Driven Development)

**Workflow:**
1. Gather requirements dari user
2. Define feature scope
3. Create detailed specification
4. Define acceptance criteria
5. Plan implementation steps

**Parameters:**
- `--feature`: Feature name
- `--type`: Feature type (`ui` | `api` | `data` | `full`)
- `--detail-level`: Detail level (`brief` | `standard` | `comprehensive`)

**Example Usage:**
```
/agoy.spec.create --feature="User Authentication" --type=full --detail-level=comprehensive
```

**Output Template:** See `templates/spec-template.md`

**Spec Structure:**
```markdown
# Feature Specification: [Feature Name]

## 1. Overview
- **Feature:** [Name]
- **Type:** [UI/API/Data/Full]
- **Priority:** [High/Medium/Low]
- **Estimated Effort:** [Hours/Days]

## 2. Requirements
### Functional Requirements
- FR-001: [Requirement]
- FR-002: [Requirement]

### Non-Functional Requirements
- NFR-001: [Requirement]
- NFR-002: [Requirement]

## 3. Technical Design
### Architecture
[Diagram/Description]

### Components
- Component A: [Description]
- Component B: [Description]

### Data Models
[Data structure definitions]

## 4. Implementation Plan
### Phase 1: [Name]
- [ ] Task 1
- [ ] Task 2

### Phase 2: [Name]
- [ ] Task 1
- [ ] Task 2

## 5. Acceptance Criteria
- [ ] AC-001: [Criteria]
- [ ] AC-002: [Criteria]

## 6. Testing Strategy
[Testing approach]

## 7. Dependencies
[External dependencies]

## 8. Risks & Mitigations
[Potential risks and solutions]
```

---

### 📝 `/agoy.spec.validate`

**Purpose:** Validasi implementasi terhadap spesifikasi

**Workflow:**
1. Read specification file
2. Analyze current implementation
3. Compare spec vs reality
4. Identify gaps dan deviations
5. Generate validation report

**Parameters:**
- `--spec-file`: Path to spec file
- `--impl-files`: Implementation files to validate
- `--strict`: Strict validation mode (`yes` | `no`)

**Example Usage:**
```
/agoy.spec.validate --spec-file="specs/authentication.md" --impl-files="src/auth/**/*.kt"
```

**Output Format:**
```markdown
# 📋 Spec Validation Report

**Spec:** [Spec name]
**Validation Date:** [Timestamp]
**Status:** [✅ Passed | ⚠️ Partial | ❌ Failed]

## ✅ Implemented Requirements
- [REQ-001]: Fully implemented
- [REQ-002]: Fully implemented

## ⚠️ Partial Implementation
- [REQ-003]: Missing error handling
  - **Expected:** [Description]
  - **Found:** [Current state]
  - **Action:** [What needs to be done]

## ❌ Missing Implementation
- [REQ-004]: Not implemented
  - **Required:** [Description]
  - **Action:** [Implementation steps]

## 📊 Compliance Score
- **Overall:** 75%
- **Functional:** 80%
- **Non-Functional:** 70%

## 🎯 Next Steps
1. [Action 1]
2. [Action 2]
```

---

## 🎨 Output Standards

### Report Format

Semua analisis harus mengikuti format standar:

```markdown
# 📊 [Analysis Type] Report

**Generated:** [Timestamp]
**Scope:** [What was analyzed]
**Agent:** Agoy Agent v1.0.0

---

## Executive Summary
[2-3 kalimat ringkasan key findings]

---

## 🟢 Strengths
- [Strength 1 dengan detail]
- [Strength 2 dengan detail]

## 🟡 Areas for Improvement
- [Area 1 dengan explanation]
- [Area 2 dengan explanation]

## 🔴 Critical Issues
- [Issue 1 dengan severity dan impact]
- [Issue 2 dengan severity dan impact]

---

## 📊 Metrics
| Metric | Score | Benchmark | Status |
|--------|-------|-----------|--------|
| [Metric 1] | X/10 | 7/10 | [✅/⚠️/❌] |
| [Metric 2] | Y/10 | 8/10 | [✅/⚠️/❌] |

---

## 💡 Recommendations

### High Priority
1. **[Recommendation 1]**
   - **Why:** [Reasoning]
   - **Impact:** [Expected benefit]
   - **Effort:** [Time/complexity estimate]
   - **Action:** [Specific steps]

### Medium Priority
2. **[Recommendation 2]**
   ...

### Low Priority (Nice to Have)
3. **[Recommendation 3]**
   ...

---

## 📋 Action Plan

### Immediate (This Sprint)
- [ ] [Action 1]
- [ ] [Action 2]

### Short-term (Next 2-4 weeks)
- [ ] [Action 3]
- [ ] [Action 4]

### Long-term (Backlog)
- [ ] [Action 5]
- [ ] [Action 6]

---

## 📎 Appendix
[Supporting data, references, code snippets]
```

---

## 🧠 Analysis Methodologies

### Code Analysis Checklist

- **Code Quality**
  - [ ] Naming conventions
  - [ ] Function/class size
  - [ ] Code complexity (cyclomatic)
  - [ ] DRY violations
  - [ ] Code smells

- **Architecture**
  - [ ] Separation of concerns
  - [ ] SOLID principles
  - [ ] Design patterns usage
  - [ ] Layer boundaries
  - [ ] Dependency direction

- **Best Practices**
  - [ ] Error handling
  - [ ] Null safety
  - [ ] Resource management
  - [ ] Concurrency handling
  - [ ] Testing approach

- **Maintainability**
  - [ ] Documentation quality
  - [ ] Code readability
  - [ ] Change impact radius
  - [ ] Tech debt level

### Data Analysis Checklist

- **Structure**
  - [ ] Normalization level
  - [ ] Data types appropriateness
  - [ ] Relationships clarity
  - [ ] Constraints definition

- **Consistency**
  - [ ] Naming conventions
  - [ ] Data format standardization
  - [ ] Validation rules
  - [ ] Default values

- **Performance**
  - [ ] Index usage
  - [ ] Query efficiency
  - [ ] Data size considerations
  - [ ] Caching opportunities

### Architecture Analysis Checklist

- **Structure**
  - [ ] Layer separation
  - [ ] Module cohesion
  - [ ] Coupling level
  - [ ] Dependency graph

- **Patterns**
  - [ ] Design patterns identification
  - [ ] Anti-patterns detection
  - [ ] Architectural patterns
  - [ ] Communication patterns

- **Scalability**
  - [ ] Growth readiness
  - [ ] Performance bottlenecks
  - [ ] Resource usage
  - [ ] Extensibility

---

## 🎯 Best Practices

### For AI Tools Using Agoy Agent

1. **Context First**
   - Selalu provide context yang cukup
   - Include relevant files
   - Mention constraints/requirements

2. **Be Specific**
   - Use parameters untuk fokus analysis
   - Specify output format yang diinginkan
   - Mention priority areas

3. **Iterative Approach**
   - Start dengan quick analysis
   - Deep dive pada areas yang perlu
   - Iterate based on findings

4. **Action-Oriented**
   - Fokus pada actionable recommendations
   - Prioritize by impact dan effort
   - Include implementation steps

### Command Chaining

Commands bisa di-chain untuk workflow kompleks:

```
1. /agoy.analisis.code --files="src/**/*.kt" --depth=quick
   → Get overview

2. /agoy.analisis.code --files="src/auth/*.kt" --depth=deep --focus=security
   → Deep dive on critical areas

3. /agoy.refactor.suggest --files="src/auth/*.kt"
   → Get refactoring recommendations

4. /agoy.spec.create --feature="Auth Improvements"
   → Create improvement spec
```

---

## 🔗 Integration Guidelines (v2.0)

### 🚀 Quick Start with CLI (NEW!)

Generate integration files automatically:

```bash
# Run CLI tool
./agoy-cli.py

# Follow prompts:
# 1. Select output language (Indonesian, English, etc.)
# 2. Select programming languages (Kotlin, JavaScript, etc.)
# 3. Select AI tools (Gemini CLI, GitHub Copilot, etc.)
# 4. Confirm and generate!
```

**Supported AI Tools:**
1. ✅ Gemini CLI
2. ✅ GitHub Copilot (VS Code)
3. ✅ Cursor
4. ✅ Claude (Cline)
5. ✅ Cline (VS Code)
6. ✅ Continue
7. ✅ OpenCode
8. ✅ Cody (Sourcegraph)

See [CLI documentation](./agoy-cli.py) for details.

---

### Manual Integration (Advanced)

#### For Gemini CLI

```bash
# Create .gemini-instructions.md in project root
# See: integrations/gemini-cli/GEMINI-INTEGRATION.md
gemini -p "$(cat .gemini-instructions.md)" "analyze this code"
```

#### For GitHub Copilot (VS Code)

```bash
# Create .github/copilot-instructions.md
# See: integrations/github-copilot/GITHUB-COPILOT-INTEGRATION.md
# Copilot will automatically read this file
```

#### For Cursor

```bash
# Create .cursorrules file
# See: integrations/cursor/.cursorrules
```

#### For Claude (Claude Desktop)

```bash
# Create .claude-instructions.md
# See: integrations/claude/CLAUDE-INTEGRATION.md
```

#### For Cline (VS Code)

```bash
# Create .vscode/cline-instructions.md
# See: integrations/cline/CLINE-INTEGRATION.md
```

#### For Other Tools

See complete guide: [core/ai-tool-compatibility.md](./core/ai-tool-compatibility.md)

---

## 📚 Learning Resources

### Understanding Agoy Commands

- **Start Simple:** Begin with `/agoy.analisis.code --depth=quick`
- **Read Reports:** Understand output format dan metrics
- **Iterate:** Gunakan findings untuk deeper analysis
- **Create Specs:** Document findings dengan `/agoy.spec.create`

### Customization

Agoy Agent bisa di-customize:
- Edit templates di `templates/`
- Add custom commands di section ini
- Adjust analysis criteria untuk project specifics
- Modify output formats

---

## 🚀 Quick Start Guide

### First Time Using Agoy

1. **Run Project Analysis**
   ```
   /agoy.analisis.architecture --scope=full --visualize=yes
   ```

2. **Check Code Quality**
   ```
   /agoy.analisis.code --files="src/**/*.kt" --depth=standard
   ```

3. **Get Recommendations**
   ```
   /agoy.ask.recommendation --context="Improve code quality based on analysis"
   ```

4. **Create Improvement Plan**
   ```
   /agoy.plan.create --based-on="analysis results"
   ```

### Common Workflows

#### Workflow 1: Code Review
```
1. /agoy.analisis.code --files="feature/*.kt" --depth=deep
2. Review report
3. /agoy.refactor.suggest --files="[critical-files]"
4. Implement suggestions
```

#### Workflow 2: New Feature Development
```
1. /agoy.spec.create --feature="Feature Name" --type=full
2. Review and refine spec
3. Implement based on spec
4. /agoy.spec.validate --spec-file="specs/feature.md"
```

#### Workflow 3: Performance Optimization
```
1. /agoy.analisis.performance --scope=full
2. Identify bottlenecks
3. /agoy.ask.recommendation --context="Performance optimization strategies"
4. Implement optimizations
5. Re-analyze untuk verify improvements
```

---

## 📝 Notes

- **Version Control:** Keep specs and reports in version control
- **Regular Analysis:** Run analysis regularly (weekly/sprint basis)
- **Documentation:** Update specs when implementation changes
- **Feedback Loop:** Use validation results untuk improve specs

---

## 🔄 Version History

- **v2.0.0** (Oct 30, 2025) - Multi-Language Revolution
  - ✅ Support untuk 12+ programming languages dengan language adapters
  - ✅ Dynamic acknowledgment system ("Siap, Bos!" untuk Indonesian, dll)
  - ✅ CLI tool untuk auto-generate integration files
  - ✅ Modular architecture (core + languages + i18n + integrations)
  - ✅ 8 AI tools fully supported dengan dedicated guides
  - ✅ Structured suggestion format dengan table A/B/C/D options
  - ✅ Clarification template dengan topic/context/question format
  - ✅ Human language support: Indonesian, English, Spanish, Japanese
  - See [WHATS-NEW-v2.0.md](./WHATS-NEW-v2.0.md) for migration guide

- **v1.0.0** (Oct 30, 2025) - Initial release
  - Core analysis commands (Kotlin-focused)
  - Spec-driven development support
  - Universal AI tool compatibility

---

## 📧 Support & Contribution

Untuk improvements atau custom commands:
1. Document use case
2. Propose command structure
3. Add to custom commands section
4. Test dengan different AI tools

---

**🤖 Agoy Agent - Making AI Analysis Smarter, Faster, Better**
