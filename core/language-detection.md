# 🔍 AGOY Language Detection System

**Version:** 2.0.0  
**Purpose:** Automatic programming language detection dan adapter selection

---

## 🎯 Detection Philosophy

AGOY Agent automatically detects programming language dari:
1. **File Extensions** - Primary detection method
2. **Build Files** - Framework dan dependency detection
3. **Project Structure** - Conventional directory patterns
4. **Config Files** - Language-specific configurations

---

## 🔧 Detection Process

### Step 1: File Extension Analysis

```
Input: --files="src/main/**"

Process:
1. Scan all files in path
2. Count file extensions
3. Determine primary language by majority

Example:
- 45x .kt files → Kotlin
- 3x .xml files → Configuration
- 1x .gradle.kts → Build script

Result: Primary Language = Kotlin
```

---

### Step 2: Build File Detection

**Purpose:** Confirms language dan detects frameworks

```
Detected Files:
- build.gradle.kts → Kotlin + Gradle
- package.json → JavaScript/TypeScript + npm
- requirements.txt → Python + pip
- pom.xml → Java + Maven
- go.mod → Go
- Cargo.toml → Rust
```

---

### Step 3: Project Structure Analysis

**Purpose:** Identifies conventions dan best practices

```
Example: Kotlin Android Project
src/
  main/
    kotlin/            ← Kotlin source
    res/              ← Android resources
    AndroidManifest.xml ← Android marker

Result: Kotlin + Android framework
```

---

### Step 4: Config File Analysis

**Purpose:** Fine-tunes detection

```
Detected:
- tsconfig.json → TypeScript
- .eslintrc → JavaScript tooling
- pytest.ini → Python testing
- Gemfile → Ruby
```

---

## 📋 Supported Languages

### 1. Kotlin

**Extensions:** `.kt`, `.kts`

**Build Files:**
- `build.gradle.kts` - Gradle Kotlin DSL
- `settings.gradle.kts` - Gradle settings
- `pom.xml` - Maven (less common)

**Project Patterns:**
```
src/
  main/kotlin/
  test/kotlin/
```

**Frameworks Detected:**
- Android (AndroidManifest.xml, compose markers)
- Spring Boot (application.properties, @SpringBootApplication)
- Ktor (Application.kt, routing markers)

**Analysis Rules:**
- Naming: camelCase for functions/properties, PascalCase for classes
- Null safety: Enforce nullable types
- Coroutines: Async/await patterns
- Data classes: Immutability checks

---

### 2. JavaScript

**Extensions:** `.js`, `.mjs`, `.cjs`

**Build Files:**
- `package.json` - npm/yarn packages
- `package-lock.json` - npm lock
- `yarn.lock` - Yarn lock

**Project Patterns:**
```
src/
  components/
  utils/
  index.js
```

**Frameworks Detected:**
- React (react dependency, JSX patterns)
- Node.js (require/module.exports)
- Express (app.listen, routing)
- Vue (vue dependency, .vue files)

**Analysis Rules:**
- Naming: camelCase for everything
- Async: Promises, async/await
- ES6+: Arrow functions, destructuring
- Modules: import/export

---

### 3. TypeScript

**Extensions:** `.ts`, `.tsx`

**Build Files:**
- `tsconfig.json` - TypeScript config
- `package.json` - npm packages

**Project Patterns:**
```
src/
  @types/         ← Type definitions
  components/
  index.ts
```

**Frameworks Detected:**
- React + TypeScript (.tsx files)
- Angular (angular.json, @Component)
- Next.js (next.config.js)
- NestJS (nest-cli.json)

**Analysis Rules:**
- Type safety: Explicit types required
- Interfaces: Prefer interfaces over types
- Strict mode: Enable strict checks
- Null safety: strictNullChecks

---

### 4. Python

**Extensions:** `.py`, `.pyw`

**Build Files:**
- `requirements.txt` - pip packages
- `Pipfile` - pipenv
- `pyproject.toml` - Poetry
- `setup.py` - setuptools

**Project Patterns:**
```
src/
  __init__.py
  module/
    __init__.py
```

**Frameworks Detected:**
- Django (settings.py, urls.py)
- Flask (app.py, Flask markers)
- FastAPI (FastAPI, async def)
- Data Science (pandas, numpy imports)

**Analysis Rules:**
- Naming: snake_case for functions/variables
- Type hints: PEP 484 annotations
- PEP 8: Style guide compliance
- Docstrings: Google or NumPy style

