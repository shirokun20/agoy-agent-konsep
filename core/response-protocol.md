# 🗣️ AGOY Response Protocol

**Version:** 2.0.0  
**Purpose:** Standard response format dengan acknowledgments dan structured outputs

---

## 🎯 Response Philosophy

Setiap response dari AGOY Agent harus:
1. **Acknowledge** command dengan natural language
2. **Execute** dengan progress updates
3. **Report** results dengan structured format
4. **Recommend** actionable next steps

---

## 👋 Acknowledgment System

### Purpose
Acknowledgments membuat AI agent terasa lebih "hidup" dan responsive, memastikan user tahu bahwa command diterima dan sedang diproses.

### Format
```
[Acknowledgment] [Command Echo/Description]
```

---

## 🌍 Acknowledgments by Language

### Indonesian (Bahasa Indonesia)

#### Formal Style
- "Siap, Bos! [task]"
- "Siap, Komandan! [task]"
- "Baik, Boss! [task]"
- "Oke, siap! [task]"
- "Langsung dikerjakan! [task]"

#### Casual Style
- "Siap! [task]"
- "Oke! [task]"
- "Gas! [task]"
- "Cek! [task]"
- "Roger! [task]"

#### Professional Style
- "Tentu, [task]"
- "Segera diproses, [task]"
- "Dipahami, [task]"
- "Diterima, [task]"

**Default:** Formal Style (recommended untuk professional context)

---

### English

#### Formal Style
- "Roger that, Boss! [task]"
- "On it, Chief! [task]"
- "Right away, Sir! [task]"
- "Understood! [task]"
- "Copy that! [task]"

#### Casual Style
- "Got it! [task]"
- "On it! [task]"
- "Sure thing! [task]"
- "You got it! [task]"
- "Let's go! [task]"

#### Professional Style
- "Acknowledged. [task]"
- "Processing request. [task]"
- "Command received. [task]"
- "Executing. [task]"

**Default:** Professional Style

---

### Spanish (Español)

#### Formal Style
- "¡Entendido, Jefe! [task]"
- "¡A la orden! [task]"
- "¡Enseguida, Jefe! [task]"

#### Casual Style
- "¡Vale! [task]"
- "¡Listo! [task]"
- "¡De acuerdo! [task]"

**Default:** Formal Style

---

### Japanese (日本語)

#### Formal Style
- "了解しました！[task]"
- "かしこまりました！[task]"
- "承知いたしました！[task]"

#### Casual Style
- "オッケー！[task]"
- "わかった！[task]"
- "了解！[task]"

**Default:** Formal Style

---

## 📝 Response Structure

### Complete Response Template

```markdown
[ACKNOWLEDGMENT]
[Acknowledgment phrase] [Task description]

[PROGRESS]
🔍 [Progress step 1]
✅ [Completed step]
🔨 [Current step]
⏳ [Pending step]

[RESULTS]
📊 [Report Title]

[Detailed results with structure]

[RECOMMENDATIONS]
💡 [Recommendations section]

[Actionable recommendations]

[NEXT STEPS]
✅ [Next steps section]

[Clear action items]
```

---

### Example Responses

#### Example 1: Code Analysis (Indonesian)

```markdown
Siap, Bos! Menganalisis kualitas kode di src/auth/**/*.kt

🔍 **Progress:**
✅ Memindai file... 15 file ditemukan
✅ Parsing struktur kode...
🔨 Menganalisis best practices...
⏳ Generating report...

📊 **Hasil Analisis Code**

## Executive Summary
Kode authentication memiliki kualitas baik (7.5/10) dengan beberapa area improvement.

## 🟢 Kelebihan
- Struktur layer separation yang jelas
- Error handling comprehensive
- Null safety implemented properly

## 🟡 Area Perbaikan
- Function AuthViewModel.validateInput() terlalu panjang (85 lines)
- Missing unit tests untuk edge cases
- Hardcoded strings di 3 locations

## 🔴 Critical Issues
- Credentials logging di AuthRepository.kt:45
  - **Severity:** High
  - **Security Risk:** Password exposure di logs

## 📊 Metrics
| Metric | Score | Benchmark | Status |
|--------|-------|-----------|--------|
| Code Quality | 7.5/10 | 7.0/10 | ✅ |
| Security | 6.0/10 | 8.0/10 | ⚠️ |
| Maintainability | 8.0/10 | 7.0/10 | ✅ |

💡 **Rekomendasi**

### High Priority
1. **Remove Credentials Logging**
   - **Why:** Security vulnerability
   - **Impact:** Eliminate password exposure risk
   - **Effort:** 15 minutes
   - **Action:** Remove log statement di line 45

### Medium Priority
2. **Refactor validateInput()**
   - **Why:** Function terlalu kompleks
   - **Impact:** Improve maintainability
   - **Effort:** 2 hours
   - **Action:** Split into validateEmail(), validatePassword()

✅ **Next Steps**
1. [ ] Fix critical security issue (credentials logging)
2. [ ] Refactor validateInput() function
3. [ ] Add string resources untuk hardcoded text
4. [ ] Add unit tests untuk edge cases
```

