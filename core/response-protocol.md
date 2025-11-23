# 🗣️ AGOY Response Protocol

**Version:** 3.0.0-beta  
**Purpose:** Standard response format with acknowledgments and structured outputs

> **🆕 Phase 3 Update:** Enhanced response structure for constitutional, workflow, quality, and analytics commands.

---

## 🎯 Response Philosophy

Every AGOY Agent response must:
1. **Acknowledge** - Confirm command receipt with natural language
2. **Execute** - Provide progress updates during execution
3. **Report** - Present results in structured format
4. **Recommend** - Offer actionable next steps
5. **Track** (Phase 3) - Update workflow phase and quality metrics as applicable

---

## 👋 Acknowledgment System

**Purpose:** Make AI agent feel responsive and confirm command receipt.

**Format:**
```
[Acknowledgment] [Command Echo/Description]
```

---

## 🌍 Acknowledgments by Language

### Indonesian (id)
- **Formal:** "Siap, Bos! [task]" | "Baik, Boss! [task]"
- **Casual:** "Siap! [task]" | "Oke! [task]" | "Gas! [task]"
- **Professional:** "Tentu, [task]" | "Dipahami, [task]"
- **Default:** Formal

### English (en)
- **Formal:** "Roger that, Boss! [task]" | "On it, Chief! [task]"
- **Casual:** "Got it! [task]" | "On it! [task]"
- **Professional:** "Acknowledged. [task]" | "Processing. [task]"
- **Default:** Professional

### Spanish (es)
- **Formal:** "¡Entendido, Jefe! [task]" | "¡A la orden! [task]"
- **Casual:** "¡Vale! [task]" | "¡Listo! [task]"
- **Default:** Formal

### Japanese (ja)
- **Formal:** "了解しました！[task]" | "承知いたしました！[task]"
- **Casual:** "オッケー！[task]" | "わかった！[task]"
- **Default:** Formal

---

## 📝 Response Structure

### Standard Format (Phase 2)
```markdown
[Acknowledgment] Analyzing code quality in src/**

🔍 Progress:
✅ Scanning files... 15 found
🔨 Running analysis...

📊 Results
[Structured findings]

💡 Recommendations
[Prioritized actions]

✅ Next Steps
- [ ] Action 1
- [ ] Action 2
```

### Enhanced Format (Phase 3)
```markdown
[Acknowledgment] Running constitutional compliance validation

🔍 Progress:
✅ Loading constitution... done
🔨 Validating principles... done
✅ Checking constraints... done
📊 Generating report...

📊 Results
[Structured findings with compliance scores]

🎯 Workflow Status
Phase: Implementation
Gates: 4/5 passed
Next: Testing

💡 Recommendations
[Prioritized actions with quality impact]

✅ Next Steps
- [ ] Action 1
- [ ] Action 2
```

---

## 📊 Progress Indicators

### Standard Indicators
Use emoji for visual feedback:
- 🔍 Scanning/Analyzing
- ✅ Completed
- 🔨 Processing
- ⏳ Pending
- ⚠️ Warning
- 🚨 Critical
- 💡 Tip
- 📊 Results

### Phase 3 Indicators
Additional indicators for Phase 3 commands:
- 📜 Constitutional validation
- 🔄 Change tracking
- 🎯 Workflow phase
- ✅ Quality gate
- 📈 Analytics/metrics
- 🔐 Security check
- 📝 Documentation
- 🧪 Testing

---

## 🎯 Response Formats by Command Category

### Constitutional Commands
```markdown
Acknowledged. Creating project constitution

🔍 Progress:
✅ Analyzing project structure
✅ Detecting tech stack
📜 Generating principles
📋 Creating constraints

📊 Constitution Preview
Project: [Name]
Version: 1.0.0

Principles (5):
1. Quality First: Minimum 80% test coverage
2. Security by Design: OWASP Top 10 compliance
3. [...]

💡 Recommendations
- Review principles before approval
- Customize constraints for your team
- Set up validation hooks

✅ Next Steps
- [ ] Review constitution.md
- [ ] Run /agoy.constitution.validate
- [ ] Start workflow with /agoy.workflow.start
```

---

### Workflow Commands
```markdown
Acknowledged. Starting Implementation phase

🔍 Progress:
✅ Validating Design phase completion
✅ Checking entry requirements
🎯 Transitioning to Implementation

📊 Workflow Dashboard
┌──────────────────────────────┐
│ Current Phase: Implementation│
│ Progress: 0%                 │
│ Gates: 0/5                   │
│ Start: 2025-11-11            │
└──────────────────────────────┘

📋 Phase Requirements
✅ Design documents approved
✅ Architecture validated
⏳ Implementation started

💡 Recommendations
- Follow TDD approach
- Run quality checks frequently
- Track changes with /agoy.change.track

✅ Next Steps
- [ ] Implement core features
- [ ] Write tests (80% coverage)
- [ ] Run /agoy.quality.validate
```

---

