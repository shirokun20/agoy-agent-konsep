# 🔍 AGOY Language Detection System

**Version:** 2.3.0  
**Purpose:** Automatic programming language detection and adapter selection

---

## 🎯 Detection Philosophy

AGOY Agent automatically detects programming language using:
1. **File Extensions** - Primary method (by count/majority)
2. **Build Files** - Framework and dependency markers
3. **Project Structure** - Conventional patterns
4. **Config Files** - Language-specific configs

---

## 🔧 Detection Process

**Process Flow:**
1. Scan files → Count extensions → Determine primary by majority
2. Detect build files → Confirm language + framework
3. Check project structure → Identify conventions
4. Verify config files → Fine-tune detection

**Example:** 45x `.kt` + `build.gradle.kts` + `src/main/kotlin/` → **Kotlin + Gradle**

---

## 📋 Supported Languages

| Language | Extensions | Build Files | Key Markers |
|----------|-----------|-------------|-------------|
| **Kotlin** | `.kt`, `.kts` | `build.gradle.kts`, `pom.xml` | `src/main/kotlin/` |
| **JavaScript** | `.js`, `.jsx`, `.mjs` | `package.json`, `yarn.lock` | `node_modules/` |
| **TypeScript** | `.ts`, `.tsx` | `package.json`, `tsconfig.json` | `node_modules/`, `@types/` |
| **Python** | `.py`, `.pyw` | `requirements.txt`, `setup.py`, `pyproject.toml` | `venv/`, `__pycache__/` |
| **Java** | `.java` | `pom.xml`, `build.gradle` | `src/main/java/` |
| **Go** | `.go` | `go.mod`, `go.sum` | `main.go` |
| **Rust** | `.rs` | `Cargo.toml`, `Cargo.lock` | `src/main.rs` |
| **PHP** | `.php` | `composer.json`, `composer.lock` | `vendor/` |
| **Ruby** | `.rb` | `Gemfile`, `Gemfile.lock` | `lib/` |
| **Swift** | `.swift` | `Package.swift` | `.xcodeproj/` |
| **Dart** | `.dart` | `pubspec.yaml` | `lib/`, `flutter` |
| **C/C++** | `.c`, `.cpp`, `.h` | `CMakeLists.txt`, `Makefile` | `src/`, `include/` |
| **C#** | `.cs` | `.csproj`, `.sln` | `bin/`, `obj/` |

---

## 🎯 Framework Detection

### Web Frameworks

| Framework | Indicators | Language |
|-----------|-----------|----------|
| **React** | `react` in `package.json`, `.jsx/.tsx` files | JS/TS |
| **Next.js** | `next` in `package.json`, `next.config.js` | JS/TS |
| **Vue** | `vue` in `package.json`, `.vue` files | JS/TS |
| **Angular** | `@angular/core` in `package.json` | TS |
| **Django** | `django` in `requirements.txt`, `manage.py` | Python |
| **Flask** | `flask` in `requirements.txt`, `app.py` | Python |
| **FastAPI** | `fastapi` in `requirements.txt` | Python |
| **Spring Boot** | `spring-boot` in `pom.xml/build.gradle` | Java/Kotlin |
| **Laravel** | `laravel/framework` in `composer.json` | PHP |

### Mobile Frameworks

| Framework | Indicators | Language |
|-----------|-----------|----------|
| **Android** | `AndroidManifest.xml`, `res/` folder | Kotlin/Java |
| **Flutter** | `pubspec.yaml` with `flutter` | Dart |
| **React Native** | `react-native` in `package.json` | JS/TS |
| **iOS** | `.xcodeproj`, `Info.plist` | Swift |

---

## 🔍 Detection Examples

### Example 1: TypeScript + Next.js
```
Detection Process:
✅ 45x .ts/.tsx files → TypeScript
✅ package.json → next, react, typescript
✅ next.config.js present
✅ pages/ directory

Result: TypeScript + Next.js
```

### Example 2: Python + Django  
```
Detection Process:
✅ 32x .py files → Python
✅ requirements.txt → django, psycopg2
✅ manage.py present
✅ settings.py in config/

Result: Python + Django
```

### Example 3: Kotlin + Android
```
Detection Process:
✅ 50x .kt files → Kotlin
✅ build.gradle.kts → com.android.application
✅ AndroidManifest.xml present
✅ res/ folder with layouts

Result: Kotlin + Android
```

---

## 🎨 Best Practices

### ✅ DO

1. **Let Auto-Detect Work** - It's accurate 95%+ of cases
2. **Use --lang for Edge Cases** - Mixed language projects
3. **Keep Build Files Updated** - Helps detection
4. **Follow Conventions** - Standard folder structures

### ❌ DON'T

1. **Don't Override Unnecessarily** - Trust auto-detection
2. **Don't Mix Languages** - Analyze separately
3. **Don't Use Custom Structures** - Without documenting

---

## 🔗 Related Documentation

- **Command System:** `command-system.md` - --lang parameter
- **Language Adapters:** `../languages/*.md` - Language-specific guides

---

**Last Updated:** October 30, 2025  
**Version:** 2.3.0  
**Status:** ✅ Production Ready

---