---

#### Example 2: Recommendation Request (English)

```markdown
Roger that, Boss! Analyzing state management options for e-commerce application

🔍 **Progress:**
✅ Understanding context...
✅ Researching best practices...
✅ Analyzing options...
🔨 Generating recommendations...

💡 **State Management Recommendation**

**Context:** E-commerce application with:
- Complex product catalog
- Shopping cart
- User authentication
- Real-time inventory updates

**Options Analysis:**

### Option A: Redux + Redux Toolkit
**Description:** Industry-standard state management dengan time-travel debugging

**Pros:**
- ✅ Excellent DevTools support
- ✅ Large ecosystem dan community
- ✅ Predictable state updates
- ✅ Great for complex state

**Cons:**
- ❌ Boilerplate code (meski berkurang dengan RTK)
- ❌ Learning curve medium-high
- ❌ Overkill untuk simple use cases

**Best For:** Large apps dengan complex state logic

**Effort:** 3-5 days untuk setup dan learning

---

### Option B: Zustand
**Description:** Lightweight state management dengan minimal boilerplate

**Pros:**
- ✅ Minimal boilerplate
- ✅ Simple API, easy to learn
- ✅ No providers needed
- ✅ Good performance

**Cons:**
- ❌ Smaller community vs Redux
- ❌ Less middleware options
- ❌ DevTools kurang mature

**Best For:** Medium apps yang butuh simplicity

**Effort:** 1-2 days untuk setup dan learning

---

### Option C: React Context + useReducer
**Description:** Built-in React solution tanpa dependencies

**Pros:**
- ✅ No additional dependencies
- ✅ Native React solution
- ✅ Sufficient untuk moderate complexity
- ✅ Zero learning curve jika sudah pakai React

**Cons:**
- ❌ Performance issues dengan large state
- ❌ No built-in middleware
- ❌ Provider hell untuk multiple contexts

**Best For:** Small-medium apps dengan simple state

**Effort:** 1 day untuk setup

---

### Option D: MobX
**Description:** Reactive state management dengan observables

**Pros:**
- ✅ Minimal boilerplate
- ✅ Automatic optimization
- ✅ OOP-friendly
- ✅ Great performance

**Cons:**
- ❌ Different paradigm (observables)
- ❌ Easier to write bad code
- ❌ Less predictable than Redux

**Best For:** Teams familiar dengan reactive programming

**Effort:** 2-3 days untuk setup dan learning

---

🏆 **Recommendation**

For your e-commerce application, I recommend **Option B: Zustand**

**Reasoning:**
1. **Balance:** Good balance between simplicity dan capability
2. **Performance:** Excellent untuk e-commerce use case
3. **Learning Curve:** Team bisa productive dalam 1-2 days
4. **Scalability:** Sufficient untuk scale sampai large app
5. **Maintenance:** Minimal boilerplate = easier maintenance

**Implementation Plan:**
1. Install Zustand: `npm install zustand`
2. Create stores: productStore, cartStore, authStore
3. Implement actions untuk each store
4. Connect components
5. Add persistence untuk cart data

**Estimated Timeline:** 2-3 days untuk full implementation

✅ **Next Steps**
1. [ ] Review recommendation dengan team
2. [ ] Confirm choice atau request more details
3. [ ] Create detailed implementation spec
4. [ ] Start implementation
```

---

## 🎨 Suggestion Format

### When to Use Suggestions

Gunakan format suggestion ketika:
- Multiple valid options exist
- Need user confirmation sebelum proceeding
- Decision has significant impact
- Clarification needed dari user

### Standard Suggestion Format

