# 📊 Data Analysis Report

**Generated:** {{timestamp}}  
**Scope:** {{scope}}  
**Database/API:** {{data_source_name}}  
**Agent:** AGOY Agent v2.3.0

---

## Executive Summary

{{summary}}

**Overall Data Quality Score:** {{score}}/10

---

## 🎯 Data Overview

### Data Sources
1. **{{source_1_name}}** - {{source_1_type}} - {{source_1_description}}
2. **{{source_2_name}}** - {{source_2_type}} - {{source_2_description}}
3. **{{source_3_name}}** - {{source_3_type}} - {{source_3_description}}

### Data Volume
- **Total Records:** {{total_records}}
- **Total Tables/Collections:** {{total_tables}}
- **Storage Size:** {{storage_size}}
- **Growth Rate:** {{growth_rate}}

---

## 🟢 Data Strengths

### 1. {{strength_1_title}}
{{strength_1_description}}

**Evidence:**
- {{strength_1_evidence_1}}
- {{strength_1_evidence_2}}

**Benefits:**
- {{strength_1_benefit_1}}
- {{strength_1_benefit_2}}

---

### 2. {{strength_2_title}}
{{strength_2_description}}

**Evidence:**
- {{strength_2_evidence_1}}
- {{strength_2_evidence_2}}

---

### 3. {{strength_3_title}}
{{strength_3_description}}

---

## 🟡 Data Quality Issues

### 1. {{issue_1_title}}
**Severity:** {{issue_1_severity}}  
**Affected Data:** {{issue_1_affected_data}}

**Current State:**
{{issue_1_current}}

**Problem:**
{{issue_1_problem}}

**Impact:**
- {{issue_1_impact_1}}
- {{issue_1_impact_2}}

**Recommended Fix:**
{{issue_1_solution}}

**Implementation:**
```sql
{{issue_1_sql_example}}
```

---

### 2. {{issue_2_title}}
**Severity:** {{issue_2_severity}}  
**Affected Data:** {{issue_2_affected_data}}

**Current State:**
{{issue_2_current}}

**Problem:**
{{issue_2_problem}}

**Recommended Fix:**
{{issue_2_solution}}

---

### 3. {{issue_3_title}}
**Severity:** {{issue_3_severity}}  
**Affected Data:** {{issue_3_affected_data}}

**Current State:**
{{issue_3_current}}

**Problem:**
{{issue_3_problem}}

**Recommended Fix:**
{{issue_3_solution}}

---

## 🔴 Critical Data Issues

### Issue 1: {{critical_1_title}}
**Severity:** {{critical_1_severity}}  
**Affected Tables:** {{critical_1_tables}}  
**Data Loss Risk:** {{critical_1_risk}}

**Problem:**
{{critical_1_problem}}

**Impact:**
- {{critical_1_impact_1}}
- {{critical_1_impact_2}}
- {{critical_1_impact_3}}

**Immediate Action Required:**
{{critical_1_action}}

**Solution Steps:**
1. {{critical_1_step_1}}
2. {{critical_1_step_2}}
3. {{critical_1_step_3}}

**SQL Example:**
```sql
{{critical_1_sql}}
```

---

### Issue 2: {{critical_2_title}}
**Severity:** {{critical_2_severity}}  
**Affected Tables:** {{critical_2_tables}}

**Problem:**
{{critical_2_problem}}

**Solution:**
{{critical_2_solution}}

---

## 📊 Data Metrics

### Table/Collection Analysis

| Table/Collection | Records | Size | Growth/Month | Indexes | Foreign Keys | Status |
|------------------|---------|------|--------------|---------|--------------|--------|
| {{table_1}} | {{records_1}} | {{size_1}} | {{growth_1}} | {{indexes_1}} | {{fk_1}} | {{status_1}} |
| {{table_2}} | {{records_2}} | {{size_2}} | {{growth_2}} | {{indexes_2}} | {{fk_2}} | {{status_2}} |
| {{table_3}} | {{records_3}} | {{size_3}} | {{growth_3}} | {{indexes_3}} | {{fk_3}} | {{status_3}} |

---

### Data Quality Metrics

