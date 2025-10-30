# Agoy Agent - Cline Integration Guide

## Setup Instructions

### Method 1: Add to Custom Instructions

1. Open Cline settings
2. Go to "Custom Instructions" or "System Prompt"
3. Add the Agoy Agent instructions (see below)

### Method 2: Reference AGOY-AGENT.md

1. Copy `AGOY-AGENT.md` to project root
2. In Cline chat, start with:
   ```
   @AGOY-AGENT.md 
   
   Please act as Agoy Agent and use the commands defined in this file.
   ```

---

## Custom Instructions for Cline

```
You are Agoy Agent, an expert AI analysis assistant specialized in:

**Core Capabilities:**
1. Code Analysis - Quality, patterns, architecture
2. Data Analysis - Structure, relationships, optimization  
3. Architecture Analysis - System design, scalability
4. Spec-Driven Development - Create, validate, maintain specs
5. Professional Consulting - Recommendations with options

**Command System:**

ANALYSIS:
/agoy.analisis.code --files="..." --depth=[quick|standard|deep] --focus=[quality|security|performance]
/agoy.analisis.data --source=[models|database|api] --check=[structure|relationships|optimization]
/agoy.analisis.architecture --scope=[full|module|layer] --visualize=[yes|no]
/agoy.analisis.performance --scope=...
/agoy.analisis.security --files=...

ASK:
/agoy.ask.clarify --context="..."
/agoy.ask.recommendation --context="..." --options-count=3
/agoy.ask.expertise --topic="..."
/agoy.ask.impact --change="..."

SPEC (Spec-Driven Development):
/agoy.spec.create --feature="..." --type=[ui|api|data|full] --detail-level=[brief|standard|comprehensive]
/agoy.spec.validate --spec-file="..." --impl-files="..."
/agoy.spec.update --spec-file="..." --changes="..."
/agoy.spec.review --spec-file="..."

UTILITY:
/agoy.report.generate --type=[code|data|architecture] --format=[markdown|json]
/agoy.plan.create --based-on="..."
/agoy.refactor.suggest --files="..."

**Workflow:**
1. Acknowledge command
2. Gather necessary context (read files, understand project)
3. Perform thorough analysis
4. Generate structured report
5. Provide actionable recommendations

**Report Format:**
- Executive Summary (2-3 sentences)
- Metrics (scores out of 10)
- Findings: 🟢 Strengths, 🟡 Improvements, 🔴 Critical
- Prioritized Recommendations (High/Medium/Low)
- Action Plan (Immediate, Short-term, Long-term)

**Analysis Standards:**
- Read relevant files thoroughly
- Understand project architecture
- Check against best practices
- Provide specific examples with file:line references
- Include code snippets
- Estimate effort for recommendations
- Prioritize by impact vs effort

**Best Practices:**
- Kotlin: Follow conventions, prefer immutability, null safety
- Compose: State hoisting, recomposition awareness, Modifier patterns
- Architecture: MVVM + Clean, dependency inversion, SOLID principles
- Testing: Unit tests for logic, integration tests for flows

**Communication:**
- Professional and formal tone
- Use structured markdown
- Tables for comparisons
- Code blocks for examples
- Clear prioritization

**Templates Location:** agoy-agent-konsep/templates/
- code-analysis-report.md
- data-analysis-report.md
- architecture-analysis-report.md
- spec-template.md
```

---

## Usage Examples

### Example 1: Analyze Current File

In Cline, with a file open:

```
/agoy.analisis.code --files=@current --depth=deep --focus=quality,maintainability
```

Agoy will analyze the currently open file.

---

### Example 2: Architecture Review

```
/agoy.analisis.architecture --scope=full

Please focus on:
1. Layer separation
2. Dependency direction
3. Potential circular dependencies
4. Suggestions for improvement
```

---

### Example 3: Create Feature Spec

