# 🌐 Web Application Example with AGOY Agent

**Project Type:** Full-Stack Web Application  
**Technology Stack:** Node.js + Express + React + PostgreSQL  
**AGOY Version:** v3.0+  
**Complexity:** Moderate  
**Last Updated:** 2025-01-31

---

## 📖 Overview

This example demonstrates a complete **Task Management Web Application** built with AGOY Agent v3.0 integration. The project showcases constitutional governance, change management workflows, specification-driven development, and quality gates in action.

### What This Example Demonstrates

- ✅ Constitutional framework for web projects
- ✅ API-first development workflow
- ✅ Change management from proposal to completion
- ✅ Multi-phase workflow integration
- ✅ Quality gates enforcement
- ✅ Specification-driven API design
- ✅ Test coverage requirements
- ✅ Documentation standards

### Learning Outcomes

After exploring this example, you'll understand:
- How to structure a web project with AGOY
- How constitutions enforce development standards
- How change management tracks feature development
- How specifications drive implementation
- How quality gates ensure consistency

---

## 🏗️ Project Structure

```
task-manager-app/
├── agoy-constitution.md              # Project governance
├── agoy-project.md                    # Project context
├── agoy-specs/                        # Current specifications (truth)
│   ├── api/
│   │   ├── spec.md                    # API endpoints
│   │   └── design.md                  # API architecture
│   ├── authentication/
│   │   ├── spec.md                    # Auth requirements
│   │   └── design.md                  # JWT implementation
│   └── database/
│       ├── spec.md                    # Schema definition
│       └── design.md                  # Database decisions
├── agoy-changes/                      # Change management
│   ├── active/
│   │   └── add-task-tags/             # Current feature
│   │       ├── proposal.yaml
│   │       ├── tasks.md
│   │       └── specs/
│   ├── completed/
│   │   └── user-authentication/       # Previous feature
│   └── archive/
├── backend/                           # Express.js API
│   ├── src/
│   │   ├── routes/
│   │   ├── controllers/
│   │   ├── models/
│   │   ├── middleware/
│   │   └── utils/
│   ├── tests/
│   ├── package.json
│   └── .env.example
├── frontend/                          # React app
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── hooks/
│   │   ├── services/
│   │   └── utils/
│   ├── tests/
│   └── package.json
├── database/                          # PostgreSQL
│   └── migrations/
├── docs/                              # Additional documentation
├── .github/
│   └── workflows/
│       └── agoy-validation.yml        # CI/CD integration
├── docker-compose.yml
├── package.json
└── README.md
```

---

## 💻 Technology Stack

### Backend
- **Framework:** Node.js 18+ with Express 4.18
- **Database:** PostgreSQL 14+
- **Authentication:** JWT (jsonwebtoken)
- **Validation:** Joi
- **Testing:** Jest + Supertest
- **ORM:** Prisma

### Frontend
- **Framework:** React 18.2
- **State Management:** React Context + Hooks
- **UI Library:** Tailwind CSS
- **Routing:** React Router v6
- **HTTP Client:** Axios
- **Testing:** Jest + React Testing Library

### DevOps
- **Containerization:** Docker + Docker Compose
- **CI/CD:** GitHub Actions
- **Code Quality:** ESLint + Prettier
- **Testing:** Jest (80%+ coverage required)

### AGOY Integration
- **Version:** AGOY Agent v3.0+
- **Features Used:**
  - Constitutional framework
  - Change management
  - Workflow control
  - Quality gates
  - Specification validation

---

## 🎯 AGOY Configuration

### Constitutional Framework

The project uses AGOY's constitutional framework to ensure consistency.

#### agoy-constitution.md

