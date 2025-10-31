# Architecture Specification: {{system_name}}

> **Version:** {{version|1.0.0}}  
> **Status:** {{status|draft}}  
> **Type:** Architecture Specification  
> **Last Updated:** {{current_date}}  
> **Architects:** {{architects|Architecture Team}}

---

## 📋 Executive Summary

### System Overview
{{system_overview}}

### Architectural Significance
{{architectural_significance}}

### Key Stakeholders
{#for stakeholder in stakeholders}
- {{stakeholder.name}} ({{stakeholder.role}}) - {{stakeholder.concerns}}
{/for}

---

## 🎯 Architecture Requirements

### Functional Requirements

#### REQ-ARCH-001: {{requirement_1_title}}
**Priority:** {{requirement_1_priority|MUST_HAVE}}  
**Description:** {{requirement_1_description}}

**Rationale:** {{requirement_1_rationale}}

**Acceptance Criteria:**
- **Scenario:** {{requirement_1_scenario}}
- **Given:** {{requirement_1_given}}
- **When:** {{requirement_1_when}}
- **Then:** {{requirement_1_then}}

**Dependencies:** {{requirement_1_dependencies|None}}

### Non-Functional Requirements

#### Performance
**Response Time:** {{performance_response_time}}  
**Throughput:** {{performance_throughput}}  
**Concurrent Users:** {{performance_concurrent_users}}

#### Scalability
**Horizontal Scaling:** {{scalability_horizontal}}  
**Vertical Scaling:** {{scalability_vertical}}  
**Auto-scaling Strategy:** {{scalability_autoscaling}}

#### Availability
**Uptime Target:** {{availability_uptime|99.9%}}  
**Recovery Time Objective (RTO):** {{availability_rto}}  
**Recovery Point Objective (RPO):** {{availability_rpo}}

#### Security
**Authentication:** {{security_authentication}}  
**Authorization:** {{security_authorization}}  
**Data Encryption:** {{security_encryption}}  
**Compliance:** {{security_compliance}}

---

## 🏗️ Architectural Overview

### System Context

```mermaid
C4Context
    title System Context Diagram - {{system_name}}
    
    Person(user, "{{user_type}}", "{{user_description}}")
    System(system, "{{system_name}}", "{{system_description}}")
    System_Ext(external1, "{{external_system_1}}", "{{external_1_description}}")
    System_Ext(external2, "{{external_system_2}}", "{{external_2_description}}")
    
    Rel(user, system, "{{user_interaction}}")
    Rel(system, external1, "{{external_1_interaction}}")
    Rel(system, external2, "{{external_2_interaction}}")
```

### Architectural Style
**Primary Style:** {{architectural_style|Microservices}}  
**Secondary Patterns:** {{secondary_patterns}}

**Rationale:** {{architectural_style_rationale}}

### Design Principles
{#for principle in design_principles}
1. **{{principle.name}}**
   - **Description:** {{principle.description}}
   - **Rationale:** {{principle.rationale}}
   - **Implications:** {{principle.implications}}
{/for}

---

## 🧩 Component Architecture

### Container Diagram

```mermaid
C4Container
    title Container Diagram - {{system_name}}
    
    Person(user, "{{user_type}}")
    
    Container(web, "{{web_container}}", "{{web_tech}}", "{{web_description}}")
    Container(api, "{{api_container}}", "{{api_tech}}", "{{api_description}}")
    Container(worker, "{{worker_container}}", "{{worker_tech}}", "{{worker_description}}")
    
    ContainerDb(db, "{{database_container}}", "{{db_tech}}", "{{db_description}}")
    ContainerDb(cache, "{{cache_container}}", "{{cache_tech}}", "{{cache_description}}")
    
    Rel(user, web, "{{user_web_interaction}}")
    Rel(web, api, "{{web_api_interaction}}")
    Rel(api, db, "{{api_db_interaction}}")
    Rel(api, cache, "{{api_cache_interaction}}")
    Rel(worker, db, "{{worker_db_interaction}}")
```

### Core Components

#### {{component_1_name}}

**Responsibility:** {{component_1_responsibility}}

**Technology Stack:**
- **Language/Framework:** {{component_1_language}}
- **Runtime:** {{component_1_runtime}}
- **Dependencies:** {{component_1_dependencies}}

**Interfaces:**
{#for interface in component_1_interfaces}
- **{{interface.type}}:** {{interface.endpoint}} - {{interface.description}}
{/for}

**Key Classes/Modules:**
{#for module in component_1_modules}
- `{{module.name}}` - {{module.responsibility}}
{/for}

**Configuration:**
```yaml
{{component_1_config}}
```

---

#### {{component_2_name}}

**Responsibility:** {{component_2_responsibility}}

**Technology Stack:**
- **Language/Framework:** {{component_2_language}}
- **Runtime:** {{component_2_runtime}}
- **Dependencies:** {{component_2_dependencies}}

**Interfaces:**
{#for interface in component_2_interfaces}
- **{{interface.type}}:** {{interface.endpoint}} - {{interface.description}}
{/for}

---

## 🔄 Data Flow Architecture

### High-Level Data Flow

```mermaid
flowchart TD
    A[{{data_source_1}}] --> B[{{ingestion_layer}}]
    C[{{data_source_2}}] --> B
    B --> D{{{routing_logic}}}
    D -->|{{flow_1}}| E[{{processing_1}}]
    D -->|{{flow_2}}| F[{{processing_2}}]
    E --> G[{{storage_layer}}]
    F --> G
    G --> H[{{presentation_layer}}]
```

### Data Flow Scenarios

#### Scenario 1: {{data_flow_scenario_1}}

**Flow Steps:**
{#for step in data_flow_1_steps}
1. **{{step.name}}**
   - **Input:** {{step.input}}
   - **Process:** {{step.process}}
   - **Output:** {{step.output}}
   - **Error Handling:** {{step.error_handling}}
{/for}

**Data Transformations:**
{#for transform in data_flow_1_transforms}
- {{transform.stage}}: {{transform.description}}
{/for}

---

## 💾 Data Architecture

### Data Storage Strategy

#### Primary Data Store
**Technology:** {{primary_datastore_tech}}  
**Type:** {{primary_datastore_type|Relational}}  
**Rationale:** {{primary_datastore_rationale}}

**Schema Design:**
- **Normalization Level:** {{schema_normalization}}
- **Partitioning:** {{schema_partitioning}}
- **Replication:** {{schema_replication}}

#### Cache Layer
**Technology:** {{cache_tech}}  
**Strategy:** {{cache_strategy}}  
**TTL Policy:** {{cache_ttl}}

#### Message Queue
**Technology:** {{message_queue_tech}}  
**Pattern:** {{message_queue_pattern}}  
**Durability:** {{message_queue_durability}}

### Data Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Created
    Created --> Active
    Active --> Updated
    Updated --> Active
    Active --> Archived
    Archived --> Deleted
    Deleted --> [*]
```

**Lifecycle Policies:**
{#for policy in data_lifecycle_policies}
- **{{policy.state}}:** {{policy.description}} (Duration: {{policy.duration}})
{/for}

---

## 🔐 Security Architecture

### Security Layers

```mermaid
flowchart TD
    A[{{security_layer_1}}] --> B[{{security_layer_2}}]
    B --> C[{{security_layer_3}}]
    C --> D[{{security_layer_4}}]
```

### Authentication & Authorization

**Authentication Method:** {{auth_method}}  
**Token Type:** {{token_type}}  
**Token Expiry:** {{token_expiry}}

**Authorization Model:** {{authz_model|RBAC}}

**Roles & Permissions:**
{#for role in roles}
- **{{role.name}}**
  - Permissions: {{role.permissions}}
  - Access Level: {{role.access_level}}
{/for}

### Security Controls

#### Network Security
- **Firewall Rules:** {{firewall_rules}}
- **VPC Configuration:** {{vpc_config}}
- **Network Segmentation:** {{network_segmentation}}

#### Application Security
- **Input Validation:** {{input_validation}}
- **Output Encoding:** {{output_encoding}}
- **CSRF Protection:** {{csrf_protection}}
- **SQL Injection Prevention:** {{sql_injection_prevention}}

#### Data Security
- **Encryption at Rest:** {{encryption_at_rest}}
- **Encryption in Transit:** {{encryption_in_transit}}
- **Key Management:** {{key_management}}
- **PII Handling:** {{pii_handling}}

---

## 🚀 Deployment Architecture

### Deployment Diagram

```mermaid
flowchart LR
    subgraph "{{environment_1}}"
        A[{{env_1_component_1}}]
        B[{{env_1_component_2}}]
    end
    
    subgraph "{{environment_2}}"
        C[{{env_2_component_1}}]
        D[{{env_2_component_2}}]
    end
    
    E[{{load_balancer}}] --> A
    E --> C
```

### Infrastructure

**Cloud Provider:** {{cloud_provider}}  
**Region:** {{cloud_region}}  
**Multi-Region:** {{multi_region|No}}

**Infrastructure as Code:** {{iac_tool}}

**Compute Resources:**
{#for resource in compute_resources}
- **{{resource.name}}**
  - Type: {{resource.type}}
  - Size: {{resource.size}}
  - Scaling: {{resource.scaling}}
{/for}

### Deployment Strategy

**Strategy Type:** {{deployment_strategy|Blue-Green}}

**Deployment Steps:**
{#for step in deployment_steps}
1. {{step.description}}
{/for}

**Rollback Procedure:**
{#for step in rollback_steps}
1. {{step.description}}
{/for}

---

## 📊 Monitoring & Observability

### Monitoring Strategy

#### Metrics Collection
**Tool:** {{metrics_tool}}  
**Collection Interval:** {{metrics_interval}}

**Key Metrics:**
{#for metric in key_metrics}
- **{{metric.name}}**
  - Type: {{metric.type}}
  - Threshold: {{metric.threshold}}
  - Alert: {{metric.alert}}
{/for}

#### Logging Architecture

```mermaid
flowchart LR
    A[{{app_component_1}}] --> B[{{log_aggregator}}]
    C[{{app_component_2}}] --> B
    D[{{app_component_3}}] --> B
    B --> E[{{log_storage}}]
    E --> F[{{log_analysis}}]
```

**Log Levels:** {{log_levels}}  
**Log Retention:** {{log_retention}}  
**Log Format:** {{log_format}}

#### Distributed Tracing
**Tool:** {{tracing_tool}}  
**Sampling Rate:** {{tracing_sampling_rate}}  
**Trace Context:** {{trace_context_propagation}}

### Alerting

**Alert Channels:**
{#for channel in alert_channels}
- {{channel.type}}: {{channel.destination}}
{/for}

**Alert Rules:**
{#for rule in alert_rules}
- **{{rule.name}}**
  - Condition: {{rule.condition}}
  - Severity: {{rule.severity}}
  - Action: {{rule.action}}
{/for}

---

## 🔧 Integration Architecture

### External Integrations

#### {{integration_1_name}}

**Type:** {{integration_1_type}}  
**Protocol:** {{integration_1_protocol}}  
**Endpoint:** {{integration_1_endpoint}}

**Authentication:** {{integration_1_auth}}  
**Rate Limiting:** {{integration_1_rate_limit}}

**Data Exchange:**
- **Direction:** {{integration_1_direction}}
- **Format:** {{integration_1_format}}
- **Frequency:** {{integration_1_frequency}}

**Error Handling:**
{#for error_scenario in integration_1_errors}
- {{error_scenario.type}}: {{error_scenario.handling}}
{/for}

### Integration Patterns

{#for pattern in integration_patterns}
- **{{pattern.name}}**
  - Use Case: {{pattern.use_case}}
  - Implementation: {{pattern.implementation}}
{/for}

---

## 🛠️ Technology Stack

### Programming Languages
{#for language in programming_languages}
- **{{language.name}}** ({{language.version}}) - {{language.use_case}}
{/for}

### Frameworks & Libraries
{#for framework in frameworks}
- **{{framework.name}}** ({{framework.version}}) - {{framework.purpose}}
{/for}

### Infrastructure & Tools
{#for tool in infrastructure_tools}
- **{{tool.category}}:** {{tool.name}} - {{tool.purpose}}
{/for}

### Third-Party Services
{#for service in third_party_services}
- **{{service.name}}** - {{service.purpose}} ({{service.pricing_model}})
{/for}

---

## 📋 Design Decisions

### ADR-001: {{adr_1_title}}

**Status:** {{adr_1_status|Accepted}}  
**Date:** {{adr_1_date}}  
**Deciders:** {{adr_1_deciders}}

**Context:**
{{adr_1_context}}

**Decision:**
{{adr_1_decision}}

**Consequences:**
{#for consequence in adr_1_consequences}
- {{consequence.type}}: {{consequence.description}}
{/for}

**Alternatives Considered:**
{#for alternative in adr_1_alternatives}
- **{{alternative.option}}**
  - Pros: {{alternative.pros}}
  - Cons: {{alternative.cons}}
  - Reason for rejection: {{alternative.rejection_reason}}
{/for}

---

## 🎯 Quality Attributes

### Performance

**Target Metrics:**
- Response Time (p95): {{performance_p95}}
- Response Time (p99): {{performance_p99}}
- Throughput: {{performance_throughput}}

**Load Testing Results:**
{#for result in load_test_results}
- {{result.scenario}}: {{result.result}}
{/for}

### Scalability

**Vertical Scaling Limits:** {{vertical_scaling_limits}}  
**Horizontal Scaling Strategy:** {{horizontal_scaling_strategy}}

**Scaling Triggers:**
{#for trigger in scaling_triggers}
- {{trigger.metric}}: {{trigger.threshold}} → {{trigger.action}}
{/for}

### Reliability

**MTBF:** {{mtbf|Mean Time Between Failures}}  
**MTTR:** {{mttr|Mean Time To Recovery}}

**Failure Modes:**
{#for failure in failure_modes}
- **{{failure.component}}**
  - Failure: {{failure.description}}
  - Impact: {{failure.impact}}
  - Mitigation: {{failure.mitigation}}
{/for}

### Maintainability

**Code Organization:** {{code_organization}}  
**Documentation Standards:** {{documentation_standards}}  
**Testing Standards:** {{testing_standards}}

---

## 🔄 Migration & Evolution

### Migration Strategy

**From:** {{migration_from}}  
**To:** {{migration_to}}

**Migration Phases:**
{#for phase in migration_phases}
1. **{{phase.name}}** ({{phase.duration}})
   - Tasks: {{phase.tasks}}
   - Risks: {{phase.risks}}
   - Success Criteria: {{phase.success_criteria}}
{/for}

### Evolution Roadmap

**Planned Enhancements:**
{#for enhancement in planned_enhancements}
- **{{enhancement.name}}** ({{enhancement.timeline}})
  - Description: {{enhancement.description}}
  - Business Value: {{enhancement.value}}
  - Effort: {{enhancement.effort}}
{/for}

**Technical Debt:**
{#for debt in technical_debt}
- **{{debt.area}}**
  - Issue: {{debt.issue}}
  - Impact: {{debt.impact}}
  - Resolution Plan: {{debt.resolution}}
{/for}

---

## 📚 Related Specifications

{#for related_spec in related_specs}
- [{{related_spec.title}}]({{related_spec.path}}) - {{related_spec.relationship}}
{/for}

---

## 🔄 Change History

| Version | Date | Architect | Changes |
|---------|------|-----------|---------|
{#for change in change_history}
| {{change.version}} | {{change.date}} | {{change.architect}} | {{change.description}} |
{/for}

---

## ✅ Review & Approval

**Architecture Review Board:**
{#for reviewer in reviewers}
- {{reviewer.name}} ({{reviewer.role}}) - {{reviewer.status}}
{/for}

**Approval Status:** {{approval_status}}  
**Approval Date:** {{approval_date}}

---

**Generated by AGOY Agent v{{agoy_version}}**  
**Template:** Architecture Specification v1.0  
**Template Type:** SpecificationType.ARCHITECTURE