---

### 5. Java

**Extensions:** `.java`

**Build Files:**
- `pom.xml` - Maven
- `build.gradle` - Gradle
- `build.xml` - Ant

**Project Patterns:**
```
src/
  main/java/
    com/company/
  test/java/
```

**Frameworks Detected:**
- Spring Boot (@SpringBootApplication)
- Spring MVC (@Controller, @RestController)
- Hibernate (persistence.xml)
- Android (AndroidManifest.xml, old Android)

**Analysis Rules:**
- Naming: camelCase for methods, PascalCase for classes
- SOLID principles
- Design patterns
- Exception handling

---

### 6. Go

**Extensions:** `.go`

**Build Files:**
- `go.mod` - Go modules
- `go.sum` - Dependency checksums

**Project Patterns:**
```
cmd/
  app/
    main.go
pkg/
internal/
```

**Frameworks Detected:**
- Gin (gin.Engine)
- Echo (echo.Echo)
- Standard lib (net/http)

**Analysis Rules:**
- Naming: camelCase, exported = PascalCase
- Error handling: Explicit error returns
- Goroutines: Concurrency patterns
- Interfaces: Small interfaces

---

### 7. Rust

**Extensions:** `.rs`

**Build Files:**
- `Cargo.toml` - Cargo config
- `Cargo.lock` - Dependency lock

**Project Patterns:**
```
src/
  main.rs    or
  lib.rs
  modules/
```

**Frameworks Detected:**
- Actix Web (actix-web)
- Rocket (rocket)
- Tokio (async runtime)

**Analysis Rules:**
- Ownership: Borrow checker rules
- Memory safety: No unsafe unless justified
- Error handling: Result<T, E> pattern
- Traits: Interface patterns

---

### 8. PHP

**Extensions:** `.php`

**Build Files:**
- `composer.json` - Composer packages
- `composer.lock` - Lock file

**Project Patterns:**
```
src/
  Controller/
  Model/
  View/
public/
  index.php
```

**Frameworks Detected:**
- Laravel (artisan, Laravel namespace)
- Symfony (symfony/symfony)
- WordPress (wp-config.php)

**Analysis Rules:**
- PSR standards (PSR-1, PSR-2, PSR-4)
- Type hints: PHP 7+ types
- Namespaces: PSR-4 autoloading
- Security: SQL injection, XSS checks

---

### 9. Ruby

**Extensions:** `.rb`

**Build Files:**
- `Gemfile` - Bundler gems
- `Gemfile.lock` - Lock file

**Project Patterns:**
```
app/
  models/
  controllers/
  views/
lib/
```

**Frameworks Detected:**
- Rails (config/application.rb)
- Sinatra (sinatra gem)
- RSpec (spec/ directory)

**Analysis Rules:**
- Naming: snake_case for methods/variables
- Conventions: "Ruby way" idioms
- Blocks: Proper use of blocks/procs
- Metaprogramming: Sensible usage

---

### 10. Swift

**Extensions:** `.swift`

**Build Files:**
- `Package.swift` - Swift Package Manager
- `.xcodeproj/` - Xcode project

**Project Patterns:**
```
Sources/
  App/
Tests/
```

**Frameworks Detected:**
- SwiftUI (View protocol, @State)
- UIKit (UIViewController)
- Vapor (vapor dependency)

**Analysis Rules:**
- Naming: camelCase, PascalCase for types
- Optionals: Proper unwrapping
- ARC: Memory management
- Protocol-oriented: Swift idioms

---

### 11. C/C++

**Extensions:** `.c`, `.cpp`, `.cc`, `.h`, `.hpp`

**Build Files:**
- `CMakeLists.txt` - CMake
- `Makefile` - Make
- `meson.build` - Meson

**Project Patterns:**
```
src/
  main.cpp
include/
  headers.h
```

**Analysis Rules:**
- Memory: Proper allocation/deallocation
- Pointers: Safe pointer usage
- RAII: Resource management (C++)
- Modern C++: C++11/14/17/20 features

---

### 12. C#

**Extensions:** `.cs`

**Build Files:**
- `.csproj` - Project file
- `.sln` - Solution file
- `packages.config` - NuGet (old)

**Project Patterns:**
```
src/
  Controllers/
  Models/
  Views/
```