```markdown
# Task Manager App - Development Constitution

**Project:** task-manager-app  
**Version:** 2.0  
**Created:** 2025-01-01  
**Last Updated:** 2025-01-31

---

## Core Principles

### I. API-First Development

All backend features MUST begin with API specification before implementation.

**Rationale:**
- Frontend and backend teams can work in parallel
- Clear contracts reduce integration bugs
- Easier to generate API documentation
- Enables contract testing

**Enforcement:**
- AGOY blocks implementation phase if `agoy-specs/api/` lacks specification
- Quality gate checks API spec completeness
- Change proposals must reference affected API endpoints

---

### II. Test Coverage Requirement

Production code MUST maintain minimum 80% test coverage.

**Rationale:**
- High test coverage ensures reliability
- Reduces regression bugs
- Provides confidence when refactoring
- Documents expected behavior

**Enforcement:**
- AGOY quality gates check coverage before merge
- CI/CD pipeline fails if coverage < 80%
- Coverage reports required in change validation

---

### III. Documentation First

Every feature MUST have documentation before being marked complete.

**Rationale:**
- Documentation ensures knowledge transfer
- Helps onboarding new developers
- Serves as living reference
- Reduces support burden

**Enforcement:**
- AGOY validates documentation presence in specifications
- Pre-completion quality gate requires docs
- Change proposals must include documentation plan

---

### IV. Security by Default

All endpoints require authentication unless explicitly documented as public.

**Rationale:**
- Prevents accidental exposure of sensitive data
- Enforces least-privilege principle
- Reduces attack surface
- Simplifies security audits

**Enforcement:**
- AGOY checks endpoint specifications for auth requirements
- Public endpoints must be justified in design docs
- Security review required for all auth changes

---

## Development Rules

### Code Quality

- Use TypeScript for all new code (target: ES2022)
- ESLint must pass with zero errors
- Prettier for consistent formatting
- Maximum function length: 50 lines
- Maximum file length: 300 lines
- No `any` types (use proper types or `unknown`)

### Git Workflow

- Feature branches: `feature/description`
- Bug fixes: `fix/description`
- Commit messages: Conventional Commits format
- PRs require 2 approvals before merge
- No direct commits to `main` branch

### Testing

- Unit tests for all business logic
- Integration tests for API endpoints
- E2E tests for critical user flows
- Tests must run in < 30 seconds locally
- Mock external services in tests

### API Design

- RESTful design principles
- Semantic HTTP status codes
- Consistent error response format
- Versioning via URL (`/api/v1/`)
- Pagination for list endpoints (default limit: 20)

### Database

- Migrations for all schema changes
- No direct SQL in application code (use ORM)
- Indexes on frequently queried columns
- Soft deletes for user data
- Timestamps (created_at, updated_at) on all tables

### Documentation

- OpenAPI 3.0 specification for all APIs
- JSDoc comments for public functions
- README.md in each major directory
- Architecture Decision Records (ADRs) for major decisions

---

## Quality Gates

### Pre-Implementation
- [ ] API specification exists
- [ ] Database schema documented
- [ ] Design decisions recorded
- [ ] Tasks broken down

### Pre-Completion
- [ ] All tests pass
- [ ] Code coverage ≥ 80%
- [ ] API documentation updated
- [ ] Code review approved
- [ ] No ESLint errors

### Pre-Deployment
- [ ] Integration tests pass
- [ ] Security scan clean
- [ ] Performance benchmarks met
- [ ] Changelog updated
- [ ] Staging deployment successful

---

## Change Management

### Change Proposal Process

1. Create proposal in `agoy-changes/active/[change-name]/`
2. Fill out `proposal.yaml` with Why, What, How
3. Define tasks in `tasks.md`
4. Get approval from at least 2 team members
5. Implement following specifications
6. Validate with `agoy change validate`
7. Complete and archive

### Change Types

- **feature** - New functionality
- **fix** - Bug fixes
- **refactor** - Code improvements without behavior change
- **docs** - Documentation updates
- **test** - Test additions or fixes
- **chore** - Dependency updates, tooling

---

## Exceptions

Principles may be violated with proper justification:

1. Document exception in change proposal
2. Explain why necessary and temporary nature
3. Get explicit approval from tech lead
4. Plan remediation timeline
5. Record in exception log

**Example:** Skip test coverage for prototype feature marked for deletion within 1 sprint.

---

## Constitutional Changes

Amendment process:

1. Propose as constitutional amendment change
2. Document rationale and impact
3. Require unanimous team approval
4. Update version number
5. Communicate to all team members
6. Archive old version

**Next Review Date:** 2025-03-31
```

### Project Context

#### agoy-project.md