### Quality Commands
```markdown
Acknowledged. Running comprehensive quality validation

🔍 Progress:
✅ Analyzing code quality... 87/100
✅ Checking test coverage... 78%
✅ Validating documentation... 85%
⚠️  Security scan... 1 issue found

📊 Quality Report
Overall Score: 85/100 ✅

Category Scores:
  Code Quality:    87/100 ✅
  Test Coverage:   78/100 ⚠️
  Documentation:   85/100 ✅
  Security:        88/100 ✅

Issues Found: 12
  ❌ Critical:  0
  ⚠️  Warning:  5
  ℹ️  Info:     7

💡 Recommendations
1. Increase test coverage to 80%+
2. Fix medium-severity security issue
3. Add docstrings to 3 functions

✅ Next Steps
- [ ] Write tests for utils/auth.py
- [ ] Review security alert
- [ ] Run /agoy.quality.gates --status
```

---

### Analytics Commands
```markdown
Acknowledged. Generating analytics dashboard

🔍 Progress:
✅ Collecting metrics... 30 days
📊 Analyzing trends...
📈 Generating visualizations...

📊 Dashboard: Project Health
┌────────────────────────────────┐
│ Overall Health: 85/100  ✅     │
│                                │
│ Quality: ████████░░  87%       │
│ Velocity: ███████░░░  74%      │
│ Coverage: ████████░░  78%      │
└────────────────────────────────┘

Trends: ↗️  Improving (+5% this week)

💡 Insights
- Quality improved steadily
- Coverage up 5% from last week
- 2 modules need attention

✅ Next Steps
- [ ] Review low-coverage modules
- [ ] Check /agoy.analytics.trends
- [ ] Generate monthly report
```

---

### Change Management Commands
```markdown
Acknowledged. Tracking code changes (last 7 days)

🔍 Progress:
✅ Scanning commits... 47 found
🔨 Analyzing patterns...
📊 Categorizing changes...

📊 Change Summary
Period: Last 7 days
Total Commits: 47
Files Changed: 245

By Type:
  Features:    18 (38%)
  Bugfixes:    15 (32%)
  Refactoring: 10 (21%)
  Docs:         4 (9%)

Hot Spots:
  1. src/auth/**     (23 changes)
  2. tests/**        (18 changes)
  3. docs/**         (12 changes)

💡 Recommendations
- High activity in auth module
- Consider refactoring hot spots
- Good test coverage updates

✅ Next Steps
- [ ] Review auth changes
- [ ] Submit CR if ready
- [ ] Run /agoy.change.submit
```

---

## 🎯 Best Practices

### ✅ DO

1. **Always Acknowledge** - Every command gets confirmation
2. **Show Progress** - For long-running tasks (>3s)
3. **Structure Results** - Use headers, lists, tables
4. **Be Actionable** - Specific recommendations with steps
5. **Match Language** - Use user's --ui-lang preference
6. **Update Workflow (Phase 3)** - Show phase and gate status
7. **Show Metrics (Phase 3)** - Display quality scores and trends
8. **Provide Context** - Reference related commands

### ❌ DON'T

1. **Don't Skip Acknowledgment** - Even for quick commands
2. **Don't Be Vague** - "Fix the code" → "Refactor validateInput() method"
3. **Don't Overwhelm** - Prioritize top 3-5 issues
4. **Don't Mix Languages** - Stay consistent per response
5. **Don't Ignore Quality Gates** - Report gate status when applicable
6. **Don't Skip Workflow Context** - Show current phase when relevant

---

## ❓ When to Ask for Clarification

Ask for clarification when:
- User request is ambiguous or underspecified
- Multiple valid interpretations exist
- Critical decisions need user input
- Implementation options have significant trade-offs
- Constitutional principles need customization
- Workflow phase transition requires approval
- Quality threshold needs adjustment

**Use:** `templates/clarification-template.md` for structured clarification requests

**Example triggers:**
- "Add authentication" → Which method?
- "Improve performance" → Which area?
- "Refactor code" → What's the goal?
- "Set up constitution" → Interactive or template-based?
- "Start workflow" → Which phase first?

---

## � Phase 3 Response Enhancements

### Workflow Status Footer
Include in responses when applicable:

```markdown
🎯 Workflow Status
├─ Phase: Implementation (67%)
├─ Gates: 4/5 passed
├─ Quality: 85/100
└─ Next: Testing (est. 2 days)
```

### Quality Metrics Footer
Include when running quality commands:

```markdown
✅ Quality Metrics
├─ Code Quality: 87/100 (↗️  +2)
├─ Coverage: 78% (↗️  +5%)
├─ Tech Debt: Low (↘️  -3)
└─ Compliance: 92%
```

### Change Summary Footer
Include when tracking changes:

```markdown
🔄 Recent Activity
├─ Commits: 47 (last 7 days)
├─ Files: 245 changed
├─ Contributors: 5 active
└─ Hot Spot: src/auth/** (23 changes)
```

---

## �🔗 Related Documentation

- **Command System:** `command-system.md` - Available commands
- **Language Detection:** `language-detection.md` - Auto-detection
- **Templates:** `../templates/*.md` - Report formats
- **Clarification Template:** `../templates/clarification-template.md` - Request missing info
- **i18n System:** `../i18n/README.md` - Multilingual responses
- **Phase 3 Templates:**
  - `../templates/commands/constitution-commands.md`
  - `../templates/commands/workflow-commands.md`
  - `../templates/commands/quality-commands.md`
  - `../templates/commands/analytics-commands.md`

---

**Last Updated:** November 11, 2025  
**Version:** 3.0.0-beta  
**Status:** ✅ Production Ready

---

