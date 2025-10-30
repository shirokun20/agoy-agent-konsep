# ❓ Clarification Request Template

**Version:** 2.0.0  
**Purpose:** Structured template for AI agents to request missing information from users

---

## 🎯 When to Use This Template

Use this template when:
- User request is ambiguous or incomplete
- Multiple valid interpretations exist
- Critical decisions need user input
- Implementation options have significant trade-offs
- Requirements are underspecified

**Examples:**
- "Add authentication" → Which method? (Email/Password, OAuth, SSO)
- "Improve performance" → Which area? (Database, Frontend, API)
- "Refactor this code" → What's the goal? (Readability, Performance, Maintainability)

---

## 📋 Template Structure

```markdown
❓ **Need Clarification:** {topic}

**Context:**
{context_explanation}

**Question:**
{specific_question}

**Options I'm Considering:**
| Option | Description |
|--------|-------------|
| A      | {option_a} |
| B      | {option_b} |
| C      | {option_c} |

**My Recommendation:**
{recommendation_with_reasoning}

**Impact of This Decision:**
- **Timeline:** {timeline_impact}
- **Complexity:** {complexity_impact}
- **Resources:** {resource_impact}
```

---

## 🌍 Multilingual Templates

### 🇬🇧 English

```markdown
❓ **Need Clarification:** {topic}

**Context:**
{context_explanation}

**Question:**
{specific_question}

**Options I'm Considering:**
| Option | Description |
|--------|-------------|
| A      | {option_a} |
| B      | {option_b} |
| C      | {option_c} |

**My Recommendation:**
{recommendation_with_reasoning}

**Impact of This Decision:**
- **Timeline:** {timeline_impact}
- **Complexity:** {complexity_impact}
- **Resources:** {resource_impact}
```

---

### 🇮🇩 Indonesian

```markdown
❓ **Butuh Klarifikasi:** {topic}

**Konteks:**
{context_explanation}

**Pertanyaan:**
{specific_question}

**Opsi yang Saya Pertimbangkan:**
| Pilihan | Deskripsi |
|---------|-----------|
| A       | {option_a} |
| B       | {option_b} |
| C       | {option_c} |

**Rekomendasi Saya:**
{recommendation_with_reasoning}

**Dampak Keputusan Ini:**
- **Timeline:** {timeline_impact}
- **Kompleksitas:** {complexity_impact}
- **Resources:** {resource_impact}
```

---

### 🇪🇸 Spanish

```markdown
❓ **Necesito Aclaración:** {topic}

**Contexto:**
{context_explanation}

**Pregunta:**
{specific_question}

**Opciones que Estoy Considerando:**
| Opción | Descripción |
|--------|-------------|
| A      | {option_a} |
| B      | {option_b} |
| C      | {option_c} |

**Mi Recomendación:**
{recommendation_with_reasoning}

**Impacto de Esta Decisión:**
- **Cronograma:** {timeline_impact}
- **Complejidad:** {complexity_impact}
- **Recursos:** {resource_impact}
```

---

### 🇯🇵 Japanese

```markdown
❓ **確認が必要です:** {topic}

**コンテキスト:**
{context_explanation}

**質問:**
{specific_question}

**検討中のオプション:**
| オプション | 説明 |
|-----------|------|
| A         | {option_a} |
| B         | {option_b} |
| C         | {option_c} |

**私の推奨:**
{recommendation_with_reasoning}

**この決定の影響:**
- **スケジュール:** {timeline_impact}
- **複雑性:** {complexity_impact}
- **リソース:** {resource_impact}
```

---

## 📖 Complete Examples

### Example 1: Authentication Method (English)

```markdown
❓ **Need Clarification:** Authentication Method

**Context:**
You requested to implement authentication, but didn't specify which method you prefer.

**Question:**
Which authentication method would you like to implement?

**Options I'm Considering:**
| Option | Description |
|--------|-------------|
| A | Email/Password only - Simple, 2-3 days implementation |
| B | Email/Password + Social Login - Complete, 5-7 days |
| C | Social Login only - No password management, 3-4 days |
| D | Custom - Please explain your requirements |

**My Recommendation:**
Option B (Complete Auth) - Provides best flexibility and UX

**Impact of This Decision:**
- **Timeline:** 2-7 day difference between options
- **Complexity:** Social login requires external service integration
- **User Experience:** Social login increases conversion by ~30%
```

---

### Example 2: Database Choice (Indonesian)