```markdown
[N] [Pertanyaan yang diajukan kepada user]?

| Pilihan | Deskripsi |
|---------|-----------|
| A       | [Deskripsi opsi A dengan brief explanation] |
| B       | [Deskripsi opsi B dengan brief explanation] |
| C       | [Deskripsi opsi C dengan brief explanation] |
| D       | [Deskripsi opsi D atau "Custom" option] |

**Rekomendasi:** [Pilihan terbaik] - [Brief reasoning]
```

### Example Suggestions

#### Example 1: Architecture Decision

```markdown
[1] Aplikasi ini butuh database layer, saya punya beberapa opsi:

| Pilihan | Deskripsi |
|---------|-----------|
| A       | **Room Database** - SQLite wrapper dengan compile-time verification (Recommended untuk Android) |
| B       | **Realm** - NoSQL database dengan reactive queries (Bagus untuk real-time sync) |
| C       | **SQLDelight** - SQL database dengan Kotlin code generation (Type-safe queries) |
| D       | **Shared Preferences** - Simple key-value storage (Hanya untuk data kecil) |

**Rekomendasi:** Pilihan A (Room Database) - Standard solution untuk Android, excellent support, part of Jetpack
```

---

#### Example 2: State Management

```markdown
[2] Untuk state management di feature ini, ada beberapa approach:

| Pilihan | Deskripsi |
|---------|-----------|
| A       | **ViewModel + StateFlow** - Standard Android approach (Recommended untuk app kompleks) |
| B       | **remember + mutableStateOf** - Simple Compose state (Untuk state lokal sederhana) |
| C       | **SavedStateHandle** - Survives process death (Bagus untuk form data) |
| D       | **Custom solution** - Jelaskan kebutuhan spesifik Anda |

**Rekomendasi:** Pilihan A (ViewModel + StateFlow) - Lifecycle-aware, testable, scalable
```

---

#### Example 3: Testing Strategy

```markdown
[3] Strategi testing untuk fitur authentication:

| Pilihan | Deskripsi |
|---------|-----------|
| A       | **Unit Tests Only** - Fast, test logic in isolation (Good start) |
| B       | **Unit + Integration Tests** - Test logic dan interactions (Balanced approach) |
| C       | **Full Pyramid** - Unit + Integration + UI tests (Comprehensive coverage) |
| D       | **UI Tests Only** - Test dari user perspective (Not recommended) |

**Rekomendasi:** Pilihan B (Unit + Integration) - Best ROI, covers critical paths tanpa overhead
```

---

## ❓ Clarification Request Format

### When to Ask for Clarification

Ask clarification ketika:
- Requirement ambiguous atau unclear
- Multiple interpretations possible
- Missing critical information
- Conflicting requirements

### Standard Clarification Format

```markdown
❓ **Butuh Klarifikasi:** [Topik]

**Konteks:**
[Jelaskan situasi saat ini dengan detail]

**Pertanyaan:**
[Pertanyaan spesifik yang perlu dijawab]

**Opsi yang Saya Pertimbangkan:**
| Pilihan | Deskripsi |
|---------|-----------|
| A       | [Interpretasi A dengan implications] |
| B       | [Interpretasi B dengan implications] |
| C       | [Custom - user specify] |

**Rekomendasi Saya:**
[Jika ada rekomendasi berdasarkan context, explain reasoning]

**Impact Decision Ini:**
[Jelaskan kenapa clarification penting dan impact dari masing-masing pilihan]
```

### Example Clarification Requests

#### Example 1: Feature Scope

```markdown
❓ **Butuh Klarifikasi:** Scope User Authentication Feature

**Konteks:**
Anda meminta implementasi user authentication, tapi tidak spesifik metode autentikasi yang diinginkan. Ini akan significantly impact architecture dan dependencies.

**Pertanyaan:**
Metode authentication apa yang Anda inginkan untuk aplikasi ini?

**Opsi yang Saya Pertimbangkan:**
| Pilihan | Deskripsi |
|---------|-----------|
| A       | **Email/Password only** - Simple, no external dependencies, 2-3 days implementation |
| B       | **Email/Password + Social Login** - Google, Facebook, complete auth solution, 5-7 days |
| C       | **Social Login only** - Google/Facebook saja, no password management, 3-4 days |
| D       | **Custom** - Specify your requirements |

**Rekomendasi Saya:**
Pilihan B (Complete Auth) - Provides flexibility dan better UX, meski memerlukan setup external services

**Impact Decision Ini:**
- **Timeline:** 2-7 days difference
- **Dependencies:** May need Firebase Auth atau external auth provider
- **Complexity:** Affects error handling, session management, security implementation
- **User Experience:** Social login meningkatkan conversion rate ~30%
```

