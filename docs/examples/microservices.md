# 🏗️ Microservices Architecture Example

> **Project Type**: Distributed microservices system
> 
> **Use Case**: E-commerce platform with multiple services coordinated through AGOY Agent
> 
> **Complexity**: Advanced
> 
> **Learning Focus**: Multi-service constitutions, distributed changes, service coordination

---

## 📋 Table of Contents

1. [Project Overview](#project-overview)
2. [Architecture](#architecture)
3. [Constitution Structure](#constitution-structure)
4. [Service Constitutions](#service-constitutions)
5. [Cross-Service Changes](#cross-service-changes)
6. [Coordination Patterns](#coordination-patterns)
7. [Lessons Learned](#lessons-learned)

---

## 🎯 Project Overview

**E-Commerce Platform "ShopMaster"**

A distributed e-commerce system with multiple independent services, each with its own constitution, coordinated through a platform-level constitutional framework.

### Services

1. **User Service** (TypeScript/Node.js)
   - Authentication & authorization
   - User profile management
   - Session handling

2. **Product Service** (Python/FastAPI)
   - Product catalog
   - Inventory management
   - Search functionality

3. **Order Service** (Go)
   - Order processing
   - Payment coordination
   - Order history

4. **Notification Service** (Node.js)
   - Email notifications
   - SMS alerts
   - Push notifications

### Challenge

How to maintain:
- **Service autonomy**: Each service can evolve independently
- **Platform consistency**: Common standards across services
- **Coordinated changes**: Breaking changes handled gracefully
- **Governance**: Constitutional compliance at service and platform level

---

## 🏛️ Architecture

### System Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    Platform Constitution                     │
│  (Cross-service principles, API standards, security)        │
└───────────────────────────┬─────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
        ▼                   ▼                   ▼
┌──────────────┐    ┌──────────────┐    ┌──────────────┐
│ User Service │    │Product Svc   │    │ Order Svc    │
│ Constitution │    │Constitution  │    │Constitution  │
├──────────────┤    ├──────────────┤    ├──────────────┤
│ - API design │    │ - Caching    │    │ - Idempotency│
│ - Security   │    │ - Search     │    │ - Payments   │
└──────────────┘    └──────────────┘    └──────────────┘
        │                   │                   │
        └───────────────────┴───────────────────┘
                            │
                ┌───────────┴───────────┐
                │   API Gateway         │
                │   (Enforces platform  │
                │    constitution)      │
                └───────────────────────┘
```

### Directory Structure

```
shopmaster/
├── platform/
│   ├── constitution.yaml          # Platform-level constitution
│   └── changes/
│       └── CHG-2024-001.yaml      # Platform-level changes
│
├── services/
│   ├── user-service/
│   │   ├── constitution.yaml      # Service-specific constitution
│   │   ├── changes/
│   │   │   └── CHG-USER-001.yaml
│   │   └── src/
│   │
│   ├── product-service/
│   │   ├── constitution.yaml
│   │   ├── changes/
│   │   └── src/
│   │
│   ├── order-service/
│   │   ├── constitution.yaml
│   │   ├── changes/
│   │   └── src/
│   │
│   └── notification-service/
│       ├── constitution.yaml
│       ├── changes/
│       └── src/
│
└── docs/
    └── cross-service-changes.md   # Coordination documentation
```

---

## 📜 Constitution Structure

### Platform Constitution

**File**: `platform/constitution.yaml`

```yaml
version: "1.0"
name: "ShopMaster Platform Constitution"
description: "Cross-service principles for the ShopMaster e-commerce platform"

metadata:
  owner: "Platform Architecture Team"
  scope: "all-services"
  effective_date: "2024-01-01"

principles:
  # Principle 1: API Consistency
  - id: "api-rest-standard"
    name: "RESTful API Standard"
    description: "All services must expose RESTful APIs following platform conventions"
    
    rules:
      - id: "api-versioning"
        description: "All APIs must be versioned using URL path (e.g., /v1/users)"
        severity: "error"
        validation:
          type: "pattern"
          pattern: "^/v\\d+/"
      
      - id: "api-response-format"
        description: "All APIs must return consistent JSON response format"
        severity: "error"
        validation:
          type: "schema"
          schema: |
            {
              "data": { ... },
              "meta": {
                "request_id": "uuid",
                "timestamp": "iso8601"
              },
              "errors": [ ... ] // if applicable
            }
      
      - id: "api-http-codes"
        description: "Use standard HTTP status codes"
        severity: "error"
        validation:
          type: "enumeration"
          allowed: [200, 201, 204, 400, 401, 403, 404, 409, 500, 503]
  
  # Principle 2: Authentication & Authorization
  - id: "security-auth"
    name: "Unified Authentication"
    description: "All services must use JWT tokens issued by User Service"
    
    rules:
      - id: "jwt-validation"
        description: "All endpoints (except health checks) must validate JWT"
        severity: "error"
      
      - id: "role-based-access"
        description: "Use role-based access control (RBAC)"
        severity: "error"
        validation:
          type: "code"
          check: "rbac_middleware_present"
  
  # Principle 3: Observability
  - id: "observability"
    name: "Observability Standard"
    description: "All services must provide consistent observability"
    
    rules:
      - id: "structured-logging"
        description: "Use structured JSON logging"
        severity: "warning"
        validation:
          type: "code"
          check: "json_logger_configured"
      
      - id: "distributed-tracing"
        description: "Propagate trace IDs across service boundaries"
        severity: "error"
        validation:
          type: "code"
          check: "trace_id_propagation"
      
      - id: "health-endpoint"
        description: "Expose /health and /ready endpoints"
        severity: "error"
        validation:
          type: "endpoint"
          endpoints: ["/health", "/ready"]
  
  # Principle 4: Data Consistency
  - id: "data-consistency"
    name: "Eventual Consistency Pattern"
    description: "Services must handle eventual consistency through events"
    
    rules:
      - id: "event-publishing"
        description: "Publish events for state changes affecting other services"
        severity: "error"
      
      - id: "idempotency"
        description: "All state-changing operations must be idempotent"
        severity: "error"
        validation:
          type: "code"
          check: "idempotency_key_handling"

workflow:
  phases:
    - name: "proposal"
      gates:
        - type: "constitutional_compliance"
          enabled: true
          strict: true
    
    - name: "review"
      approval_required: true
      approvers:
        min_count: 2
        roles: ["platform_architect", "security_lead"]
    
    - name: "implement"
      gates:
        - type: "cross_service_impact_analysis"
          enabled: true
        - type: "integration_test"
          enabled: true
    
    - name: "deploy"
      approval_required: true
      approvers:
        min_count: 3
        roles: ["platform_architect", "devops_lead", "service_owner"]
```

---

## 🔧 Service Constitutions

### User Service Constitution

**File**: `services/user-service/constitution.yaml`

```yaml
version: "1.0"
name: "User Service Constitution"
description: "Governance for the User Service"

metadata:
  owner: "User Service Team"
  scope: "user-service"
  inherits_from: "platform/constitution.yaml"  # Inherits platform principles

principles:
  # Principle 1: Authentication Security
  - id: "auth-security"
    name: "Authentication Security"
    description: "All authentication operations must meet security standards"
    
    rules:
      - id: "password-hashing"
        description: "Passwords must be hashed using bcrypt (cost >= 12)"
        severity: "error"
        validation:
          type: "code"
          check: "bcrypt_cost_factor >= 12"
      
      - id: "jwt-expiry"
        description: "JWT tokens must expire within 1 hour"
        severity: "error"
        validation:
          type: "config"
          check: "jwt.expiry <= 3600"
      
      - id: "refresh-token"
        description: "Refresh tokens must be rotated on use"
        severity: "error"
  
  # Principle 2: User Data Privacy
  - id: "data-privacy"
    name: "User Data Privacy"
    description: "User data must be protected and auditable"
    
    rules:
      - id: "pii-encryption"
        description: "PII must be encrypted at rest"
        severity: "error"
        validation:
          type: "database"
          check: "encrypted_columns: [email, phone, address]"
      
      - id: "audit-logging"
        description: "All user data access must be logged"
        severity: "error"

workflow:
  phases:
    - name: "review"
      gates:
        - type: "constitutional_compliance"
          enabled: true
        - type: "security_scan"
          enabled: true
          focus: "authentication"
    
    - name: "implement"
      gates:
        - type: "testing"
          enabled: true
          threshold: 90  # Higher threshold for security-critical service
        - type: "security_test"
          enabled: true
```

### Product Service Constitution

**File**: `services/product-service/constitution.yaml`

```yaml
version: "1.0"
name: "Product Service Constitution"
description: "Governance for the Product Service"

metadata:
  owner: "Product Service Team"
  scope: "product-service"
  inherits_from: "platform/constitution.yaml"

principles:
  # Principle 1: Caching Strategy
  - id: "caching"
    name: "Caching Strategy"
    description: "Product data must be cached for performance"
    
    rules:
      - id: "cache-ttl"
        description: "Product data cached with 5-minute TTL"
        severity: "warning"
        validation:
          type: "config"
          check: "cache.ttl == 300"
      
      - id: "cache-invalidation"
        description: "Cache must be invalidated on product updates"
        severity: "error"
  
  # Principle 2: Search Performance
  - id: "search-performance"
    name: "Search Performance"
    description: "Product search must meet performance SLAs"
    
    rules:
      - id: "search-latency"
        description: "Search queries must complete in < 200ms (p95)"
        severity: "error"
        validation:
          type: "performance"
          metric: "search_latency_p95 < 200ms"

workflow:
  phases:
    - name: "implement"
      gates:
        - type: "testing"
          enabled: true
          threshold: 85
        - type: "performance_test"
          enabled: true
          metrics: ["search_latency", "cache_hit_rate"]
```

---

## 🔄 Cross-Service Changes

### Example: Add User Preferences

**Scenario**: Add user preferences feature that spans User Service and Product Service.

**Platform-Level Change**: `platform/changes/CHG-2024-010.yaml`

```yaml
id: "CHG-2024-010"
title: "Add User Preferences Feature"
type: "cross-service"
status: "proposed"

metadata:
  author: "Product Team"
  created: "2024-02-15"
  affected_services: ["user-service", "product-service"]

description: |
  Allow users to set product preferences (e.g., preferred categories, price ranges)
  that will influence product recommendations and search results.

constitutional_alignment:
  platform:
    - principle: "api-rest-standard"
      compliance: "full"
      notes: "New endpoints follow RESTful conventions"
    
    - principle: "security-auth"
      compliance: "full"
      notes: "Preferences are user-specific, require JWT"
    
    - principle: "data-consistency"
      compliance: "full"
      notes: "Events published for preference changes"

changes:
  - service: "user-service"
    change_id: "CHG-USER-015"
    description: "Add user preferences storage and API"
    
  - service: "product-service"
    change_id: "CHG-PRODUCT-023"
    description: "Consume user preference events and adjust search"

dependencies:
  - from: "CHG-PRODUCT-023"
    to: "CHG-USER-015"
    type: "depends_on"
    reason: "Product Service needs User Service to publish preference events"

coordination:
  deployment_order:
    - service: "user-service"
      reason: "Must publish events before Product Service consumes them"
    
    - service: "product-service"
      reason: "Can handle missing events gracefully (no preferences = default behavior)"

testing:
  integration_tests:
    - name: "user_preferences_end_to_end"
      description: "Set preferences in User Service, verify search results in Product Service"
      services: ["user-service", "product-service"]
```

**User Service Change**: `services/user-service/changes/CHG-USER-015.yaml`

```yaml
id: "CHG-USER-015"
title: "Add User Preferences API"
type: "feature"
status: "implementing"
parent_change: "CHG-2024-010"

specification:
  api:
    endpoints:
      - method: "POST"
        path: "/v1/users/{userId}/preferences"
        request_body:
          type: "object"
          properties:
            categories: ["string"]
            price_range: { min: "number", max: "number" }
        response:
          status: 201
          body: { preference_id: "uuid", ... }
      
      - method: "GET"
        path: "/v1/users/{userId}/preferences"
        response:
          status: 200
          body: { categories: ["string"], price_range: {...} }
  
  events:
    - name: "user.preferences.updated"
      schema:
        user_id: "uuid"
        preferences: { categories: ["string"], price_range: {...} }
        updated_at: "iso8601"

constitutional_alignment:
  - principle: "auth-security"
    compliance: "full"
    notes: "Endpoints require JWT, user can only modify own preferences"
  
  - principle: "data-privacy"
    compliance: "full"
    notes: "Preferences are user-specific data, audit logged"

implementation:
  files:
    - src/routes/preferences.ts (new)
    - src/services/preferencesService.ts (new)
    - src/models/UserPreferences.ts (new)
    - src/events/preferencesPublisher.ts (new)
  
  tests:
    - tests/unit/preferencesService.test.ts
    - tests/integration/preferencesAPI.test.ts
    - tests/events/preferencesPublisher.test.ts
```

**Product Service Change**: `services/product-service/changes/CHG-PRODUCT-023.yaml`

```yaml
id: "CHG-PRODUCT-023"
title: "Personalize Search with User Preferences"
type: "feature"
status: "implementing"
parent_change: "CHG-2024-010"

specification:
  consumer:
    event: "user.preferences.updated"
    handler: "update_user_preference_cache"
  
  search_modification:
    - boost_preferred_categories: true
    - filter_by_price_range: true

constitutional_alignment:
  - principle: "caching"
    compliance: "full"
    notes: "User preferences cached with 5-minute TTL"
  
  - principle: "search-performance"
    compliance: "full"
    notes: "Performance tests confirm < 200ms p95 latency with personalization"

implementation:
  files:
    - src/events/preferenceConsumer.py (new)
    - src/services/searchService.py (modified)
    - src/cache/preferenceCache.py (new)
  
  tests:
    - tests/unit/searchService.test.py
    - tests/integration/personalized_search.test.py
    - tests/performance/search_with_preferences.test.py
```

---

## 🤝 Coordination Patterns

### Pattern 1: Event-Driven Coordination

**Use Case**: Service A makes a change that Service B needs to react to.

**Implementation**:

```yaml
# Service A publishes event
service_a:
  change: "Add feature X"
  events:
    publish:
      - name: "feature.x.created"
        schema: { ... }

# Service B subscribes to event
service_b:
  change: "React to feature X"
  events:
    subscribe:
      - name: "feature.x.created"
        handler: "handleFeatureX"
  
  coordination:
    deployment_strategy: "service_a_first"
    graceful_handling: "ignore_unknown_events"
```

**Benefits**:
- ✅ Loose coupling
- ✅ Asynchronous coordination
- ✅ Resilient to temporary unavailability

### Pattern 2: API Contract Coordination

**Use Case**: Service A changes API that Service B consumes.

**Implementation**:

```yaml
# Service A: Breaking API change
service_a:
  change: "Change user API response format"
  
  # Versioned API approach
  api:
    v1: "existing_format (deprecated)"
    v2: "new_format"
  
  deprecation:
    version: "v1"
    sunset_date: "2024-06-01"
    migration_guide: "docs/v1-to-v2-migration.md"

# Service B: Migrate to new API
service_b:
  change: "Migrate to User Service API v2"
  
  dependencies:
    - service: "user-service"
      version: "v2"
      availability_required: "2024-03-01"
  
  migration:
    rollout: "progressive"
    stages:
      - canary: "5% traffic to v2"
      - staged: "50% traffic to v2"
      - full: "100% traffic to v2"
```

**Benefits**:
- ✅ Controlled migration
- ✅ No breaking changes
- ✅ Clear timeline

### Pattern 3: Shared Constitution Amendment

**Use Case**: Platform-level principle needs to change.

**Implementation**:

```yaml
# Platform constitution change
platform:
  change: "CHG-PLATFORM-005"
  title: "Migrate to OpenAPI 3.1 for API documentation"
  
  constitutional_amendment:
    principle: "api-rest-standard"
    rule: "api-documentation"
    change: "Require OpenAPI 3.1 (was 3.0)"
  
  impact_analysis:
    affected_services: ["user-service", "product-service", "order-service"]
    effort: "medium"
    timeline: "3 months"
  
  coordination:
    phases:
      - phase: "proposal"
        approval: ["platform_architect", "all_service_leads"]
      
      - phase: "pilot"
        services: ["notification-service"]  # Smallest service first
        duration: "2 weeks"
      
      - phase: "rollout"
        services: ["user-service", "product-service", "order-service"]
        duration: "8 weeks"
      
      - phase: "enforcement"
        date: "2024-05-01"
        action: "Reject non-compliant changes"
```

**Benefits**:
- ✅ Platform-wide alignment
- ✅ Phased rollout
- ✅ Clear enforcement date

---

## 📚 Lessons Learned

### What Worked Well

1. **Inheritance of Platform Constitution**
   - Services inherit platform principles automatically
   - Reduces duplication
   - Ensures consistency

2. **Cross-Service Change Tracking**
   - Parent change (CHG-2024-010) links child changes (CHG-USER-015, CHG-PRODUCT-023)
   - Clear dependency tracking
   - Simplified coordination

3. **Event-Driven Loose Coupling**
   - Services can evolve independently
   - Graceful handling of missing dependencies
   - Resilient to partial failures

### Challenges

1. **Testing Cross-Service Changes**
   - Need integration test environment
   - Complex setup for end-to-end tests
   - **Solution**: Invested in containerized test environment (Docker Compose)

2. **Deployment Coordination**
   - Multiple services need coordinated deployment
   - Risk of incompatible versions in production
   - **Solution**: Use feature flags + versioned APIs + event compatibility

3. **Constitutional Conflicts**
   - Service-specific constitution can conflict with platform constitution
   - **Solution**: Explicit inheritance hierarchy, platform wins in conflicts

### Best Practices

1. **Start with Platform Constitution**
   - Define cross-service standards first
   - Service constitutions add service-specific rules

2. **Use Parent-Child Change Linking**
   - Cross-service changes have parent change ID
   - Service-specific changes reference parent
   - Enables tracking and coordination

3. **Version Everything**
   - APIs, events, constitutions all versioned
   - Enables graceful migration

4. **Test Cross-Service Scenarios**
   - Integration tests across service boundaries
   - Contract tests for API/event schemas

---

## 🔗 Related Documentation

- [Constitutional Framework](../explanations/constitutional-framework.md) - Constitution basics
- [Change Management Philosophy](../explanations/change-management-philosophy.md) - Change lifecycle
- [Web Application Example](./web-application.md) - Simpler single-service example
- [Workflow Optimization Guide](../how-to/optimize-workflows.md) - Advanced configuration

---

**Next Steps**: Want to see video tutorials? Check out the [Video Scripts](../video-scripts/) section.
