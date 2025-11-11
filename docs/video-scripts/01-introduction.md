# 🎬 Video Script: Introduction to AGOY Agent

> **Video Duration**: 8-10 minutes
> 
> **Target Audience**: Developers new to AGOY Agent
> 
> **Learning Objectives**: 
> - Understand what AGOY Agent is and why it exists
> - See the problem it solves
> - Get excited to try it

---

## 📋 Video Structure

| Section | Duration | Content |
|---------|----------|---------|
| Hook | 0:00-0:30 | Problem statement + intrigue |
| What is AGOY | 0:30-2:00 | Core concept explanation |
| The Problem | 2:00-4:00 | Show pain points without AGOY |
| The Solution | 4:00-7:00 | Demo of AGOY in action |
| Call to Action | 7:00-8:00 | Next steps |

---

## 🎥 Scene-by-Scene Script

### Scene 1: Hook (0:00-0:30)

**Visual**: Screen recording of chaotic Git log with inconsistent commit messages

**Narration**:
> "Have you ever looked at your project's Git history and wondered... how did we get here? Why did we make this decision? Who approved this breaking change? And most importantly... is this code even aligned with what we said we'd build?"

**Visual**: Zoom into one particularly problematic commit

**Narration**:
> "If you've felt this pain, you're not alone. And there's a better way. Meet AGOY Agent."

**Visual**: Transition to AGOY logo with tagline

**On-Screen Text**: 
```
AGOY Agent v3.0
Constitutional Governance for Software Development
```

---

### Scene 2: What is AGOY? (0:30-2:00)

**Visual**: Split screen - Constitution document on left, code project on right

**Narration**:
> "AGOY Agent is a tool that brings constitutional governance to your software projects. Just like a country has a constitution that defines its core principles and laws, your codebase can have a constitution that defines how it should evolve."

**Visual**: Highlight constitution.yaml file

**Narration**:
> "This is a project constitution. It's a YAML file that declares your project's principles - things like 'all APIs must be RESTful', 'security comes first', or 'test coverage must be above 80%'."

**Visual**: Show example principle

```yaml
principles:
  - id: "api-rest"
    name: "RESTful API Design"
    description: "All APIs must follow REST principles"
```

**Narration**:
> "But here's the key difference: these aren't just guidelines or suggestions. They're enforced rules. Every change to your codebase must prove it aligns with your constitution, or it's rejected."

**Visual**: Show change proposal being validated against constitution

**On-Screen Text**: 
```
Change: Add GraphQL endpoint
Constitution Check: ❌ REJECTED
Reason: Violates "api-rest" principle
```

---

### Scene 3: The Problem (2:00-4:00)

**Visual**: Terminal showing traditional Git workflow

**Narration**:
> "Let's look at how most teams work today. You write some code, commit it, push it, and hope for the best."

**Visual**: Show developer making a commit

```bash
$ git commit -m "quick fix"
$ git push
```

**Narration**:
> "But what happens when a developer accidentally introduces a breaking change?"

**Visual**: Show another developer's code breaking

**Narration**:
> "Or when someone adds a feature that contradicts your architectural decisions?"

**Visual**: Show architecture diagram with inconsistent additions

**Narration**:
> "Or when technical debt slowly creeps in because there's no systematic way to enforce your standards?"

**Visual**: Show accumulating 'TODO' comments and warning messages

**Narration**:
> "The problem is: traditional version control tells you WHAT changed and WHO changed it. But it doesn't tell you WHY it was allowed, or whether it should have been allowed at all."

**Visual**: Show comparison table

**On-Screen Text**:
```
Traditional Git:
✓ What changed?
✓ Who changed it?
✓ When did it change?
✗ Why is it allowed?
✗ Does it follow our principles?
✗ Was the right process followed?

AGOY Agent:
✓ What changed?
✓ Who changed it?
✓ When did it change?
✓ Why is it allowed?        ← NEW
✓ Does it follow our principles? ← NEW
✓ Was the right process followed? ← NEW
```

---

### Scene 4: The Solution - Demo (4:00-7:00)

**Visual**: Terminal in a fresh project directory

**Narration**:
> "Let me show you how AGOY Agent solves this. We'll start with a simple Node.js project."

**Visual**: Show project structure

```
my-api/
├── src/
├── tests/
└── package.json
```

**Narration**:
> "First, we initialize AGOY Agent and create our constitution."

**Visual**: Terminal command

```bash
$ agoy init
```

**Visual**: Wizard-style questionnaire appears

**Narration**:
> "AGOY asks us a few questions about our project: What principles matter to us? What quality standards do we want? Who should approve changes?"

**Visual**: Show filled-in responses

```
✓ Project type: API Server
✓ Primary principles: 
  - RESTful API Design
  - Security First
  - High Test Coverage
✓ Test coverage threshold: 80%
✓ Approval workflow: Yes (1 reviewer required)
```

**Visual**: Constitution file is generated