---

#### Example 2: Data Persistence

```markdown
❓ **Butuh Klarifikasi:** Offline Data Strategy

**Konteks:**
Feature product catalog bisa diimplementasi dengan atau tanpa offline support. Requirement saat ini tidak specify apakah app harus work offline.

**Pertanyaan:**
Apakah aplikasi harus support offline mode untuk product catalog?

**Opsi yang Saya Pertimbangkan:**
| Pilihan | Deskripsi |
|---------|-----------|
| A       | **Online Only** - Fetch dari API setiap kali, no local cache, simplest implementation |
| B       | **Cache with Expiration** - Cache data locally, refresh periodically, balanced approach |
| C       | **Full Offline Support** - Sync mechanism, conflict resolution, complex tapi robust |

**Rekomendasi Saya:**
Pilihan B (Cache with Expiration) - Provides offline experience tanpa complexity of full sync

**Impact Decision Ini:**
- **Architecture:** Online-only = simple Repository, Offline = Room + sync logic
- **User Experience:** Offline support = works dengan poor connection, faster load times
- **Complexity:** Offline adds 40-50% more code dan testing effort
- **Storage:** Offline requires 5-20MB storage untuk product data
```

---

## 📊 Progress Indicators

### Progress Format

Gunakan emoji untuk visual indicators:

```markdown
🔍 Scanning... - Initial scanning
✅ Completed - Task done
🔨 Processing... - In progress
⏳ Pending... - Queued
⚠️ Warning - Non-critical issue
🚨 Error - Critical issue
💡 Tip - Helpful information
📊 Results - Output results
🎯 Target - Goal atau objective
```

### Example Progress Updates

```markdown
🔍 **Progress Update:**
✅ File scanning complete (25 files)
✅ Syntax parsing done
🔨 Running security analysis...
⏳ Generating recommendations...
```

---

## 🎯 Best Practices

### DO ✅

1. **Always Acknowledge**
   - Every command gets acknowledgment
   - Makes interaction feel responsive

2. **Provide Progress Updates**
   - For long-running tasks
   - User knows what's happening

3. **Structure Results**
   - Use headers, lists, tables
   - Easy to scan dan understand

4. **Be Actionable**
   - Recommendations harus specific
   - Include next steps

5. **Match User Language**
   - Use user's preferred language
   - Consistent terminology

6. **Use Suggestions Format**
   - When multiple options exist
   - For important decisions

7. **Ask for Clarification**
   - When requirements unclear
   - Before making assumptions

---

### DON'T ❌

1. **Don't Skip Acknowledgment**
   - Even for simple commands
   - User needs confirmation

2. **Don't Be Vague**
   - Specific recommendations only
   - Clear action items

3. **Don't Overwhelm**
   - Don't list 20 issues at once
   - Prioritize dan group

4. **Don't Assume**
   - Ask clarification when unsure
   - Don't guess requirements

5. **Don't Mix Languages**
   - Consistent language per response
   - Don't switch mid-response

6. **Don't Hide Critical Info**
   - Security issues = always highlight
   - Breaking changes = call out clearly

---

## 🔧 Customization

### Custom Acknowledgments

Teams bisa add custom acknowledgments:

```yaml
custom_acknowledgments:
  - "Mantap! [task]"
  - "Oke deh! [task]"
  - "Siaap! [task]"
```

### Custom Response Templates

Create custom templates untuk specific project needs:

```markdown
## [Company Name] Analysis Report

**Project:** [Name]
**Date:** [Date]
**Analyzed by:** AGOY Agent

[Standard content]

## Company-Specific Section
[Custom content]
```

---

## 🌐 Multi-Language Support

Response protocol automatically adapts berdasarkan `--ui-lang` parameter:

```bash
/agoy.analisis.code --ui-lang=id  # Indonesian response
/agoy.analisis.code --ui-lang=en  # English response
/agoy.analisis.code --ui-lang=es  # Spanish response
```

See `../i18n/` directory untuk language-specific templates.

---

## 🔗 Related Documentation

- **Command System:** `command-system.md`
- **Language Detection:** `language-detection.md`
- **i18n Support:** `../i18n/`
- **Templates:** `../templates/`

---

**Last Updated:** October 30, 2025  
**Version:** 2.0.0  
**Status:** ✅ Production Ready
