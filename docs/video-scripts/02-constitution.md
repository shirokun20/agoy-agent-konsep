# 🎬 Video Script: Constitution Deep Dive

> **Video Duration**: 12-15 minutes
> 
> **Target Audience**: Developers ready to create their constitution
> 
> **Prerequisites**: Watched "Introduction to AGOY Agent"
> 
> **Learning Objectives**: 
> - Understand constitution structure and components
> - Learn how to write effective principles and rules
> - See real-world constitution examples

---

## 📋 Video Structure

| Section | Duration | Content |
|---------|----------|---------|
| Recap | 0:00-0:30 | Quick review of what constitutions are |
| Anatomy | 0:30-3:00 | Constitution structure breakdown |
| Principles | 3:00-7:00 | Writing good principles + examples |
| Rules & Validation | 7:00-10:00 | Rule types and validation strategies |
| Workflows | 10:00-12:00 | Configuring approval workflows |
| Wrap Up | 12:00-13:00 | Best practices + next steps |

---

## 🎥 Scene-by-Scene Script

### Scene 1: Recap (0:00-0:30)

**Visual**: Quick montage of key moments from Introduction video

**Narration**:
> "In the last video, we introduced AGOY Agent and its core concept: constitutional governance for software. Today, we're going deep on the constitution itself - how to write one, structure it, and make it work for your team."

**Visual**: Transition to constitution.yaml file

**Narration**:
> "Let's start with the anatomy of a constitution."

---

### Scene 2: Constitution Anatomy (0:30-3:00)

**Visual**: Full constitution.yaml file on screen, gradually highlighting sections

**Narration**:
> "Every constitution has four main parts: metadata, principles, rules, and workflow."

**Visual**: Highlight metadata section

```yaml
version: "1.0"
name: "My Project Constitution"
description: "Governance for our API server"

metadata:
  owner: "Engineering Team"
  created: "2024-01-15"
  last_updated: "2024-01-20"
```

**Narration**:
> "Metadata is straightforward - it identifies your constitution and tracks its evolution. Think of it like a package.json for governance."

**Visual**: Scroll to principles section

```yaml
principles:
  - id: "api-rest"
    name: "RESTful API Design"
    description: "All APIs must follow REST principles"
    rules: [...]
```

**Narration**:
> "Principles are your core beliefs - the big ideas that guide your project. Each principle has an ID, a name, a description, and a set of rules."

**Visual**: Expand rules section

```yaml
    rules:
      - id: "api-versioning"
        description: "APIs must be versioned"
        severity: "error"
        validation:
          type: "pattern"
          pattern: "^/v\\d+/"
```

**Narration**:
> "Rules make principles concrete. They're the specific, checkable criteria that code must meet. Each rule has a severity - error, warning, or info - and a validation strategy."

**Visual**: Scroll to workflow section

```yaml
workflow:
  phases:
    - name: "review"
      approval_required: true
      gates:
        - type: "constitutional_compliance"
          enabled: true
```

**Narration**:
> "Finally, workflow defines your change management process - what phases a change goes through, what gates it must pass, and who needs to approve it."

**Visual**: Show full structure diagram

**On-Screen Text**:
```
Constitution Structure

├─ Metadata (Who, when, version)
├─ Principles (Big ideas)
│  └─ Rules (Checkable criteria)
└─ Workflow (Change process)
   ├─ Phases (Stages)
   └─ Gates (Quality checks)
```

---

### Scene 3: Writing Principles (3:00-7:00)

**Visual**: Blank editor, ready to write a principle

**Narration**:
> "Now let's write our first principle. The key question is: what matters most to your project?"

**Visual**: Show thought process with on-screen text

**On-Screen Text**:
```
Example Project: E-commerce API

What matters?
- Customer data security
- API performance
- Code maintainability
- Backwards compatibility
```

**Narration**:
> "Let's start with security. Here's how we'd write that principle."

**Visual**: Type out principle step-by-step

```yaml
principles:
  - id: "security-first"
    name: "Security First"
    description: |
      Security is our top priority. All features must be 
      designed with security in mind from day one.
```

**Narration**:
> "Good start. We have an ID, a name, and a description. But this is still too vague. How do we know if code is 'secure'?"

**Visual**: Add rules section

**Narration**:
> "That's where rules come in. Let's add specific security requirements."

**Visual**: Type out rules

```yaml
    rules:
      - id: "auth-required"
        description: "All endpoints except /health require authentication"
        severity: "error"
        validation:
          type: "code"
          check: "authentication_middleware_present"
      
      - id: "input-validation"
        description: "All user inputs must be validated"
        severity: "error"
        validation:
          type: "code"
          check: "input_validation_present"
      
      - id: "secrets-management"
        description: "No hardcoded secrets in code"
        severity: "error"
        validation:
          type: "pattern"
          pattern: "(password|api_key|secret)\\s*=\\s*['\"]"
          matches: 0  # Should match 0 times
```