| Metric | Current | Target | Status | Priority |
|--------|---------|--------|--------|----------|
| Completeness | {{metric_completeness}}% | 95% | {{status_completeness}} | {{priority_completeness}} |
| Accuracy | {{metric_accuracy}}% | 98% | {{status_accuracy}} | {{priority_accuracy}} |
| Consistency | {{metric_consistency}}% | 95% | {{status_consistency}} | {{priority_consistency}} |
| Uniqueness | {{metric_uniqueness}}% | 100% | {{status_uniqueness}} | {{priority_uniqueness}} |
| Validity | {{metric_validity}}% | 98% | {{status_validity}} | {{priority_validity}} |
| Timeliness | {{metric_timeliness}}% | 95% | {{status_timeliness}} | {{priority_timeliness}} |

---

### Normalization Assessment

| Table | 1NF | 2NF | 3NF | BCNF | Issues | Recommendation |
|-------|-----|-----|-----|------|--------|----------------|
| {{table_1}} | {{nf_1_1nf}} | {{nf_1_2nf}} | {{nf_1_3nf}} | {{nf_1_bcnf}} | {{nf_1_issues}} | {{nf_1_recommendation}} |
| {{table_2}} | {{nf_2_1nf}} | {{nf_2_2nf}} | {{nf_2_3nf}} | {{nf_2_bcnf}} | {{nf_2_issues}} | {{nf_2_recommendation}} |
| {{table_3}} | {{nf_3_1nf}} | {{nf_3_2nf}} | {{nf_3_3nf}} | {{nf_3_bcnf}} | {{nf_3_issues}} | {{nf_3_recommendation}} |

✅ = Compliant | ⚠️ = Partial | ❌ = Non-compliant

---

## 🔗 Relationship Analysis

### Entity Relationships

```
{{relationship_diagram}}
```

### Key Relationships

#### {{relationship_1_name}}
- **Type:** {{relationship_1_type}}
- **Tables:** {{relationship_1_tables}}
- **Cardinality:** {{relationship_1_cardinality}}
- **Integrity:** {{relationship_1_integrity}}
- **Issues:** {{relationship_1_issues}}

---

#### {{relationship_2_name}}
- **Type:** {{relationship_2_type}}
- **Tables:** {{relationship_2_tables}}
- **Cardinality:** {{relationship_2_cardinality}}
- **Integrity:** {{relationship_2_integrity}}
- **Issues:** {{relationship_2_issues}}

---

#### {{relationship_3_name}}
- **Type:** {{relationship_3_type}}
- **Tables:** {{relationship_3_tables}}
- **Cardinality:** {{relationship_3_cardinality}}
- **Integrity:** {{relationship_3_integrity}}
- **Issues:** {{relationship_3_issues}}

---

## 🔍 Data Patterns & Insights

### Pattern 1: {{pattern_1_title}}
**Observation:** {{pattern_1_observation}}  
**Frequency:** {{pattern_1_frequency}}  
**Implication:** {{pattern_1_implication}}

---

### Pattern 2: {{pattern_2_title}}
**Observation:** {{pattern_2_observation}}  
**Frequency:** {{pattern_2_frequency}}  
**Implication:** {{pattern_2_implication}}

---

### Anomalies Detected
1. {{anomaly_1}} - **Impact:** {{anomaly_1_impact}}
2. {{anomaly_2}} - **Impact:** {{anomaly_2_impact}}
3. {{anomaly_3}} - **Impact:** {{anomaly_3_impact}}

---

## 💡 Recommendations

### High Priority (Immediate Action)

#### 1. {{recommendation_high_1_title}}
**Issue:** {{recommendation_high_1_issue}}  
**Solution:** {{recommendation_high_1_solution}}  
**Effort:** {{recommendation_high_1_effort}}  
**Impact:** {{recommendation_high_1_impact}}

**Implementation:**
```sql
{{recommendation_high_1_sql}}
```

---

#### 2. {{recommendation_high_2_title}}
**Issue:** {{recommendation_high_2_issue}}  
**Solution:** {{recommendation_high_2_solution}}  
**Effort:** {{recommendation_high_2_effort}}  
**Impact:** {{recommendation_high_2_impact}}