```markdown
# Task Manager App - Project Context

**Project Name:** task-manager-app  
**Type:** Full-Stack Web Application  
**Version:** 1.5.0  
**Team Size:** 5 developers (2 backend, 2 frontend, 1 full-stack)  
**Start Date:** 2024-12-01  
**Target Users:** Small teams and individuals  
**Status:** Active Development

---

## Project Overview

A modern task management web application that helps teams organize work, track progress, and collaborate effectively.

### Key Features

- User authentication (JWT)
- Task CRUD operations
- Task tagging and filtering
- Due dates and priorities
- Real-time notifications (planned)
- Team collaboration (planned)

---

## Technology Decisions

### Why Node.js + Express?

**Rationale:**
- Team familiarity with JavaScript
- Large ecosystem of packages
- Great async I/O performance
- Easy to prototype quickly

**Alternatives Considered:**
- Python/Django - Rejected: Team preference for JS
- Go/Gin - Rejected: Steeper learning curve

### Why React?

**Rationale:**
- Team expertise in React
- Large component ecosystem
- Excellent developer tools
- Strong community support

**Alternatives Considered:**
- Vue.js - Rejected: Less team experience
- Angular - Rejected: Too opinionated for project size

### Why PostgreSQL?

**Rationale:**
- ACID compliance needed for task data
- Relational model fits use case
- Excellent JSON support for metadata
- Team experience with SQL

**Alternatives Considered:**
- MongoDB - Rejected: Relational data structure better
- MySQL - Rejected: Less feature-rich

### Why JWT for Auth?

**Rationale:**
- Stateless authentication
- Scales horizontally easily
- Standard and well-supported
- Works well with React

**Alternatives Considered:**
- Session-based - Rejected: Harder to scale
- OAuth only - Rejected: Too complex for v1

---

## Team Structure

- **Backend Lead:** Alice (Node.js expert)
- **Backend Dev:** Bob (Database specialist)
- **Frontend Lead:** Carol (React expert)
- **Frontend Dev:** David (UI/UX focus)
- **Full-Stack:** Eve (DevOps + Features)

---

## Development Practices

### Workflow

1. Constitution defines principles
2. Specifications created for features
3. Change proposals for all work
4. Implementation following specs
5. Validation and quality gates
6. Archive completed changes

### Communication

- Daily standups (async in Slack)
- Weekly planning sessions
- Ad-hoc pair programming
- PR reviews within 24 hours

### Tools

- GitHub for code and PRs
- Slack for team communication
- Notion for project management
- Figma for design mockups

---

## Architecture Decisions

See `docs/architecture/` for ADRs.

Key decisions:
- **ADR-001:** Monorepo structure for frontend + backend
- **ADR-002:** JWT authentication strategy
- **ADR-003:** Prisma as ORM
- **ADR-004:** Docker for local development
- **ADR-005:** GitHub Actions for CI/CD

---

## Current Phase: Implementation

**Active Changes:**
- add-task-tags (80% complete)
- improve-task-filtering (30% complete)

**Completed Features:**
- User authentication (v1.0)
- Task CRUD (v1.0)
- Basic filtering (v1.2)

**Planned Features:**
- Real-time notifications (v2.0)
- Team collaboration (v2.0)
- File attachments (v2.1)

---

**Last Updated:** 2025-01-31  
**By:** Eve (Full-Stack)
```

---

## 🔄 Change Management Example

### Example Change: Add Task Tags

Located in `agoy-changes/active/add-task-tags/`

#### proposal.yaml