**Narration**:
> "Now we have concrete, checkable rules. Let's look at another example - API performance."

**Visual**: Switch to new principle

```yaml
  - id: "api-performance"
    name: "API Performance"
    description: "All API endpoints must meet performance SLAs"
    
    rules:
      - id: "response-time"
        description: "API responses must complete in <500ms (p95)"
        severity: "error"
        validation:
          type: "performance"
          metric: "response_time_p95"
          threshold: 500  # milliseconds
      
      - id: "database-queries"
        description: "Limit N+1 query problems"
        severity: "warning"
        validation:
          type: "code"
          check: "eager_loading_used"
```

**Narration**:
> "Notice how we're specific about what 'performance' means - response times, query patterns. This is key to good principles."

**Visual**: Show comparison table

**On-Screen Text**:
```
❌ Vague Principle:
"Code should be good quality"

✅ Specific Principle:
"Code must achieve:
 - Test coverage ≥ 80%
 - Code quality score ≥ 7.0
 - No high-severity security issues"
```

**Narration**:
> "The difference is specificity. Vague principles can't be enforced. Specific principles can be automatically validated."

---

### Scene 4: Rules & Validation (7:00-10:00)

**Visual**: Show validation types comparison

**Narration**:
> "AGOY supports several types of validation. Let's look at each one."

**Visual**: Pattern-based validation

```yaml
validation:
  type: "pattern"
  pattern: "^/api/v\\d+/"
  matches: "all"  # All API routes must match
```

**Narration**:
> "Pattern validation uses regular expressions to check code structure. Great for naming conventions, file patterns, or code patterns you want to enforce."

**Visual**: Code-based validation

```yaml
validation:
  type: "code"
  check: "authentication_middleware_present"
```

**Narration**:
> "Code validation runs custom checks on your codebase. You write the checker, AGOY runs it. Perfect for complex logic that regex can't handle."

**Visual**: Show example custom checker

```python
# checkers/auth_middleware.py
def authentication_middleware_present(files):
    """Check if auth middleware is configured."""
    for file in files:
        if 'app.use(authMiddleware)' in file.content:
            return True
    return False
```

**Narration**:
> "Here's a simple checker in Python. It looks for a specific middleware call. You can make these as sophisticated as needed."

**Visual**: Metric-based validation

```yaml
validation:
  type: "metric"
  metric: "test_coverage"
  threshold: 80
  operator: ">="
```

**Narration**:
> "Metric validation checks numerical thresholds - test coverage, code quality scores, performance metrics. It integrates with your existing tools like pytest, jest, or sonar."

**Visual**: Schema-based validation

```yaml
validation:
  type: "schema"
  schema: "openapi.yaml"
  check: "breaking_changes"
```

**Narration**:
> "Schema validation ensures API contracts are maintained. It can detect breaking changes in your OpenAPI spec, GraphQL schema, or database migrations."

**Visual**: Show rule severity levels

**On-Screen Text**:
```
Rule Severity Levels

ERROR ❌
- Change is REJECTED
- Cannot proceed
- Use for critical requirements

WARNING ⚠️
- Change is flagged
- Can proceed with acknowledgment
- Use for best practices

INFO ℹ️
- Change is noted
- No blocking
- Use for suggestions
```

---

### Scene 5: Workflow Configuration (10:00-12:00)

**Visual**: Show workflow section of constitution

**Narration**:
> "Now let's configure the workflow - how changes move through your system."

**Visual**: Simple workflow example

```yaml
workflow:
  phases:
    - name: "review"
      gates:
        - type: "constitutional_compliance"
          enabled: true
      
      approval_required: true
      approvers:
        min_count: 1
    
    - name: "implement"
      gates:
        - type: "testing"
          enabled: true
          threshold: 80
        - type: "code_quality"
          enabled: true
          threshold: 7.0
```

**Narration**:
> "This is a simple workflow with two phases: review and implement. In review, we check constitutional compliance and require one approval. In implement, we check tests and code quality."

**Visual**: Show change moving through workflow

**Narration**:
> "Let's see it in action."

**Visual**: Animated diagram

```
Change Proposed
    ↓
REVIEW Phase
├─ Constitutional Compliance ✓
└─ Approval (1 required) ✓
    ↓
IMPLEMENT Phase
├─ Tests (>80%) ✓
└─ Code Quality (>7.0) ✓
    ↓
Change Completed
```

**Visual**: More complex workflow

```yaml
workflow:
  phases:
    - name: "proposal"
      gates:
        - type: "constitutional_compliance"
    
    - name: "review"
      approval_required: true
      approvers:
        min_count: 2
        roles: ["tech_lead", "architect"]
    
    - name: "implement"
      gates:
        - type: "testing"
        - type: "code_quality"
        - type: "security_scan"
    
    - name: "deploy"
      approval_required: true
      approvers:
        min_count: 1
        roles: ["devops_lead"]
      gates:
        - type: "integration_test"
```

