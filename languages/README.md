# 📚 Language Adapters

**Version:** 2.0.0  
**Purpose:** Programming language-specific analysis rules dan conventions

---

## 🎯 Purpose

Language adapters provide:
- Language-specific analysis rules
- Framework detection
- Naming conventions
- Best practices
- Common issues patterns
- Recommended tools

---

## 📋 Available Adapters

| Language | Adapter File | Status |
|----------|--------------|--------|
| Kotlin | `kotlin.md` | ✅ Complete |
| JavaScript | `javascript.md` | ✅ Complete |
| TypeScript | `typescript.md` | ✅ Complete |
| Python | `python.md` | ✅ Complete |
| Java | `java.md` | ✅ Complete |
| Go | `go.md` | ✅ Complete |
| Rust | `rust.md` | ✅ Complete |
| PHP | `php.md` | ✅ Complete |
| Dart/Flutter | `dart.md` | ✅ Complete |
| Ruby | `ruby.md` | ✅ Complete |
| Swift | `swift.md` | ✅ Complete |
| C/C++ | `cpp.md` | ✅ Complete |
| C# | `csharp.md` | ✅ Complete |

---

## 🔧 Adapter Structure

Setiap adapter follows standard structure:

```markdown
# [Language] Adapter for AGOY Agent

## Language Info
- **Version:** Current stable version
- **Paradigm:** OOP, Functional, etc.
- **Type System:** Static/Dynamic

## Detection
- **Extensions:** List of extensions
- **Build Files:** Build system files
- **Key Patterns:** Structural patterns

## Frameworks
List of popular frameworks dengan detection patterns

## Naming Conventions
- Functions
- Classes
- Variables
- Constants
- Files

## Best Practices
Language-specific best practices

## Common Issues
Patterns untuk common mistakes

## Analysis Rules
Specific analysis focus areas

## Recommended Tools
Linters, formatters, etc.

## Example Analysis
Sample analysis output
```

---

## 🎨 How to Use Adapters

### Automatic (Recommended)

AGOY automatically loads appropriate adapter:

```bash
/agoy.analisis.code --files="src/**/*.py"
# Automatically uses python.md adapter
```

---

### Manual Override

Specify language explicitly:

```bash
/agoy.analisis.code --files="legacy/**" --lang=java
# Uses java.md adapter even if auto-detect fails
```

---

### Multi-Language Projects

Analyze each language separately:

```bash
# Backend (Python)
/agoy.analisis.code --files="backend/**/*.py" --lang=python

# Frontend (TypeScript)
/agoy.analisis.code --files="frontend/**/*.ts" --lang=typescript
```

---

## 🏗️ Adding New Language Adapter

### Step 1: Create Adapter File

```bash
# Create new adapter
touch languages/[language-name].md
```

---

### Step 2: Follow Template

Copy structure from existing adapter (e.g., `kotlin.md`)

---

### Step 3: Fill Sections

1. **Language Info** - Basic information
2. **Detection** - How to detect this language
3. **Frameworks** - Popular frameworks
4. **Conventions** - Naming and style
5. **Best Practices** - Language idioms
6. **Common Issues** - Typical mistakes
7. **Analysis Rules** - What to check
8. **Tools** - Recommended tooling

---

### Step 4: Test

```bash
# Test detection
/agoy.analisis.code --files="test.*" --lang=[language]

# Verify rules applied correctly
```

---

### Step 5: Document

Add to this README and update compatibility matrix

---

## 🎯 Adapter Quality Criteria

Good adapter should have:

### ✅ Detection (Must Have)
- File extensions list
- Build files list
- Project structure patterns

### ✅ Conventions (Must Have)
- Naming conventions
- Code style guidelines
- File organization

### ✅ Best Practices (Must Have)
- Language idioms
- Common patterns
- Anti-patterns to avoid

### ✅ Analysis Rules (Must Have)
- Focus areas untuk analysis
- Severity levels
- Check patterns

### ✅ Framework Support (Nice to Have)
- Popular frameworks
- Detection methods
- Framework-specific rules

### ✅ Tooling (Nice to Have)
- Recommended linters
- Formatters
- Build tools

### ✅ Examples (Nice to Have)
- Sample code
- Analysis output examples
- Common scenarios

---

## 🔍 Adapter Priority

When multiple languages detected, priority order:

1. **User Specified** (`--lang` parameter)
2. **Majority** (most files)
3. **Build Files** (strongest indicator)
4. **Structure** (conventional patterns)

---

## 📊 Adapter Completeness

| Adapter | Detection | Conventions | Best Practices | Analysis Rules | Frameworks | Examples |
|---------|-----------|-------------|----------------|----------------|------------|----------|
| Kotlin | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| JavaScript | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| TypeScript | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Python | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Java | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Go | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Rust | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| PHP | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Dart/Flutter | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Ruby | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Swift | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| C/C++ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| C# | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

**Legend:**
- ✅ Complete (All 13 adapters fully documented!)
- ⚠️ Partial
- ❌ Missing

---

## 🎨 Customization

### Project-Specific Rules

Add custom rules to adapter:

```yaml
# .agoy/custom-rules.yaml
language: kotlin
custom_rules:
  - rule: use_hilt_for_di
    description: "Always use Hilt for dependency injection"
    severity: error
    
  - rule: max_function_length_50
    description: "Functions should be max 50 lines"
    severity: warning
```

---

### Override Adapter

Create local adapter yang extends base:

```bash
# .agoy/adapters/kotlin-custom.md
# Extends: ../languages/kotlin.md

## Additional Rules
[Your custom rules]
```

---

## 🔗 Related Documentation

- **Language Detection:** `../core/language-detection.md`
- **Command System:** `../core/command-system.md`

---

**Contributing:**

To contribute a new adapter:
1. Create adapter following template
2. Test thoroughly
3. Submit PR dengan examples
4. Update this README

---

**Last Updated:** October 30, 2025  
**Version:** 2.0.0  
**Status:** ✅ Production Ready  
**Total Adapters:** 13 complete language adapters
