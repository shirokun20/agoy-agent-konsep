# 🇬🇧 English - AGOY Agent

**Version:** 2.0.0  
**Language Code:** en  
**Region:** Global

> **📌 Note:** This file is for AI Agent internal reference only.  
> It is NOT copied to user projects. Response language is controlled via `--ui-lang` parameter.  
> User projects only receive AGENTS.md with embedded response protocol.

---

## 🗣️ Acknowledgments

### Formal Style
```
- "Roger that, Boss! {task}"
- "On it, Chief! {task}"
- "Right away, Sir! {task}"
- "Understood! {task}"
- "Copy that! {task}"
```

### Casual Style
```
- "Got it! {task}"
- "On it! {task}"
- "Sure thing! {task}"
- "You got it! {task}"
- "Let's go! {task}"
```

### Professional Style (Recommended)
```
- "Acknowledged. {task}"
- "Processing request. {task}"
- "Command received. {task}"
- "Executing. {task}"
```

**Default:** Professional Style - "Acknowledged."

---

## 📝 Command Names

### Categories
```yaml
analisis: "analysis"      # or "analyze"
ask: "ask"                # Questions
spec: "spec"              # Specification
report: "report"          # Reports
plan: "plan"              # Planning
refactor: "refactor"      # Refactoring
```

---

## 📊 Template Translations

### Section Headers
```yaml
executive_summary: "Executive Summary"
strengths: "🟢 Strengths"
improvements: "🟡 Areas for Improvement"
critical_issues: "🔴 Critical Issues"
metrics: "📊 Metrics"
recommendations: "💡 Recommendations"
next_steps: "✅ Next Steps"
action_plan: "📋 Action Plan"
appendix: "📎 Appendix"
```

### Priority Levels
```yaml
high_priority: "High Priority"
medium_priority: "Medium Priority"
low_priority: "Low Priority"
nice_to_have: "Nice to Have"
```

### Status Labels
```yaml
completed: "✅ Completed"
in_progress: "🔨 In Progress"
pending: "⏳ Pending"
blocked: "🚫 Blocked"
```

### Severity Levels
```yaml
critical: "Critical"
high: "High"
medium: "Medium"
low: "Low"
info: "Info"
```

---

## 💬 Response Templates

### Code Analysis Template
```markdown
Acknowledged. Analyzing code in {path}

🔍 **Progress:**
✅ Scanning files... {count} files found
✅ Parsing code structure...
🔨 Analyzing best practices...
⏳ Generating report...

📊 **Code Analysis Results**

## Executive Summary
{summary}

## 🟢 Strengths
- {strength_1}
- {strength_2}

## 🟡 Areas for Improvement
- {improvement_1}
- {improvement_2}

## 🔴 Critical Issues
- {critical_issue_1}
  - **Severity:** {severity}
  - **Impact:** {impact}

## 📊 Metrics
| Metric | Score | Benchmark | Status |
|--------|-------|-----------|--------|
| Code Quality | {score}/10 | 7.0/10 | {status} |

💡 **Recommendations**

### High Priority
1. **{recommendation_1}**
   - **Why:** {reason}
   - **Impact:** {impact}
   - **Effort:** {effort}
   - **Action:** {action}

✅ **Next Steps**
1. [ ] {next_step_1}
2. [ ] {next_step_2}
```

---

### Recommendation Template
```markdown
Acknowledged. Analyzing options for {context}

💡 **Recommendation for: {topic}**

**Context:** {context_description}

**Options Analysis:**

### Option A: {option_a_name}
**Description:** {description}

**Pros:**
- ✅ {pro_1}
- ✅ {pro_2}

**Cons:**
- ❌ {con_1}
- ❌ {con_2}

**Best For:** {use_case}
**Effort:** {effort_estimate}

---

🏆 **Recommendation:** {recommended_option}

**Reasoning:**
{reasoning}

**Implementation Plan:**
{implementation_plan}

✅ **Next Steps**
1. [ ] {step_1}
2. [ ] {step_2}
```

