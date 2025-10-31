# Change Proposal: {{ CHANGE_TITLE }}

**Change ID:** `{{ CHANGE_ID }}`  
**Type:** {{ CHANGE_TYPE }}  
**Impact Level:** {{ IMPACT_LEVEL }}  
**Status:** {{ STATUS }}  
**Created by:** {{ CREATED_BY }}  
**Created:** {{ CREATED_AT }}

---

## 📋 Summary

{{ SUMMARY }}

---

## 🎯 Why (Problem Statement)

**What problem does this solve?**

{{ WHY_DESCRIPTION }}

### Pain Points
- {{ PAIN_POINT_1 }}
- {{ PAIN_POINT_2 }}
- {{ PAIN_POINT_3 }}

### Business Justification
{{ BUSINESS_JUSTIFICATION }}

---

## 💡 What (Proposed Solution)

**What will change?**

{{ WHAT_DESCRIPTION }}

### Scope of Changes
- {{ SCOPE_1 }}
- {{ SCOPE_2 }}
- {{ SCOPE_3 }}

### Affected Components
- {{ COMPONENT_1 }}
- {{ COMPONENT_2 }}

### Affected Specifications
- {{ SPEC_1 }}
- {{ SPEC_2 }}

---

## 🔧 How (Implementation Approach)

**Technical approach and methodology:**

{{ HOW_DESCRIPTION }}

### Implementation Steps
1. {{ STEP_1 }}
2. {{ STEP_2 }}
3. {{ STEP_3 }}
4. {{ STEP_4 }}

### Technical Decisions
{{ TECHNICAL_DECISIONS }}

---

## ⚠️ Breaking Changes

