# 🎬 Video Script: Change Management in Action

> **Video Duration**: 10-12 minutes
> 
> **Target Audience**: Developers ready to use AGOY daily
> 
> **Prerequisites**: 
> - Watched "Introduction to AGOY Agent"
> - Watched "Constitution Deep Dive"
> 
> **Learning Objectives**: 
> - Master the change proposal workflow
> - Understand quality gates and approvals
> - Learn best practices for daily use

---

## 📋 Video Structure

| Section | Duration | Content |
|---------|----------|---------|
| Intro | 0:00-0:30 | What we'll build |
| Propose | 0:30-3:00 | Creating a change proposal |
| Review | 3:00-5:00 | Approval process |
| Implement | 5:00-8:00 | Implementation + quality gates |
| Complete | 8:00-9:30 | Deployment and completion |
| Tips | 9:30-11:00 | Best practices |
| Wrap | 11:00-12:00 | Next steps |

---

## 🎥 Scene-by-Scene Script

### Scene 1: Introduction (0:00-0:30)

**Visual**: Split screen - left showing messy Git workflow, right showing AGOY workflow

**Narration**:
> "You've learned what AGOY is, and how to write a constitution. Now let's see it in action. Today, we're adding a new feature to a real project, using AGOY Agent to manage the entire change from proposal to production."

**Visual**: Zoom into AGOY workflow side

**Narration**:
> "Our example: Adding a password reset feature to an authentication API. Let's go."

---

### Scene 2: Starting Point (0:30-1:30)

**Visual**: Show project structure

```
auth-api/
├── constitution.yaml
├── src/
│   ├── routes/
│   ├── services/
│   └── models/
├── tests/
└── changes/
```

**Narration**:
> "Here's our project. We have a constitution in place with principles around security, API design, and testing. Let's check what it says about our planned feature."

**Visual**: Open constitution.yaml, highlight security principle

```yaml
principles:
  - id: "security-first"
    name: "Security First"
    rules:
      - id: "auth-required"
        description: "All endpoints require authentication"
      - id: "rate-limiting"
        description: "Sensitive operations must have rate limiting"
      - id: "audit-logging"
        description: "Security events must be logged"
```

**Narration**:
> "Good news - our constitution has clear security requirements. Password reset is a sensitive operation, so we'll need rate limiting and audit logging. Let's propose the change."

---

### Scene 3: Proposing a Change (1:30-3:00)

**Visual**: Terminal, ready to run command

**Narration**:
> "With AGOY, we don't start by writing code. We start by proposing what we want to build."

**Visual**: Run command

```bash
$ agoy propose
```

**Visual**: Interactive wizard appears

```
AGOY Change Proposal

✓ Change ID: CHG-2024-042 (auto-generated)
? Title: Add password reset feature
? Type: (Use arrow keys)
  ❯ feature
    bugfix
    refactor
    breaking-change
```

**Narration**:
> "AGOY asks for basic information. This is a feature, so we'll select that."

**Visual**: Select "feature", continue

```
? Description: Allow users to request password reset via email
? Estimated size: (Use arrow keys)
    small (< 100 lines)
  ❯ medium (100-500 lines)
    large (> 500 lines)
```

**Narration**:
> "We estimate this is a medium change - new endpoint, email service integration, tests. Now comes the important part: constitutional alignment."

**Visual**: Constitutional alignment section

```
Constitutional Alignment:

? Which principles does this change relate to?
  ✓ security-first
  ✓ api-design
  ✓ testing-standards
```

**Narration**:
> "We select relevant principles. AGOY will validate our change against each one."

**Visual**: Specification section

```
Specification:

? API Endpoint: POST /v1/auth/password-reset
? Request body schema: { "email": "string" }
? Response codes: 200 (success), 429 (rate limit), 400 (invalid)
? Rate limit: 3 requests per hour per IP
```

**Narration**:
> "We provide technical details. This helps reviewers understand exactly what we're building."

**Visual**: Proposal submitted

```
✓ Change proposal created: CHG-2024-042
✓ Running constitutional compliance check...

Constitutional Compliance: CHECKING...
```

---

### Scene 4: Constitutional Validation (3:00-4:30)

**Visual**: Show validation process in real-time

```
Validating against principles...

✓ security-first
  ✓ Rate limiting: SPECIFIED (3 req/hour)
  ✓ Audit logging: REQUIRED (to be implemented)
  ✓ Input validation: REQUIRED (email format)

✓ api-design
  ✓ Endpoint follows REST conventions
  ✓ Versioned: /v1/auth/password-reset
  ✓ Standard HTTP codes

✓ testing-standards
  ⚠ Test coverage target: 80% (to be verified during implementation)

───────────────────────────────────────
Result: COMPLIANT ✓

Status: PROPOSED → REVIEWED
```

**Narration**:
> "Perfect! Our proposal passes constitutional validation. Notice the warning on test coverage - that's expected at proposal stage. We'll need to prove coverage during implementation."