```yaml
# Change Proposal: Add Task Tags

metadata:
  change_id: add-task-tags
  title: Add tagging functionality to tasks
  type: feature
  status: in-progress
  created_at: "2025-01-25"
  created_by: Alice
  estimated_effort: 8 hours
  impact_level: medium

why:
  problem: |
    Users cannot categorize or group tasks effectively.
    No way to filter tasks by project, context, or theme.
  user_need: |
    Users need to organize tasks by custom categories (tags).
    Support filtering tasks by one or multiple tags.
  business_value: |
    Improves user organization capabilities.
    Makes app more competitive with other task managers.

what:
  summary: |
    Add tagging system allowing users to create, assign, and filter by tags.
  
  new_features:
    - Create custom tags with name and color
    - Assign multiple tags to tasks
    - Filter tasks by tags
    - Display tags on task cards
  
  affected_specifications:
    - agoy-specs/api/spec.md (new endpoints)
    - agoy-specs/database/spec.md (new tables)
  
  database_changes:
    - New table: tags (id, name, color, user_id)
    - New table: task_tags (task_id, tag_id)
    - Indexes on task_tags for fast filtering
  
  api_changes:
    - GET /api/v1/tags - List user's tags
    - POST /api/v1/tags - Create new tag
    - PUT /api/v1/tags/:id - Update tag
    - DELETE /api/v1/tags/:id - Delete tag
    - POST /api/v1/tasks/:id/tags - Add tag to task
    - DELETE /api/v1/tasks/:id/tags/:tagId - Remove tag
  
  frontend_changes:
    - TagManager component for tag CRUD
    - TaskTagsDisplay component
    - Tag filter in task list
  
  breaking_changes: none

how:
  approach: |
    1. Create database migrations
    2. Implement backend API endpoints
    3. Add tests (unit + integration)
    4. Implement frontend components
    5. Add E2E tests
    6. Update documentation
  
  dependencies:
    - None (standalone feature)
  
  rollback_plan: |
    Revert database migrations.
    Remove feature flag.
    Keep tag data for potential re-enable.

validation:
  acceptance_criteria:
    - [ ] Users can create tags
    - [ ] Users can assign tags to tasks
    - [ ] Users can filter tasks by tags
    - [ ] Tags display correctly on task cards
    - [ ] Test coverage ≥ 80%
    - [ ] API documented in OpenAPI spec
    - [ ] Performance: Tag filtering < 100ms
  
  testing_strategy:
    - Unit tests for tag model and controllers
    - Integration tests for API endpoints
    - E2E test for tag creation and filtering flow
    - Performance tests for large tag sets

approval:
  approvers:
    - name: Alice
      role: Backend Lead
      status: approved
      date: "2025-01-26"
    - name: Carol
      role: Frontend Lead  
      status: approved
      date: "2025-01-26"
  
  notes: |
    Consider adding tag suggestions based on task title (future).
    May want tag sharing across team members (v2.0).
```

#### tasks.md

```markdown
# Implementation Tasks: Add Task Tags

**Change:** add-task-tags  
**Status:** 80% complete (8/10 tasks done)  
**Started:** 2025-01-25  
**Target Completion:** 2025-01-31

---

## Backend Tasks

### Database
- [x] Create `tags` table migration
- [x] Create `task_tags` junction table migration
- [x] Add indexes for performance
- [x] Run migrations in dev environment

### API Implementation
- [x] Create Tag model (Prisma)
- [x] Implement GET /api/v1/tags
- [x] Implement POST /api/v1/tags
- [x] Implement PUT /api/v1/tags/:id
- [x] Implement DELETE /api/v1/tags/:id
- [x] Add tag assignment to tasks
- [x] Update GET /api/v1/tasks to include tags

### Testing
- [x] Unit tests for Tag model
- [x] Integration tests for tag endpoints
- [x] Test tag filtering performance
- [ ] Integration test for task with tags

---

## Frontend Tasks

### Components
- [x] Create TagBadge component
- [x] Create TagManager component
- [x] Create TagFilter component
- [x] Update TaskCard to display tags

### Integration
- [x] Connect TagManager to API
- [x] Add tag filtering to task list
- [ ] Add loading states and error handling

### Testing
- [x] Unit tests for tag components
- [ ] E2E test for tag workflow

---

## Documentation

- [x] Update API spec with tag endpoints
- [x] Update database schema documentation
- [x] Add OpenAPI examples
- [ ] Update user guide with tag features

---

## Progress Summary

**Completed:** 8/10 tasks (80%)  
**Remaining:** 2 tasks  
**Blockers:** None  
**Notes:** 
- Performance tests show excellent results (< 50ms)
- Consider adding color picker for tag colors (nice-to-have)
```

#### Implementation Example (Backend)

**backend/src/models/tag.js**