**Narration**:
> "For production systems, you might want more phases. This workflow adds a proposal phase for early validation, and a deploy phase with DevOps approval and integration tests."

**Visual**: Show configuration tips

**On-Screen Text**:
```
Workflow Configuration Tips

Small Teams:
- 2-3 phases
- 1 approver
- Basic gates

Medium Teams:
- 3-4 phases
- 2 approvers
- Standard gates

Large Teams:
- 4-5 phases
- Role-based approvers
- Comprehensive gates
```

---

### Scene 6: Real-World Examples (12:00-13:30)

**Visual**: Show three different constitution examples side-by-side

**Narration**:
> "Let's look at three real-world constitutions to see how different projects approach governance."

**Visual**: Example 1 - Startup API

```yaml
# Startup: Fast-moving, small team
principles:
  - API Design (REST conventions)
  - Security (auth + validation)
  - Testing (>70% coverage)

workflow:
  phases: [review, implement]
  approvers: 1
```

**Narration**:
> "A startup might keep it simple - core principles, minimal workflow, fast iteration."

**Visual**: Example 2 - SaaS Product

```yaml
# SaaS: Balanced rigor
principles:
  - API Design (REST + versioning)
  - Security (comprehensive)
  - Performance (SLA compliance)
  - Testing (>85% coverage)

workflow:
  phases: [proposal, review, implement, deploy]
  approvers: 2 (tech lead + product)
```

**Narration**:
> "A SaaS product adds more rigor - performance SLAs, higher test coverage, product owner approval."

**Visual**: Example 3 - Enterprise System

```yaml
# Enterprise: Full governance
principles:
  - API Design (OpenAPI spec)
  - Security (SOC2 compliant)
  - Performance (monitored)
  - Testing (>90% coverage)
  - Compliance (audit trail)

workflow:
  phases: [proposal, design, review, implement, 
           staging, production]
  approvers: 3+ (architect, security, devops)
```

**Narration**:
> "An enterprise system goes all-in - compliance requirements, multiple approval stages, comprehensive testing."

---

### Scene 7: Best Practices (13:30-14:30)

**Visual**: Bullet points appearing

**Narration**:
> "Before we wrap up, here are five best practices for constitution writing."

**On-Screen Text**:
```
1. Start Simple, Add Gradually
   Begin with 2-3 core principles
   Add more as team matures

2. Make Rules Measurable
   "Fast" ❌ → "< 500ms p95" ✓
   "Clean" ❌ → "Quality score > 7" ✓

3. Use Appropriate Severity
   Don't make everything an ERROR
   Warnings for best practices

4. Involve the Team
   Constitution is a team agreement
   Get input from everyone

5. Evolve Over Time
   Review quarterly
   Adjust based on learnings
```

---

### Scene 8: Call to Action (14:30-15:00)

**Visual**: Show tutorial links

**Narration**:
> "Ready to write your constitution? Check out our step-by-step tutorial 'Creating Your First Constitution' where we'll build one together from scratch."

**Visual**: Show documentation links

**On-Screen Text**:
```
📖 Tutorial: docs.agoy.dev/tutorials/first-constitution
📋 Examples: docs.agoy.dev/examples/
💬 Questions: github.com/agoy-agent/discussions
```

**Narration**:
> "In the next video, we'll dive into change management - how to propose, review, and implement changes using your constitution."

**Visual**: Fade to end screen

---

## 🎬 Production Notes

### Equipment Needed
- Screen recording software
- Code editor with YAML syntax highlighting
- Diagramming tool for workflow visualization
- Microphone for narration

### Recording Tips
1. **Editor Setup**: Use large font (18pt), dark theme
2. **Typing Speed**: Type slowly for viewers to follow
3. **Highlighting**: Use colored boxes to highlight sections
4. **Pacing**: Pause after each rule/principle for comprehension
5. **Examples**: Keep them realistic but simplified

### Editing Checklist
- [ ] Add zoom-in on complex YAML blocks
- [ ] Animate workflow diagrams
- [ ] Add "before/after" comparisons
- [ ] Include side-by-side for examples
- [ ] Add subtle background music

### Assets Needed
- Constitution template files
- Example constitutions (startup, SaaS, enterprise)
- Workflow animation diagrams
- Validation type comparison graphics
- Best practices infographic

### Accessibility
- [ ] Add captions for all spoken content
- [ ] Ensure YAML code is readable (high contrast)
- [ ] Slow down for complex concepts
- [ ] Provide constitution templates in description

---

**Previous Script**: [Introduction to AGOY Agent](./01-introduction.md)  
**Next Script**: [Change Management in Action](./03-changes.md)