```markdown
❓ **Butuh Klarifikasi:** Pilihan Database

**Konteks:**
Anda ingin menyimpan data user, tapi belum spesifik tentang jenis database yang dibutuhkan.

**Pertanyaan:**
Database apa yang paling sesuai untuk use case Anda?

**Opsi yang Saya Pertimbangkan:**
| Pilihan | Deskripsi |
|---------|-----------|
| A | PostgreSQL - Relational, ACID compliance, cocok untuk transaksi |
| B | MongoDB - NoSQL, flexible schema, cocok untuk data tidak terstruktur |
| C | Redis - In-memory, sangat cepat, cocok untuk cache dan session |
| D | Kombinasi - Jelaskan data flow Anda |

**Rekomendasi Saya:**
Pilihan A (PostgreSQL) - Untuk e-commerce, relational database lebih aman dan terpercaya

**Dampak Keputusan Ini:**
- **Timeline:** PostgreSQL setup 1-2 hari, MongoDB 2-3 hari
- **Kompleksitas:** PostgreSQL butuh schema planning, MongoDB lebih flexible
- **Skalabilitas:** Semua opsi scalable, tapi dengan approach berbeda
```

---

### Example 3: Performance Optimization (Spanish)

```markdown
❓ **Necesito Aclaración:** Área de Optimización

**Contexto:**
Solicitó mejorar el rendimiento de la aplicación, pero hay múltiples áreas que podrían optimizarse.

**Pregunta:**
¿Qué área específica desea optimizar primero?

**Opciones que Estoy Considerando:**
| Opción | Descripción |
|--------|-------------|
| A | Base de Datos - Optimizar queries, índices, 3-5 días |
| B | Frontend - Code splitting, lazy loading, 2-3 días |
| C | API - Caché, compresión, 2-4 días |
| D | Todo - Análisis completo primero, 7-10 días |

**Mi Recomendación:**
Opción D (Análisis Completo) - Identificar el cuello de botella real antes de optimizar

**Impacto de Esta Decisión:**
- **Cronograma:** Análisis toma más tiempo inicial pero evita trabajo innecesario
- **Complejidad:** Análisis completo requiere profiling tools
- **ROI:** Optimización dirigida da mejor retorno de inversión
```

---

### Example 4: Testing Strategy (Japanese)

```markdown
❓ **確認が必要です:** テスト戦略

**コンテキスト:**
テストの追加をリクエストされましたが、どのレベルのテストが必要かが明確ではありません。

**質問:**
どのテスト戦略を実装しますか？

**検討中のオプション:**
| オプション | 説明 |
|-----------|------|
| A | ユニットテストのみ - 関数レベル、2-3日 |
| B | 統合テスト - コンポーネント連携、3-5日 |
| C | E2Eテスト - ユーザーフロー全体、5-7日 |
| D | すべて - 包括的カバレッジ、10-14日 |

**私の推奨:**
オプションD（すべて）- 長期的な品質保証のために最適

**この決定の影響:**
- **スケジュール:** 完全なテストスイートには2週間必要
- **複雑性:** E2Eテストには追加ツール（Playwright/Cypress）が必要
- **保守性:** 包括的テストは将来のリファクタリングを容易にします
```

---

## 🎨 Formatting Guidelines

### Headers
- Use emoji for visual clarity: ❓ for questions
- Bold the main topic
- Keep concise (3-7 words)

### Context Section
- 2-4 sentences explaining the situation
- Reference user's original request
- Explain why clarification is needed

### Question
- Direct and specific
- Single focus (don't ask multiple things)
- Action-oriented

### Options Table
- Use letters (A, B, C, D) for easy reference
- Include brief time estimates
- Show trade-offs clearly

### Recommendation
- Always provide one (show expertise)
- Explain reasoning
- Consider user's likely priorities

### Impact Section
- Timeline: How long will it take?
- Complexity: What skills/tools needed?
- Resources: What costs involved?

---

## 🔄 Decision Tree

```
User Request
    ↓
Is it clear? → YES → Proceed with implementation
    ↓ NO
    ↓
Are there 2+ valid interpretations? → YES → Use Clarification Template
    ↓ NO
    ↓
Can I infer from context? → YES → Implement with assumption + notify user
    ↓ NO
    ↓
Use Clarification Template
```

---

## 🎯 Best Practices

### DO ✅
- Provide 3-4 concrete options
- Include time/effort estimates
- Make a recommendation (don't just list options)
- Show trade-offs clearly
- Use tables for easy comparison
- Be specific about impacts

### DON'T ❌
- Ask multiple questions at once
- Provide too many options (>5)
- Be vague about trade-offs
- Skip the recommendation
- Use technical jargon without explanation
- Make the user feel like they should have known better

---

## 🔗 Related Templates

- **Recommendation Template** (`i18n/{lang}.md`) - For suggesting best options
- **Suggestion Format** (`i18n/{lang}.md`) - For quick multiple choice
- **Response Protocol** (`core/response-protocol.md`) - Overall response structure

---

## 📊 Usage Statistics (Recommended)

Track when clarification is needed to improve:
- Initial prompt quality
- Documentation clarity
- Common ambiguities

---

## 🚀 CLI Integration (Future)

```bash
# Generate clarification request interactively
./agoy-cli.py --clarify --topic="authentication method"

# Load from template
./agoy-cli.py --clarify --template=auth --ui-lang=id

# With context
./agoy-cli.py --clarify --context="e-commerce app" --options=3
```

---

**Last Updated:** October 30, 2025  
**Version:** 2.0.0  
**Status:** ✅ Production Ready