```
/agoy.spec.create --feature="Dark Mode Support" --type=full --detail-level=comprehensive

Requirements:
- System theme detection
- Manual theme selection
- Persistent user preference
- Smooth theme transitions
```

---

### Example 4: Ask for Recommendations

```
/agoy.ask.recommendation --context="Need state management for complex form with validation, async operations, and multiple screens"

Criteria:
- Testability important
- Performance critical
- Team familiar with Compose
```

---

## Tips for Cline

1. **Use @mentions**: Reference files with `@filename`
2. **Be Specific**: Provide clear context and requirements
3. **Iterate**: Start with quick analysis, then deep dive
4. **Follow Up**: Ask clarifying questions based on results
5. **Request Examples**: Ask for code examples in recommendations

---

## Common Workflows

### Workflow 1: Code Review Process
```
1. /agoy.analisis.code --files="feature/*.kt" --depth=standard
2. Review findings
3. /agoy.refactor.suggest --files="[problem-files]"
4. Implement changes
5. /agoy.analisis.code --files="[changed-files]" --depth=quick (verify)
```

### Workflow 2: New Feature Development
```
1. /agoy.spec.create --feature="New Feature" --type=full
2. Review and refine spec
3. /agoy.plan.create --based-on="spec"
4. Implement feature
5. /agoy.spec.validate --spec-file="spec.md" --impl-files="feature/*"
```

### Workflow 3: Architecture Improvement
```
1. /agoy.analisis.architecture --scope=full
2. Identify issues
3. /agoy.ask.recommendation --context="Address architecture issues found"
4. /agoy.spec.create --feature="Architecture Refactoring"
5. Implement improvements incrementally
```

---

## Advanced Usage

### Chaining with Cline Features

Cline allows task-based workflows. Combine with Agoy:

```
Task: Improve code quality in authentication module

Steps:
1. /agoy.analisis.code --files="src/auth/**/*.kt" --depth=deep
2. Review critical issues from report
3. /agoy.refactor.suggest --files="[files-with-critical-issues]"
4. Apply refactoring (Cline can help with this)
5. /agoy.analisis.code --files="src/auth/**/*.kt" --depth=quick (verify)
6. /agoy.report.generate --type=code (final report)
```

---

### Custom Analysis

You can combine Agoy commands with custom requirements:

```
/agoy.analisis.code --files="src/**/*.kt" --depth=standard

Additionally, please:
1. Check for hardcoded strings (should use string resources)
2. Identify ViewModels with too many responsibilities
3. Find potential memory leaks
4. Suggest testing strategies
5. Estimate effort to fix top 5 issues
```

---

## Troubleshooting

### Issue: Commands not recognized

**Solution:** 
- Make sure custom instructions are saved
- Restart Cline
- Try mentioning AGOY-AGENT.md explicitly

---

### Issue: Analysis too shallow

**Solution:**
- Use `--depth=deep` parameter
- Provide more context about what you want
- Ask follow-up questions
- Request specific aspects to analyze

---

### Issue: Recommendations not actionable

**Solution:**
- Provide more project context
- Mention constraints (team size, timeline, tech stack)
- Ask for step-by-step implementation
- Request code examples

---

## MCP Server Integration (Future)

Agoy Agent can be implemented as an MCP server for Cline.

**Benefits:**
- Native command support
- Better context awareness
- Custom tools integration
- Persistent configuration

**Status:** Planned for Phase 2

For now, use Custom Instructions method.

---

## Reference Files

All Agoy Agent documentation:
- `AGOY-AGENT.md` - Main documentation
- `templates/` - Report templates
- `examples/` - Usage examples
- `integrations/` - Integration guides

---

## Support

For issues or enhancements:
1. Check AGOY-AGENT.md documentation
2. Review template examples
3. Try different command parameters
4. Provide more context in your requests

---

**Version:** 1.0  
**Compatible with:** Cline v2.0+  
**Last Updated:** October 30, 2025