**Visual**: Show notification

```
📬 Notification sent to reviewers:
   - @alice (Team Lead)
   - @bob (Security Lead)
```

**Narration**:
> "AGOY notifies the right people based on which principles are involved. Since this touches security, our Security Lead is looped in."

---

### Scene 5: Review Process (4:30-5:30)

**Visual**: Switch to reviewer's perspective

**Narration**:
> "Let's see what the review process looks like. Alice, our Team Lead, receives the notification."

**Visual**: Show review command

```bash
$ agoy review CHG-2024-042
```

**Visual**: Review screen appears

```
Change: CHG-2024-042 - Add password reset feature
Author: @charlie
Status: REVIEWED (awaiting approval)

Constitutional Compliance: ✓ PASSED
  • security-first: Compliant
  • api-design: Compliant
  • testing-standards: Pending verification

Specification:
  Endpoint: POST /v1/auth/password-reset
  Rate limit: 3 req/hour
  Audit logging: Yes
  
Impact Assessment:
  Files affected: ~8 files
  Services affected: auth-api, email-service
  Database changes: None
  Breaking changes: None

? Your decision:
  ❯ Approve
    Request changes
    Reject
```

**Narration**:
> "Alice reviews the proposal. It's constitutional, impact is clear, no breaking changes. She approves."

**Visual**: Show approval

```bash
✓ Approved by @alice
✓ Approved by @bob (Security Lead)

Required approvals: 2/2 ✓

Status: REVIEWED → APPROVED
```

**Narration**:
> "Both approvals received! Now we can implement."

---

### Scene 6: Implementation (5:30-8:00)

**Visual**: Back to developer's terminal

```bash
$ agoy implement CHG-2024-042
```

**Visual**: Implementation starts

```
✓ Change CHG-2024-042 is APPROVED
✓ Creating implementation branch: feature/chg-2024-042
✓ Tracking implementation progress...

Status: APPROVED → IMPLEMENTING
```

**Narration**:
> "AGOY creates a branch and starts tracking our implementation. Now we write code."

**Visual**: Show code being written - speed up (timelapse style)

Files created/modified:
- `src/routes/passwordReset.js`
- `src/services/emailService.js`
- `src/middleware/rateLimit.js`
- `tests/passwordReset.test.js`

**Narration** (voiceover during timelapse):
> "We implement the feature: new route for password reset, email service integration, rate limiting middleware, and comprehensive tests."

**Visual**: Timelapse ends, show completed code

**Narration**:
> "Code complete. Now let's see if it passes quality gates."

**Visual**: Run quality gates

```bash
$ agoy validate
```

**Visual**: Quality gates execute

```
Running Quality Gates for CHG-2024-042...

Gate 1: Constitutional Compliance
  ✓ Rate limiting implemented (3 req/hour)
  ✓ Audit logging present
  ✓ Email validation implemented
  Result: PASS ✓

Gate 2: Testing
  ✓ Unit tests: 15 new tests
  ✓ Integration tests: 3 new tests
  ✓ Coverage: 87% (threshold: 80%)
  Result: PASS ✓

Gate 3: Code Quality
  ✓ Linting: No errors
  ✓ Code quality score: 8.1/10
  Result: PASS ✓

Gate 4: Security Scan
  ✓ No high/critical vulnerabilities
  ✓ Dependencies up to date
  Result: PASS ✓

───────────────────────────────────────
All Gates: PASSED ✓

Status: IMPLEMENTING → IMPLEMENTED
```

**Narration**:
> "Excellent! All quality gates pass. Our code is constitutional, well-tested, high quality, and secure."

---

### Scene 7: Deployment (8:00-9:00)

**Visual**: Show deployment command

```bash
$ agoy deploy CHG-2024-042 --environment staging
```

**Visual**: Deployment progress

```
Deploying CHG-2024-042 to staging...

✓ Code pushed to staging branch
✓ CI/CD pipeline triggered
✓ Build successful
✓ Integration tests: PASS
✓ Smoke tests: PASS
✓ Deployed to staging

Status: IMPLEMENTED → DEPLOYED (staging)
```

**Narration**:
> "We deploy to staging first. AGOY runs integration tests and smoke tests to ensure everything works in a production-like environment."

**Visual**: Show production deployment

```bash
$ agoy deploy CHG-2024-042 --environment production
```

**Visual**: Production deployment with monitoring

```
Deploying to production...

✓ Final approval received
✓ Code pushed to production branch
✓ Deployed to production
✓ Monitoring active

Status: DEPLOYED (staging) → COMPLETED
```

**Narration**:
> "After validation in staging, we deploy to production. Change complete!"

---

### Scene 8: Audit Trail (9:00-9:30)

**Visual**: Show change history

```bash
$ agoy show CHG-2024-042
```

**Visual**: Full change history appears