{{ #if HAS_BREAKING_CHANGES }}
**This change includes breaking changes!**

### Breaking Change #1
**What breaks:** {{ BREAKING_WHAT_1 }}  
**Why necessary:** {{ BREAKING_WHY_1 }}  
**Migration path:** {{ BREAKING_MIGRATION_1 }}  
**Estimated effort:** {{ BREAKING_EFFORT_1 }}

### Breaking Change #2
**What breaks:** {{ BREAKING_WHAT_2 }}  
**Why necessary:** {{ BREAKING_WHY_2 }}  
**Migration path:** {{ BREAKING_MIGRATION_2 }}  
**Estimated effort:** {{ BREAKING_EFFORT_2 }}

{{ else }}
✅ No breaking changes
{{ /if }}

---

## 📝 Tasks Breakdown

### Phase 1: Preparation
- [ ] **Task 1.1:** {{ TASK_1_1 }}
- [ ] **Task 1.2:** {{ TASK_1_2 }}
- [ ] **Task 1.3:** {{ TASK_1_3 }}

### Phase 2: Implementation
- [ ] **Task 2.1:** {{ TASK_2_1 }}
- [ ] **Task 2.2:** {{ TASK_2_2 }}
- [ ] **Task 2.3:** {{ TASK_2_3 }}

### Phase 3: Testing & Validation
- [ ] **Task 3.1:** {{ TASK_3_1 }}
- [ ] **Task 3.2:** {{ TASK_3_2 }}
- [ ] **Task 3.3:** {{ TASK_3_3 }}

### Phase 4: Documentation & Deployment
- [ ] **Task 4.1:** {{ TASK_4_1 }}
- [ ] **Task 4.2:** {{ TASK_4_2 }}
- [ ] **Task 4.3:** {{ TASK_4_3 }}

**Estimated Total Effort:** {{ ESTIMATED_EFFORT }}  
**Target Completion:** {{ TARGET_COMPLETION }}

---

## 🔗 Dependencies

### Depends On
{{ #if DEPENDS_ON }}
- {{ DEPENDENCY_1 }}
- {{ DEPENDENCY_2 }}
{{ else }}
*No dependencies*
{{ /if }}

### Blocks
{{ #if BLOCKS }}
- {{ BLOCKS_1 }}
- {{ BLOCKS_2 }}
{{ else }}
*Not blocking any changes*
{{ /if }}

### Related Changes
{{ #if RELATED }}
- {{ RELATED_1 }}
- {{ RELATED_2 }}
{{ else }}
*No related changes*
{{ /if }}

---

## 🧪 Testing Strategy

### Unit Tests
{{ UNIT_TEST_STRATEGY }}

### Integration Tests
{{ INTEGRATION_TEST_STRATEGY }}

### E2E Tests
{{ E2E_TEST_STRATEGY }}

### Performance Tests
{{ PERFORMANCE_TEST_STRATEGY }}

### Test Coverage Target
{{ TEST_COVERAGE_TARGET }}

---

## 🔄 Rollback Plan

**If issues arise, this is the rollback approach:**

{{ ROLLBACK_PLAN }}

### Rollback Steps
1. {{ ROLLBACK_STEP_1 }}
2. {{ ROLLBACK_STEP_2 }}
3. {{ ROLLBACK_STEP_3 }}

### Data Rollback
{{ DATA_ROLLBACK }}

---

## 🎯 Success Criteria

**This change will be considered successful when:**

- [ ] {{ SUCCESS_CRITERION_1 }}
- [ ] {{ SUCCESS_CRITERION_2 }}
- [ ] {{ SUCCESS_CRITERION_3 }}
- [ ] {{ SUCCESS_CRITERION_4 }}

---

## 🔍 Alternatives Considered

### Alternative 1: {{ ALTERNATIVE_1_NAME }}
**Pros:** {{ ALTERNATIVE_1_PROS }}  
**Cons:** {{ ALTERNATIVE_1_CONS }}  
**Why not chosen:** {{ ALTERNATIVE_1_WHY_NOT }}

### Alternative 2: {{ ALTERNATIVE_2_NAME }}
**Pros:** {{ ALTERNATIVE_2_PROS }}  
**Cons:** {{ ALTERNATIVE_2_CONS }}  
**Why not chosen:** {{ ALTERNATIVE_2_WHY_NOT }}

---

## ⚠️ Risks & Mitigation

### Risk 1: {{ RISK_1_NAME }}
**Probability:** {{ RISK_1_PROBABILITY }}  
**Impact:** {{ RISK_1_IMPACT }}  
**Mitigation:** {{ RISK_1_MITIGATION }}

### Risk 2: {{ RISK_2_NAME }}
**Probability:** {{ RISK_2_PROBABILITY }}  
**Impact:** {{ RISK_2_IMPACT }}  
**Mitigation:** {{ RISK_2_MITIGATION }}

---

## 👥 Review & Approval

### Reviewers
- {{ REVIEWER_1 }} - {{ REVIEWER_1_ROLE }}
- {{ REVIEWER_2 }} - {{ REVIEWER_2_ROLE }}
- {{ REVIEWER_3 }} - {{ REVIEWER_3_ROLE }}

### Approved By
{{ #if APPROVED }}
- ✅ {{ APPROVER_1 }} - {{ APPROVAL_DATE_1 }}
- ✅ {{ APPROVER_2 }} - {{ APPROVAL_DATE_2 }}
{{ else }}
*Awaiting approval*
{{ /if }}

---

## 📚 References

- [{{ REFERENCE_1_TITLE }}]({{ REFERENCE_1_URL }})
- [{{ REFERENCE_2_TITLE }}]({{ REFERENCE_2_URL }})
- [{{ REFERENCE_3_TITLE }}]({{ REFERENCE_3_URL }})

---

## 📊 Progress Tracking

**Progress:** {{ PROGRESS_PERCENTAGE }}%  
**Last Activity:** {{ LAST_ACTIVITY }}

### Timeline
- **Proposed:** {{ PROPOSED_DATE }}
- **Started:** {{ STARTED_DATE }}
- **Expected Completion:** {{ EXPECTED_COMPLETION }}
- **Actual Completion:** {{ ACTUAL_COMPLETION }}

---

## 📝 Activity Log

### Recent Activities
- **{{ ACTIVITY_DATE_1 }}** - {{ ACTIVITY_1 }} (by {{ ACTIVITY_ACTOR_1 }})
- **{{ ACTIVITY_DATE_2 }}** - {{ ACTIVITY_2 }} (by {{ ACTIVITY_ACTOR_2 }})
- **{{ ACTIVITY_DATE_3 }}** - {{ ACTIVITY_3 }} (by {{ ACTIVITY_ACTOR_3 }})

---

## 🏷️ Tags & Labels

**Tags:** `{{ TAG_1 }}` `{{ TAG_2 }}` `{{ TAG_3 }}`  
**Priority:** {{ PRIORITY }}  
**Team:** {{ TEAM }}

---

**Generated by AGOY Agent v3.0 Change Management System**  
**Template:** Feature Change Proposal  
**Last Updated:** {{ UPDATED_AT }}