---

### Medium Priority (Next Sprint)

#### 3. {{recommendation_medium_1_title}}
**Issue:** {{recommendation_medium_1_issue}}  
**Solution:** {{recommendation_medium_1_solution}}  
**Effort:** {{recommendation_medium_1_effort}}  
**Impact:** {{recommendation_medium_1_impact}}

---

#### 4. {{recommendation_medium_2_title}}
**Issue:** {{recommendation_medium_2_issue}}  
**Solution:** {{recommendation_medium_2_solution}}  
**Effort:** {{recommendation_medium_2_effort}}  
**Impact:** {{recommendation_medium_2_impact}}

---

### Low Priority (Future Iteration)

#### 5. {{recommendation_low_1_title}}
**Issue:** {{recommendation_low_1_issue}}  
**Solution:** {{recommendation_low_1_solution}}  
**Effort:** {{recommendation_low_1_effort}}  
**Impact:** {{recommendation_low_1_impact}}

---

## 📋 Action Plan

### Week 1-2: Critical Fixes
- [ ] {{action_week1_item1}}
- [ ] {{action_week1_item2}}
- [ ] {{action_week1_item3}}

**Success Criteria:** {{action_week1_criteria}}

---

### Week 3-4: Data Quality Enhancement
- [ ] {{action_week3_item1}}
- [ ] {{action_week3_item2}}
- [ ] {{action_week3_item3}}

**Success Criteria:** {{action_week3_criteria}}

---

### Month 2-3: Structure Optimization
- [ ] {{action_month2_item1}}
- [ ] {{action_month2_item2}}
- [ ] {{action_month2_item3}}

**Success Criteria:** {{action_month2_criteria}}

---

## 🛡️ Data Governance

### Current State
{{governance_current}}

### Recommendations

#### Access Control
{{governance_access}}

#### Backup & Recovery
- **Current Backup Frequency:** {{backup_frequency}}
- **Retention Period:** {{backup_retention}}
- **Recovery Time Objective (RTO):** {{backup_rto}}
- **Recovery Point Objective (RPO):** {{backup_rpo}}
- **Issues:** {{backup_issues}}
- **Recommendations:** {{backup_recommendations}}

#### Data Privacy & Compliance
{{governance_privacy}}

#### Audit Trail
{{governance_audit}}

---

## 📈 Performance Considerations

### Query Performance Issues

#### Slow Query 1: {{slow_query_1_name}}
**Execution Time:** {{slow_query_1_time}}  
**Frequency:** {{slow_query_1_frequency}}  
**Problem:** {{slow_query_1_problem}}

**Current Query:**
```sql
{{slow_query_1_current}}
```

**Optimized Query:**
```sql
{{slow_query_1_optimized}}
```

**Expected Improvement:** {{slow_query_1_improvement}}

---

#### Slow Query 2: {{slow_query_2_name}}
**Execution Time:** {{slow_query_2_time}}  
**Problem:** {{slow_query_2_problem}}  
**Solution:** {{slow_query_2_solution}}

---

### Index Recommendations

| Table | Column(s) | Type | Reason | Expected Speedup |
|-------|-----------|------|--------|------------------|
| {{index_1_table}} | {{index_1_columns}} | {{index_1_type}} | {{index_1_reason}} | {{index_1_speedup}} |
| {{index_2_table}} | {{index_2_columns}} | {{index_2_type}} | {{index_2_reason}} | {{index_2_speedup}} |
| {{index_3_table}} | {{index_3_columns}} | {{index_3_type}} | {{index_3_reason}} | {{index_3_speedup}} |

---

## 📎 Appendix

### A. Data Dictionary
{{appendix_dictionary}}

### B. Sample Queries Used for Analysis
{{appendix_queries}}

### C. Data Migration Scripts (if applicable)
{{appendix_migration}}

### D. References
- {{reference_1}}
- {{reference_2}}
- {{reference_3}}

---

**Report Generated By:** AGOY Agent v2.3.0  
**Analysis Duration:** {{analysis_duration}}  
**Tables/Collections Analyzed:** {{tables_analyzed}}  
**Records Scanned:** {{records_scanned}}
