# Data Specification: {{data_model_name}}

> **Version:** {{version|1.0.0}}  
> **Status:** {{status|draft}}  
> **Type:** Data Model Specification  
> **Last Updated:** {{current_date}}  
> **Authors:** {{authors|Development Team}}

---

## 📋 Executive Summary

### Purpose
{{data_purpose}}

### Scope
{{data_scope}}

### Key Entities
{#for entity in key_entities}
- {{entity}} - {{entity_description}}
{/for}

---

## 🎯 Requirements

### Data Requirements

#### REQ-DATA-001: {{requirement_1_title}}
**Priority:** {{requirement_1_priority|MUST_HAVE}}  
**Description:** {{requirement_1_description}}

**Rationale:** {{requirement_1_rationale}}

**Acceptance Criteria:**
- **Scenario:** {{requirement_1_scenario}}
- **Given:** {{requirement_1_given}}
- **When:** {{requirement_1_when}}
- **Then:** {{requirement_1_then}}

**Dependencies:** {{requirement_1_dependencies|None}}

---

## 🗄️ Data Models

### {{model_1_name}}

**Description:** {{model_1_description}}

**Entity Attributes:**

| Field Name | Type | Required | Constraints | Description |
|------------|------|----------|-------------|-------------|
{#for field in model_1_fields}
| {{field.name}} | {{field.type}} | {{field.required}} | {{field.constraints}} | {{field.description}} |
{/for}

**Example:**
```json
{
  {{model_1_example}}
}
```

**Validation Rules:**
{#for rule in model_1_validation_rules}
- {{rule}}
{/for}

**Indexes:**
{#for index in model_1_indexes}
- {{index.name}} on ({{index.fields}}) - {{index.type}}
{/for}

---

### {{model_2_name}}

**Description:** {{model_2_description}}

**Entity Attributes:**

| Field Name | Type | Required | Constraints | Description |
|------------|------|----------|-------------|-------------|
{#for field in model_2_fields}
| {{field.name}} | {{field.type}} | {{field.required}} | {{field.constraints}} | {{field.description}} |
{/for}

**Example:**
```json
{
  {{model_2_example}}
}
```

---

## 🔗 Relationships

### Entity Relationship Diagram

```mermaid
erDiagram
    {{entity_1}} ||--o{ {{entity_2}} : "{{relationship_1}}"
    {{entity_2}} ||--|| {{entity_3}} : "{{relationship_2}}"
    {{entity_3}} }o--|| {{entity_4}} : "{{relationship_3}}"
```

### Relationship Details

#### {{entity_1}} → {{entity_2}}
**Type:** {{relationship_1_type|One-to-Many}}  
**Cardinality:** {{relationship_1_cardinality|1:N}}  
**Foreign Key:** {{relationship_1_fk}}  
**Cascade Rules:** {{relationship_1_cascade|ON DELETE CASCADE}}

**Description:** {{relationship_1_description}}

---

## 📊 Database Schema

### Schema Overview
**Database Type:** {{db_type|PostgreSQL}}  
**Schema Name:** {{schema_name|public}}  
**Collation:** {{collation|utf8_general_ci}}

### Table: {{table_1_name}}

```sql
CREATE TABLE {{table_1_name}} (
    {{table_1_schema}}
);
```

**Indexes:**
```sql
{#for index in table_1_indexes}
CREATE {{index.type}} INDEX {{index.name}} ON {{table_1_name}} ({{index.columns}});
{/for}
```

**Constraints:**
```sql
{#for constraint in table_1_constraints}
ALTER TABLE {{table_1_name}} ADD CONSTRAINT {{constraint.name}} {{constraint.definition}};
{/for}
```

---

## 🔐 Data Security

### Access Control
**Authentication Required:** {{auth_required|Yes}}  
**Authorization Level:** {{auth_level}}

### Sensitive Data Fields
{#for field in sensitive_fields}
- `{{field.name}}` - {{field.security_measure}} (e.g., encrypted, hashed, masked)
{/for}

### Data Retention Policy
**Retention Period:** {{retention_period}}  
**Archival Strategy:** {{archival_strategy}}  
**Deletion Policy:** {{deletion_policy}}

### Compliance Requirements
{#for compliance in compliance_requirements}
- {{compliance.standard}} - {{compliance.description}}
{/for}

---

## 📈 Data Flow

### Data Ingestion Flow

```mermaid
flowchart LR
    A[{{source_1}}] --> B[{{ingestion_process}}]
    B --> C[{{validation_step}}]
    C --> D[{{transformation_step}}]
    D --> E[{{storage}}]
```

### Data Processing Pipeline
{#for stage in pipeline_stages}
1. **{{stage.name}}**
   - **Input:** {{stage.input}}
   - **Process:** {{stage.process}}
   - **Output:** {{stage.output}}
   - **Error Handling:** {{stage.error_handling}}
{/for}

---

## 🔄 Migration Strategy

### Version Migration

#### From Version {{from_version}} to {{to_version}}

**Breaking Changes:**
{#for change in breaking_changes}
- {{change}}
{/for}

**Migration Script:**
```sql
-- Migration from v{{from_version}} to v{{to_version}}
{{migration_script}}
```

**Rollback Script:**
```sql
-- Rollback from v{{to_version}} to v{{from_version}}
{{rollback_script}}
```

**Data Transformation:**
{#for transform in data_transformations}
- {{transform}}
{/for}

---

## 🧪 Data Validation

### Validation Rules

#### {{validation_group_1}}
{#for rule in validation_rules_1}
- **Rule:** {{rule.name}}
- **Condition:** {{rule.condition}}
- **Error Message:** {{rule.error_message}}
{/for}

### Data Quality Checks
{#for check in quality_checks}
- **Check:** {{check.name}}
- **Frequency:** {{check.frequency}}
- **Threshold:** {{check.threshold}}
- **Action:** {{check.action}}
{/for}

---

## 📊 Performance Considerations

### Indexing Strategy
{#for index_strategy in indexing_strategies}
- **Table:** {{index_strategy.table}}
- **Index Type:** {{index_strategy.type}}
- **Rationale:** {{index_strategy.rationale}}
- **Performance Impact:** {{index_strategy.impact}}
{/for}

### Query Optimization
**Expected Query Patterns:**
{#for pattern in query_patterns}
- {{pattern.description}} - {{pattern.optimization}}
{/for}

### Scalability Considerations
**Expected Data Volume:** {{expected_volume}}  
**Growth Rate:** {{growth_rate}}  
**Partitioning Strategy:** {{partitioning_strategy}}  
**Sharding Approach:** {{sharding_approach}}

---

## 🔍 Data Integrity

### Integrity Constraints

#### Primary Keys
{#for pk in primary_keys}
- {{pk.table}}.{{pk.column}} - {{pk.description}}
{/for}

#### Foreign Keys
{#for fk in foreign_keys}
- {{fk.table}}.{{fk.column}} → {{fk.referenced_table}}.{{fk.referenced_column}}
{/for}

#### Unique Constraints
{#for unique in unique_constraints}
- {{unique.table}} ({{unique.columns}}) - {{unique.description}}
{/for}

#### Check Constraints
{#for check in check_constraints}
- {{check.table}}: {{check.condition}} - {{check.description}}
{/for}

---

## 📝 Data Dictionary

### Field Definitions

#### {{entity_name}}

| Field | Type | Length | Nullable | Default | Description |
|-------|------|--------|----------|---------|-------------|
{#for field in data_dictionary_fields}
| {{field.name}} | {{field.type}} | {{field.length}} | {{field.nullable}} | {{field.default}} | {{field.description}} |
{/for}

### Enumeration Values

#### {{enum_1_name}}
{#for value in enum_1_values}
- `{{value.code}}` - {{value.description}}
{/for}

---

## 🧰 Implementation Notes

### Technology Stack
**Database:** {{database_technology}}  
**ORM/Framework:** {{orm_framework}}  
**Migration Tool:** {{migration_tool}}  
**Version Control:** {{version_control}}

### Code Generation
**Entity Classes:** {{entity_classes_location}}  
**Repository Interfaces:** {{repository_location}}  
**DTO/Models:** {{dto_location}}

### Testing Strategy
**Unit Tests:** {{unit_test_approach}}  
**Integration Tests:** {{integration_test_approach}}  
**Data Seeding:** {{data_seeding_strategy}}

---

## 📚 Related Specifications

{#for related_spec in related_specs}
- [{{related_spec.title}}]({{related_spec.path}}) - {{related_spec.relationship}}
{/for}

---

## 🔄 Change History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
{#for change in change_history}
| {{change.version}} | {{change.date}} | {{change.author}} | {{change.description}} |
{/for}

---

## ✅ Review & Approval

**Reviewers:**
{#for reviewer in reviewers}
- {{reviewer.name}} ({{reviewer.role}}) - {{reviewer.status}}
{/for}

**Approval Status:** {{approval_status}}  
**Approval Date:** {{approval_date}}

---

**Generated by AGOY Agent v{{agoy_version}}**  
**Template:** Data Specification v1.0  
**Template Type:** SpecificationType.DATA