# {{PROJECT_NAME}} - Project Constitution

**Version:** {{VERSION}}  
**Governance Model:** Startup - Fast-paced Innovation  
**Created:** {{CREATED_AT}}  
**Last Updated:** {{UPDATED_AT}}

---

## 🎯 Purpose

This constitution establishes the foundational principles and governance for **{{PROJECT_NAME}}**, ensuring consistent development practices while maintaining the agility and speed required for startup success.

---

## 🏛️ Governance Model: Startup

### Decision Making
- **Fast-paced decisions** with Founder/CTO oversight
- **Team input** encouraged but not required for all decisions
- **Experimentation** prioritized over perfect planning
- **Weekly retrospectives** to adjust course quickly

### Approval Process
- **Small changes**: Individual developer discretion
- **Medium changes**: Tech lead approval
- **Major changes**: Founder/CTO approval
- **Breaking changes**: Team discussion + Founder approval

---

## 📜 Core Principles

### I. Move Fast with Stable Infrastructure
**Category:** Development | **Compliance:** Recommended

**Description:**  
Prioritize rapid development and iteration while maintaining infrastructure stability and reliability. Speed is critical for startup success, but not at the cost of system reliability.

**Rationale:**  
Startups must iterate quickly to find product-market fit, but downtime and instability erode user trust and waste engineering time.

**Implementation:**
- ✅ Ship features in small, incremental releases
- ✅ Maintain staging environment for testing
- ✅ Use feature flags for risky deployments
- ✅ Automate critical infrastructure with monitoring
- ✅ Keep core services simple and reliable

**Violations:**
- ❌ Deploying untested changes to production
- ❌ No rollback strategy for deployments
- ❌ Ignoring infrastructure monitoring alerts
- ❌ Over-engineering solutions before validation

---

### II. Specification-First for Major Features
**Category:** Development | **Compliance:** Mandatory

**Description:**  
Major features (>3 days of work) must begin with a lightweight specification document. Small features can proceed with task-level documentation.

**Rationale:**  
Ensures team alignment and prevents wasted effort on misunderstood requirements, without slowing down small improvements.

**Implementation:**
- ✅ Create spec for features impacting multiple systems
- ✅ Define clear success criteria
- ✅ Get stakeholder sign-off before coding
- ✅ Keep specs concise and actionable
- ✅ Update spec as requirements evolve

**Violations:**
- ❌ Starting major feature without spec
- ❌ Vague or missing acceptance criteria
- ❌ Building features without stakeholder input

---

### III. Automated Testing for Critical Paths
**Category:** Testing | **Compliance:** Recommended

**Description:**  
Critical user paths and core business logic must have automated tests. Comprehensive test coverage is aspirational, not mandatory.

**Rationale:**  
Prevents breaking core functionality while allowing speed on non-critical features. Focuses testing effort where it matters most.

**Implementation:**
- ✅ Test signup/login flows
- ✅ Test payment processing
- ✅ Test data integrity operations
- ✅ Aim for 60%+ coverage on core modules
- ✅ Run tests in CI/CD pipeline

**Violations:**
- ❌ No tests for payment processing
- ❌ Broken tests ignored in CI
- ❌ Core business logic untested

---

### IV. Security by Default
**Category:** Security | **Compliance:** Mandatory

**Description:**  
Security cannot be compromised for speed. All features must implement basic security practices from day one.

**Rationale:**  
Security breaches can destroy startups. Better to launch slowly than to launch insecurely.

**Implementation:**
- ✅ Input validation on all user inputs
- ✅ Authentication on protected endpoints
- ✅ HTTPS for all connections
- ✅ Secrets in environment variables, not code
- ✅ Regular dependency security updates

**Violations:**
- ❌ Storing passwords in plain text
- ❌ SQL injection vulnerabilities
- ❌ Exposing sensitive data in APIs
- ❌ No rate limiting on public endpoints

---

### V. Documentation Where It Matters
**Category:** Documentation | **Compliance:** Recommended

**Description:**  
Document APIs, deployment procedures, and onboarding. Internal code documentation is encouraged but not mandatory.

**Rationale:**  
Enables team scaling and reduces single points of failure, without creating documentation overhead that slows development.

**Implementation:**
- ✅ API documentation (OpenAPI/Swagger)
- ✅ Deployment runbooks
- ✅ Onboarding guide for new engineers
- ✅ Architecture diagrams for complex systems
- ✅ README for each major component

**Violations:**
- ❌ No API documentation
- ❌ Tribal knowledge for deployments
- ❌ No onboarding guide

---

## 🚦 Quality Gates

### Constitution Phase
- [ ] At least 3 core principles defined
- [ ] Governance model documented
- [ ] Team acknowledges constitution

### Specification Phase (Major Features)
- [ ] Feature specification created
- [ ] Acceptance criteria defined
- [ ] Stakeholder approval obtained

### Planning Phase
- [ ] Technical approach outlined
- [ ] Dependencies identified
- [ ] Effort estimated

### Implementation Phase
- [ ] Critical paths tested
- [ ] Security checklist completed
- [ ] Deployment plan documented
- [ ] Code reviewed by another engineer

---

## 🔍 Compliance Rules

### Automated Checks

#### Rule: spec-exists-major
- **Principle:** Specification-First for Major Features
- **Scope:** Specifications
- **Severity:** Mandatory
- **Check:** Major features have spec files
- **Auto-fix:** No

#### Rule: critical-test-coverage
- **Principle:** Automated Testing for Critical Paths
- **Scope:** Code
- **Severity:** Recommended
- **Check:** Critical paths have test coverage
- **Auto-fix:** No

#### Rule: security-basics
- **Principle:** Security by Default
- **Scope:** Code
- **Severity:** Mandatory
- **Check:** Input validation, auth checks, HTTPS
- **Auto-fix:** No

---

## 📊 Metrics & Success

### Development Velocity
- Track: Features shipped per sprint
- Target: Maintain or increase velocity
- Review: Weekly

### Quality Indicators
- Track: Production bugs per release
- Target: <3 critical bugs per week
- Review: Weekly

### Test Coverage
- Track: Coverage for critical paths
- Target: >60% for core modules
- Review: Monthly

---

## 🔄 Constitution Updates

This constitution is a living document and should evolve with the team and product.

**Update Process:**
1. Propose change in team meeting or async
2. Discuss impact and alternatives
3. Founder/CTO approves
4. Update constitution version
5. Communicate to team

**Review Cadence:** Quarterly or as needed

---

## 🤝 Team Agreement

By working on {{PROJECT_NAME}}, team members agree to:
- Follow these principles to the best of their ability
- Speak up when principles are unclear or blocking progress
- Suggest improvements to this constitution
- Prioritize team success over individual preferences

---

## 📝 Notes

{{CUSTOM_NOTES}}

---

**Generated by AGOY Agent v3.0 Constitutional Framework**  
**Template:** Startup Constitution  
**Languages:** {{PROGRAMMING_LANGUAGES}}