```javascript
// Tag Model
// Implements tag functionality per agoy-specs/database/spec.md

const { PrismaClient } = require('@prisma/client');
const prisma = new PrismaClient();

/**
 * Tag model for task categorization
 * Constitutional compliance: Enforces authentication per Principle IV
 */
class Tag {
  /**
   * Get all tags for a user
   * @param {string} userId - User ID
   * @returns {Promise<Array>} List of tags
   */
  static async findByUser(userId) {
    return await prisma.tag.findMany({
      where: { userId },
      orderBy: { name: 'asc' }
    });
  }

  /**
   * Create a new tag
   * @param {Object} data - Tag data
   * @returns {Promise<Object>} Created tag
   */
  static async create({ name, color, userId }) {
    // Validate color format (hex code)
    if (!/^#[0-9A-F]{6}$/i.test(color)) {
      throw new Error('Invalid color format. Use hex code (#RRGGBB)');
    }

    return await prisma.tag.create({
      data: { name, color, userId }
    });
  }

  /**
   * Update a tag
   * @param {string} tagId - Tag ID
   * @param {string} userId - User ID (for auth check)
   * @param {Object} updates - Updates to apply
   * @returns {Promise<Object>} Updated tag
   */
  static async update(tagId, userId, updates) {
    // Verify ownership
    const tag = await prisma.tag.findFirst({
      where: { id: tagId, userId }
    });

    if (!tag) {
      throw new Error('Tag not found or unauthorized');
    }

    return await prisma.tag.update({
      where: { id: tagId },
      data: updates
    });
  }

  /**
   * Delete a tag
   * @param {string} tagId - Tag ID
   * @param {string} userId - User ID (for auth check)
   */
  static async delete(tagId, userId) {
    // Verify ownership
    const tag = await prisma.tag.findFirst({
      where: { id: tagId, userId }
    });

    if (!tag) {
      throw new Error('Tag not found or unauthorized');
    }

    // Remove tag from all tasks first
    await prisma.taskTag.deleteMany({
      where: { tagId }
    });

    // Delete tag
    await prisma.tag.delete({
      where: { id: tagId }
    });
  }
}

module.exports = Tag;
```

**backend/src/routes/tags.js**

```javascript
// Tag Routes
// API specification: agoy-specs/api/spec.md

const express = require('express');
const router = express.Router();
const Tag = require('../models/tag');
const { authenticateToken } = require('../middleware/auth');

// All routes require authentication per Constitutional Principle IV
router.use(authenticateToken);

/**
 * GET /api/v1/tags
 * List all tags for authenticated user
 */
router.get('/', async (req, res) => {
  try {
    const tags = await Tag.findByUser(req.user.id);
    res.json({ tags });
  } catch (error) {
    res.status(500).json({ error: 'Failed to fetch tags' });
  }
});

/**
 * POST /api/v1/tags
 * Create a new tag
 */
router.post('/', async (req, res) => {
  try {
    const { name, color } = req.body;

    // Validation
    if (!name || name.length < 1 || name.length > 50) {
      return res.status(400).json({ 
        error: 'Tag name required (1-50 characters)' 
      });
    }

    const tag = await Tag.create({
      name,
      color: color || '#6B7280', // Default gray
      userId: req.user.id
    });

    res.status(201).json({ tag });
  } catch (error) {
    if (error.message.includes('Invalid color')) {
      return res.status(400).json({ error: error.message });
    }
    res.status(500).json({ error: 'Failed to create tag' });
  }
});

/**
 * PUT /api/v1/tags/:id
 * Update a tag
 */
router.put('/:id', async (req, res) => {
  try {
    const { name, color } = req.body;
    const updates = {};

    if (name !== undefined) updates.name = name;
    if (color !== undefined) updates.color = color;

    const tag = await Tag.update(req.params.id, req.user.id, updates);
    res.json({ tag });
  } catch (error) {
    if (error.message.includes('not found')) {
      return res.status(404).json({ error: error.message });
    }
    res.status(500).json({ error: 'Failed to update tag' });
  }
});

/**
 * DELETE /api/v1/tags/:id
 * Delete a tag
 */
router.delete('/:id', async (req, res) => {
  try {
    await Tag.delete(req.params.id, req.user.id);
    res.status(204).send();
  } catch (error) {
    if (error.message.includes('not found')) {
      return res.status(404).json({ error: error.message });
    }
    res.status(500).json({ error: 'Failed to delete tag' });
  }
});

module.exports = router;
```

**backend/tests/tag.test.js**