**Narration**:
> "And just like that, we have our constitution. Now, let's see what happens when we try to make a change."

**Visual**: Developer starts writing code

**Narration**:
> "I want to add a new endpoint. With AGOY, I don't just write code and commit. I first propose the change."

**Visual**: Terminal command

```bash
$ agoy propose --title "Add user search endpoint"
```

**Visual**: Change proposal editor opens

**Narration**:
> "I describe what I want to build, and AGOY immediately checks if it aligns with our constitution."

**Visual**: Show constitutional compliance check

```
Checking constitutional compliance...

✓ RESTful API Design: PASS
  - Endpoint follows REST conventions
✓ Security First: PASS
  - Authentication required
✓ High Test Coverage: PENDING
  - Tests will be required during implementation
  
Status: PROPOSED ✓
```

**Narration**:
> "It passes! Now my change moves to review."

**Visual**: Show notification to reviewer

**Narration**:
> "A teammate reviews the proposal, sees it's constitutional, and approves it."

**Visual**: Show approval notification

```
Change CHG-2024-001 approved by @alice
Status: APPROVED → Ready for implementation
```

**Narration**:
> "Now I implement the code."

**Visual**: Show code being written + tests being added

**Narration**:
> "As I work, AGOY runs quality gates - automated checks that ensure I'm following through on what I promised."

**Visual**: Show quality gates running

```
Running quality gates...
✓ Tests written (coverage: 87%)
✓ Code quality (score: 8.2/10)
✓ Security scan (no issues)
✓ Constitutional compliance verified

Status: IMPLEMENTED ✓
```

**Narration**:
> "Everything passes. The change is complete, and we have a full audit trail: what changed, why it was allowed, who approved it, and proof that it meets our standards."

**Visual**: Show change history

```yaml
change:
  id: "CHG-2024-001"
  title: "Add user search endpoint"
  status: "completed"
  
  history:
    - 2024-01-15 10:30: Proposed by @bob
    - 2024-01-15 11:00: Constitutional check passed
    - 2024-01-15 14:00: Approved by @alice
    - 2024-01-16 09:00: Implementation started
    - 2024-01-16 16:00: Quality gates passed
    - 2024-01-16 16:30: Completed
```

---

### Scene 5: Benefits Highlight (7:00-7:45)

**Visual**: Animated infographic

**Narration**:
> "So what do you get with AGOY Agent?"

**Visual**: Show bullet points appearing

**On-Screen Text**:
```
✅ Consistency: Every change follows your principles
✅ Quality: Automated enforcement of standards
✅ Traceability: Full audit trail of decisions
✅ Team Alignment: Everyone knows the rules
✅ Reduced Technical Debt: No more "I'll fix it later"
```

**Narration**:
> "Most importantly, you get peace of mind. Your codebase evolves intentionally, not accidentally."

---

### Scene 6: Call to Action (7:45-8:30)

**Visual**: AGOY website homepage

**Narration**:
> "Ready to try AGOY Agent? It takes just 5 minutes to set up."

**Visual**: Show installation command

```bash
pip install agoy-agent
agoy init
```

**Narration**:
> "Start with our Getting Started tutorial, create your first constitution, and see how constitutional governance can transform your development process."

**Visual**: Show links appearing

**On-Screen Text**:
```
📚 Docs: docs.agoy.dev
🚀 Get Started: docs.agoy.dev/tutorials/getting-started
💬 Community: github.com/agoy-agent/discussions
```

**Narration**:
> "Thanks for watching! See you in the next video where we'll dive deep into creating your first constitution."

**Visual**: Fade to end screen with social links and next video thumbnail

---

## 🎬 Production Notes

### Equipment Needed
- Screen recording software (OBS Studio recommended)
- Microphone for narration (Blue Yeti or similar)
- Video editing software (DaVinci Resolve, Final Cut Pro, or Premiere)

### Recording Tips
1. **Screen Recording**: Record at 1920x1080, 30fps
2. **Terminal**: Use large font (18pt+), high contrast theme
3. **Code**: Syntax highlighting enabled, zoom in on important parts
4. **Pacing**: Pause 2 seconds after each command before showing result
5. **Narration**: Record audio separately for better quality

### Editing Checklist
- [ ] Remove long pauses and mistakes
- [ ] Add smooth transitions between scenes
- [ ] Zoom in on important text/code
- [ ] Add background music (soft, non-distracting)
- [ ] Add captions/subtitles
- [ ] Test video at 1.5x speed (should still be clear)

### Assets Needed
- AGOY logo (PNG with transparency)
- Project constitution example file
- Sample Git history (messy vs clean)
- Comparison table graphics
- Benefits infographic
- End screen template

### Accessibility
- [ ] Add closed captions (auto-generated + manually corrected)
- [ ] Ensure text on screen is readable (min 16pt)
- [ ] Use high contrast colors
- [ ] Provide transcript in video description

---

**Next Script**: [Constitution Deep Dive](./02-constitution.md)