```
Change: CHG-2024-042 - Add password reset feature
Status: COMPLETED ✓

Timeline:
  2024-02-15 10:00: Proposed by @charlie
  2024-02-15 10:05: Constitutional check: PASS
  2024-02-15 11:30: Approved by @alice
  2024-02-15 11:45: Approved by @bob
  2024-02-15 14:00: Implementation started
  2024-02-16 09:00: Quality gates: PASS
  2024-02-16 10:00: Deployed to staging
  2024-02-16 15:00: Deployed to production
  2024-02-16 15:30: Completed

Constitutional Alignment:
  ✓ security-first (all rules met)
  ✓ api-design (all rules met)
  ✓ testing-standards (87% coverage)

Files Changed: 8 files, +342 lines, -12 lines
Quality: 8.1/10
Test Coverage: 87%
```

**Narration**:
> "Here's the complete audit trail. Every step documented, every decision recorded. If someone asks 'why did we do this?' six months from now, the answer is right here."

---

### Scene 9: Best Practices (9:30-11:00)

**Visual**: Show tips overlay

**Narration**:
> "Let me share some best practices for using AGOY day-to-day."

**On-Screen Text** (appearing one by one):

```
1️⃣ Propose Before You Code
   Don't write code first, then propose
   Get alignment early

2️⃣ Write Clear Specifications
   Future you will thank you
   Reviewers can approve faster

3️⃣ Run Validation Locally
   $ agoy validate --dry-run
   Catch issues before pushing

4️⃣ Keep Changes Focused
   One feature/bug per change
   Easier to review and rollback

5️⃣ Update Documentation
   Add docs in the same change
   Keep everything synchronized

6️⃣ Learn from Rejections
   If a change is rejected, understand why
   Update constitution if rules are unclear

7️⃣ Review the Metrics
   $ agoy metrics --period 30d
   Identify bottlenecks, improve process
```

**Visual**: Show common mistakes

**On-Screen Text**:
```
Common Mistakes to Avoid

❌ Skipping proposal step
   "I'll just commit and ask forgiveness"
   
❌ Vague descriptions
   "Fix bug" → What bug? How?
   
❌ Ignoring warnings
   Warnings today = errors tomorrow
   
❌ Rushing approvals
   Take time to review properly
   
❌ Bypassing gates
   Gates exist for good reasons
```

---

### Scene 10: Wrap Up (11:00-12:00)

**Visual**: Show documentation links

**Narration**:
> "You now know how to use AGOY Agent in your daily workflow - from proposal to production, with full constitutional governance along the way."

**Visual**: Show example projects

**On-Screen Text**:
```
See AGOY in action:

📱 Mobile App Example
   docs.agoy.dev/examples/mobile-app

🏗️ Microservices Example
   docs.agoy.dev/examples/microservices

🌐 Web Application Example
   docs.agoy.dev/examples/web-application
```

**Narration**:
> "Want to see more examples? Check out our documentation for full project examples showing AGOY in different contexts."

**Visual**: Call to action

**On-Screen Text**:
```
Ready to get started?

📚 Installation Guide: docs.agoy.dev/install
🚀 Quick Start: docs.agoy.dev/tutorials/getting-started
💬 Community: github.com/agoy-agent/discussions

Start building with confidence. Start with AGOY.
```

**Visual**: Fade to end screen

---

## 🎬 Production Notes

### Equipment Needed
- Screen recording software (1920x1080, 60fps for smooth animations)
- Code editor with theme matching brand
- Terminal with custom prompt and colors
- Microphone for clear narration

### Recording Tips
1. **Command Pacing**: Type commands slowly, pause before Enter
2. **Results Display**: Show results for 3-4 seconds before moving on
3. **Highlights**: Use colored overlays for important information
4. **Split Screen**: Use when showing multiple perspectives (developer/reviewer)
5. **Animations**: Smooth transitions between steps

### Editing Checklist
- [ ] Add progress bar showing workflow stages
- [ ] Highlight key information (approvals, gate results)
- [ ] Speed up code writing (timelapse at 4-8x)
- [ ] Add zoom effects for important details
- [ ] Include subtle checkmarks ✓ for completed steps
- [ ] Add error examples (what NOT to do)

### Assets Needed
- Code samples (password reset implementation)
- Terminal output examples
- Approval notification mockups
- Quality gate result screens
- Best practices infographic
- Common mistakes comparison table

### Accessibility
- [ ] Closed captions for all narration
- [ ] High contrast terminal output
- [ ] Pause on important information
- [ ] Text alternatives for visual elements
- [ ] Provide command cheat sheet in description

### Bonus Content (for description)
```markdown
Commands used in this video:
- agoy propose
- agoy review <change-id>
- agoy implement <change-id>
- agoy validate
- agoy deploy <change-id> --environment <env>
- agoy show <change-id>
- agoy metrics --period 30d

Full transcript and code examples:
docs.agoy.dev/video-transcripts/03-changes
```

---

**Previous Script**: [Constitution Deep Dive](./02-constitution.md)  
**Up Next**: More tutorials at [docs.agoy.dev](https://docs.agoy.dev)