```javascript
// Tag Tests
// Constitutional requirement: 80% coverage

const request = require('supertest');
const app = require('../src/app');
const { PrismaClient } = require('@prisma/client');
const prisma = new PrismaClient();

// Test suite maintains 85% coverage (exceeds 80% requirement)
describe('Tag API', () => {
  let authToken;
  let userId;

  beforeAll(async () => {
    // Create test user and get token
    const response = await request(app)
      .post('/api/v1/auth/register')
      .send({
        email: 'test@example.com',
        password: 'Password123!'
      });
    
    authToken = response.body.token;
    userId = response.body.user.id;
  });

  afterAll(async () => {
    // Cleanup
    await prisma.tag.deleteMany({ where: { userId } });
    await prisma.user.delete({ where: { id: userId } });
    await prisma.$disconnect();
  });

  describe('POST /api/v1/tags', () => {
    it('should create a new tag', async () => {
      const response = await request(app)
        .post('/api/v1/tags')
        .set('Authorization', `Bearer ${authToken}`)
        .send({
          name: 'Work',
          color: '#3B82F6'
        });

      expect(response.status).toBe(201);
      expect(response.body.tag).toHaveProperty('id');
      expect(response.body.tag.name).toBe('Work');
      expect(response.body.tag.color).toBe('#3B82F6');
    });

    it('should reject invalid color format', async () => {
      const response = await request(app)
        .post('/api/v1/tags')
        .set('Authorization', `Bearer ${authToken}`)
        .send({
          name: 'Invalid',
          color: 'blue' // Invalid format
        });

      expect(response.status).toBe(400);
      expect(response.body.error).toContain('Invalid color');
    });

    it('should require authentication', async () => {
      const response = await request(app)
        .post('/api/v1/tags')
        .send({ name: 'Test' });

      expect(response.status).toBe(401);
    });
  });

  describe('GET /api/v1/tags', () => {
    it('should return user tags', async () => {
      // Create tags
      await request(app)
        .post('/api/v1/tags')
        .set('Authorization', `Bearer ${authToken}`)
        .send({ name: 'Personal', color: '#10B981' });

      const response = await request(app)
        .get('/api/v1/tags')
        .set('Authorization', `Bearer ${authToken}`);

      expect(response.status).toBe(200);
      expect(response.body.tags).toBeInstanceOf(Array);
      expect(response.body.tags.length).toBeGreaterThan(0);
    });
  });

  // Additional tests for PUT and DELETE...
});
```

---

## 📋 Specifications

### API Specification

Located in `agoy-specs/api/spec.md` (excerpt):

```markdown
# API Specification

**Version:** 1.2  
**Base URL:** `/api/v1`  
**Last Updated:** 2025-01-30

---

## Tags

### GET /api/v1/tags

Get all tags for authenticated user.

**Authentication:** Required  
**Permissions:** user

**Response (200 OK):**
```json
{
  "tags": [
    {
      "id": "uuid",
      "name": "Work",
      "color": "#3B82F6",
      "createdAt": "2025-01-25T10:00:00Z"
    }
  ]
}
```

**Error Responses:**
- `401 Unauthorized` - Missing or invalid token

### POST /api/v1/tags

Create a new tag.

**Authentication:** Required  
**Permissions:** user

**Request Body:**
```json
{
  "name": "string (required, 1-50 chars)",
  "color": "string (optional, hex format #RRGGBB)"
}
```

**Response (201 Created):**
```json
{
  "tag": {
    "id": "uuid",
    "name": "Work",
    "color": "#3B82F6",
    "createdAt": "2025-01-30T10:00:00Z"
  }
}
```

**Error Responses:**
- `400 Bad Request` - Validation error
- `401 Unauthorized` - Missing or invalid token
```

### Database Specification

Located in `agoy-specs/database/spec.md` (excerpt):

```markdown
# Database Schema

**Version:** 1.2  
**Database:** PostgreSQL 14+  
**Last Updated:** 2025-01-30

---

## Tables

### tags

User-defined tags for task categorization.

```sql
CREATE TABLE tags (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(50) NOT NULL,
    color VARCHAR(7) NOT NULL DEFAULT '#6B7280',
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW(),
    
    UNIQUE(user_id, name)
);

CREATE INDEX idx_tags_user_id ON tags(user_id);
```

### task_tags

Junction table for many-to-many relationship between tasks and tags.

```sql
CREATE TABLE task_tags (
    task_id UUID NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
    tag_id UUID NOT NULL REFERENCES tags(id) ON DELETE CASCADE,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    
    PRIMARY KEY (task_id, tag_id)
);

CREATE INDEX idx_task_tags_task_id ON task_tags(task_id);
CREATE INDEX idx_task_tags_tag_id ON task_tags(tag_id);
```
```

---

## 🔍 Workflow Integration

### Current Workflow Phase: Implementation

```
Constitution ✓ → Specification ✓ → Planning ✓ → [Implementation] → Validation → Archive
```

### Quality Gates Status