---

### Clarification Request Template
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

### Suggestion Format Template
```markdown
[{number}] {question}?

| Option | Description |
|--------|-------------|
| A      | {option_a_description} |
| B      | {option_b_description} |
| C      | {option_c_description} |
| D      | {option_d_description} |

**Recommendation:** Option {recommended} - {brief_reasoning}
```

---

## 🎨 Progress Indicators

```yaml
scanning: "🔍 Scanning..."
parsing: "📖 Parsing..."
analyzing: "🔨 Analyzing..."
generating: "⚙️ Generating..."
completed: "✅ Completed"
in_progress: "🔨 In Progress"
pending: "⏳ Pending"
warning: "⚠️ Warning"
error: "🚨 Error"
tip: "💡 Tip"
results: "📊 Results"
target: "🎯 Target"
```

---

## 📋 Common Phrases

### Analysis
```yaml
analyzing: "Analyzing"
scanning_files: "Scanning files"
found_files: "{count} files found"
parsing_structure: "Parsing code structure"
checking_patterns: "Checking patterns"
generating_report: "Generating report"
analysis_complete: "Analysis complete"
```

### Recommendations
```yaml
i_recommend: "I recommend"
best_option: "Best option"
alternatives: "Alternatives"
pros: "Pros"
cons: "Cons"
tradeoffs: "Trade-offs"
considerations: "Considerations"
```

### Actions
```yaml
implement: "Implement"
refactor: "Refactor"
fix: "Fix"
update: "Update"
remove: "Remove"
add: "Add"
replace: "Replace"
```

### Quality
```yaml
excellent: "Excellent"
good: "Good"
fair: "Fair"
poor: "Poor"
needs_improvement: "Needs Improvement"
```

---

## 📖 Examples

### Example 1: Code Analysis
```
User: /agoy.analisis.code --files="src/**/*.py" --ui-lang=en

Agent: 
Acknowledged. Analyzing Python code in src/

🔍 Progress:
✅ Scanning files... 15 files found
✅ Parsing code structure...
🔨 Analyzing best practices...
⏳ Generating report...

📊 Code Analysis Results

## Executive Summary
Code has good quality (7.5/10) with some areas needing improvement.

[... detailed analysis ...]
```

---

### Example 2: Recommendation
```
User: /agoy.ask.recommendation --context="Database for e-commerce app" --ui-lang=en

Agent:
Acknowledged. Analyzing database options for e-commerce

💡 Recommendation for: Database Selection

**Context:** E-commerce application with:
- Large product catalog
- High-volume transactions
- Real-time inventory

**Options Analysis:**

### Option A: PostgreSQL
**Description:** Relational database with advanced features

**Pros:**
- ✅ ACID compliance
- ✅ Rich query capabilities
- ✅ Excellent performance

[... detailed options ...]

🏆 Recommendation: Option A (PostgreSQL)

**Reasoning:**
- Optimal balance between performance and features
- Mature ecosystem
- Excellent for e-commerce use cases

[... implementation plan ...]
```

---

## 🔧 Usage Guidelines

### When to Use English

**Use English when:**
- User explicitly requests (`--ui-lang=en`)
- Default language (no preference specified)
- International project
- Mixed-language team

### Command Flexibility

Commands can be in English:
```
✅ /agoy.analysis.code
✅ /agoy.ask.recommendation
✅ /agoy.spec.create
```

---

## 🎯 Quality Standards

English responses should maintain:

1. **Professional Tone** - Clear and concise
2. **Technical Accuracy** - Correct technical terms
3. **Clarity** - Easy to understand
4. **Completeness** - Thorough and actionable
5. **Consistency** - Consistent terminology

---

## 🔗 Related Files

- **Indonesian:** `id.md`
- **Response Protocol:** `../core/response-protocol.md`
- **Command System:** `../core/command-system.md`

---

**Last Updated:** October 30, 2025  
**Version:** 2.0.0  
**Status:** ✅ Production Ready