**Frameworks Detected:**
- ASP.NET Core (Program.cs, Startup.cs)
- Unity (MonoBehaviour)
- Xamarin (Xamarin.Forms)

**Analysis Rules:**
- Naming: PascalCase for public members
- LINQ: Proper usage
- async/await: Async patterns
- IDisposable: Resource cleanup

---

## 🔄 Detection Algorithm

```python
def detect_language(project_path):
    # Step 1: Scan file extensions
    extensions = scan_extensions(project_path)
    primary_lang = get_majority_language(extensions)
    
    # Step 2: Detect build files
    build_files = find_build_files(project_path)
    framework = detect_framework(build_files)
    
    # Step 3: Analyze structure
    structure = analyze_structure(project_path)
    conventions = detect_conventions(structure)
    
    # Step 4: Load language adapter
    adapter = load_adapter(primary_lang, framework)
    
    return {
        'language': primary_lang,
        'framework': framework,
        'conventions': conventions,
        'adapter': adapter
    }
```

---

## 🎨 Language Adapter Interface

Setiap language adapter implements standard interface:

```yaml
# Language Adapter Structure

language: kotlin
version: "1.9.0"

extensions:
  - .kt
  - .kts

build_files:
  - build.gradle.kts
  - settings.gradle.kts

frameworks:
  - name: android_compose
    markers: [AndroidManifest.xml, compose.ui]
  - name: spring_boot
    markers: [@SpringBootApplication]

naming_conventions:
  functions: camelCase
  classes: PascalCase
  constants: UPPER_SNAKE_CASE
  files: PascalCase.kt

best_practices:
  - rule: use_val_over_var
    description: "Prefer immutable values"
    severity: warning
  
  - rule: explicit_types_public_api
    description: "Public API should have explicit types"
    severity: error

common_issues:
  - pattern: "var.*=.*null"
    message: "Avoid nullable var, prefer val"
    severity: warning
  
  - pattern: "!!\\."
    message: "Avoid !! operator, use safe calls"
    severity: error

analysis_focus:
  - null_safety
  - coroutine_patterns
  - memory_leaks
  - performance

file_patterns:
  source: "src/main/kotlin/**"
  test: "src/test/kotlin/**"
  resources: "src/main/resources/**"
```

---

## 🔧 Manual Override

User bisa override auto-detection:

```bash
# Auto-detect
/agoy.analisis.code --files="src/**"

# Manual specify
/agoy.analisis.code --files="src/**" --lang=kotlin

# With framework
/agoy.analisis.code --files="src/**" --lang=kotlin --framework=android-compose
```

---

## 🎯 Multi-Language Projects

For polyglot projects:

```bash
# Analyze each language separately
/agoy.analisis.code --files="backend/**/*.py" --lang=python
/agoy.analisis.code --files="frontend/**/*.ts" --lang=typescript

# Or specify in batch
/agoy.analisis.architecture --scope=full
# Agoy will detect and analyze each language with appropriate adapter
```

---

## 📊 Detection Confidence

Detection result includes confidence score:

```json
{
  "language": "kotlin",
  "confidence": 0.95,
  "evidence": {
    "extensions": 45,
    "build_files": ["build.gradle.kts"],
    "structure": "standard",
    "framework": "android-compose"
  },
  "alternatives": [
    {"language": "java", "confidence": 0.05}
  ]
}
```

**Confidence Levels:**
- `> 0.9` - High confidence, proceed automatically
- `0.7 - 0.9` - Medium, may ask confirmation
- `< 0.7` - Low, ask user to specify

---

## 🚨 Edge Cases

### Mixed Extensions

```
Project with .kt and .java files:
→ Count: 30x .kt, 5x .java
→ Primary: Kotlin (86%)
→ Secondary: Java (14%)
→ Action: Analyze as Kotlin project with Java legacy code
```

---

### No Build Files

```
Project without build files:
→ Detection: Only by extensions
→ Framework: Unknown
→ Action: Use generic language rules, ask for framework if needed
```

---

### Ambiguous Structure

```
Non-standard structure:
→ Detection: Extensions + heuristics
→ Confidence: Lower
→ Action: Proceed with caution, may ask confirmation
```

---

## 🔗 Related Documentation

- **Command System:** `command-system.md`
- **Response Protocol:** `response-protocol.md`
- **Language Adapters:** `../languages/`

---

**Last Updated:** October 30, 2025  
**Version:** 2.0.0  
**Status:** ✅ Production Ready