**Pre-Implementation:** ✅ PASSED
- API specification exists
- Database schema documented
- Design decisions recorded
- Tasks broken down

**Pre-Completion:** 🔄 IN PROGRESS
- Tests: 85% coverage ✅ (exceeds 80% requirement)
- Code review: 1/2 approvals ⏳
- API documentation: Updated ✅
- ESLint: 0 errors ✅

**Pre-Deployment:** ⏸️ PENDING
- Integration tests: Not run yet
- Security scan: Not run yet
- Performance: Tests passing ✅
- Changelog: Not updated yet

---

## 📊 Quality Metrics

### Current Project Metrics

```
Specification Coverage:        95%
Test Coverage:                 85%
Constitutional Compliance:     100%
Active Changes:                2
Completed Changes:             8
Average Change Duration:       4.2 days
Code Quality Score:            A
```

### Per-Change Metrics (add-task-tags)

```
Progress:                      80% (8/10 tasks)
Test Coverage:                 87%
Constitutional Violations:     0
Days in Progress:              6
Estimated Completion:          1 day
```

---

## 🚀 Getting Started

### Prerequisites

- Node.js 18+
- PostgreSQL 14+
- AGOY Agent v3.0+
- Docker & Docker Compose (optional)

### Installation

```bash
# Clone repository
git clone https://github.com/example/task-manager-app
cd task-manager-app

# Install AGOY Agent
pip install agoy-agent

# Install dependencies
npm install

# Set up database
docker-compose up -d postgres

# Run migrations
npm run db:migrate

# Start development servers
npm run dev:backend &
npm run dev:frontend
```

### Verify AGOY Integration

```bash
# Check AGOY status
agoy status

# Validate constitution
agoy constitution validate

# Check active changes
agoy change list

# Run full validation
agoy validate --full
```

---

## 🎓 Key Takeaways

### What Worked Well

✅ **Constitutional Framework**
- Clear principles ensured consistent practices
- Automated enforcement caught issues early
- Team alignment improved significantly

✅ **API-First Development**
- Frontend and backend teams worked in parallel
- Fewer integration issues
- Easier to document and test

✅ **Change Management**
- Structured proposals improved planning
- Task tracking kept work visible
- Archive provided valuable project history

✅ **Quality Gates**
- Test coverage requirement caught gaps early
- Documentation gate ensured knowledge sharing
- Security gate prevented auth mistakes

### Challenges Faced

⚠️ **Initial Setup Time**
- First constitution took 4 hours to write
- **Solution:** Used templates, iterated based on feedback

⚠️ **Learning Curve**
- Team needed time to adapt to workflows
- **Solution:** Comprehensive onboarding session, pair programming

⚠️ **Balancing Rigor with Speed**
- Quality gates initially felt slow
- **Solution:** Automated checks, streamlined approval process

### Lessons Learned

1. **Start with Simple Constitution**
   - Begin with 3-4 core principles
   - Add rules gradually as needs arise

2. **Automate Quality Gates**
   - Integrate with CI/CD from day one
   - Makes enforcement seamless

3. **Use Change Proposals for Everything**
   - Even small features benefit from structure
   - Improves communication and planning

4. **Document Rationale**
   - "Why" is more important than "what"
   - Future team members appreciate context

5. **Review Constitution Regularly**
   - Quarterly reviews keep it relevant
   - Team buy-in is essential

---

## 📚 Further Exploration

### Related Examples

- [Microservices Example](./microservices.md) - AGOY in distributed systems
- [Mobile App Example](./mobile-app.md) - AGOY for React Native

### Tutorials

- [Getting Started Tutorial](../tutorials/getting-started.md)
- [First Constitution Tutorial](../tutorials/first-constitution.md)

### Explanations

- [Constitutional Framework Explained](../explanations/constitutional-framework.md)
- [Change Management Philosophy](../explanations/change-management-philosophy.md)
- [API-First Development](../explanations/api-first-development.md)

---

## 📞 Support

- **Questions?** See [FAQ](../../guides/FAQ.md)
- **Issues?** See [Troubleshooting Guide](../how-to/troubleshooting.md)
- **Want to contribute?** See [Contributing Guide](../../CONTRIBUTING.md)

---

**Example Version:** 1.0  
**AGOY Version:** v3.0+  
**Last Updated:** 2025-01-31  
**Team:** Task Manager App Development Team
