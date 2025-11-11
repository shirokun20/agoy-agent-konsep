# 🔄 AGOY v2 → v3 Migration Guide

**Version:** 3.0.0-beta  
**Date:** November 11, 2025  
**Estimated Time:** 15-30 minutes

---

## 📋 Table of Contents

1. [Overview](#overview)
2. [Prerequisites](#prerequisites)
3. [Migration Steps](#migration-steps)
4. [Command Changes](#command-changes)
5. [New Features](#new-features)
6. [Troubleshooting](#troubleshooting)
7. [Rollback](#rollback)

---

## Overview

AGOY v3.0 introduces major enhancements while maintaining backward compatibility with v2.x projects. This guide will help you migrate smoothly.

### What's New in v3.0

- **Constitutional Framework** - Define and enforce project principles
- **Workflow Management** - Structured 6-phase development process
- **Enhanced Quality Assurance** - Quality gates and comprehensive metrics
- **Advanced Analytics** - Project health monitoring and trend analysis
- **Change Management** - Track and manage code changes
- **Migration Tools** - Automated migration with backup/rollback

### Compatibility

✅ **All v2.x commands still work** - They are aliased to v3 equivalents  
✅ **Gradual migration** - Adopt Phase 3 features at your own pace  
✅ **Automatic backup** - Migration creates backup before changes  
✅ **Easy rollback** - Restore from backup if needed

---

## Prerequisites

### System Requirements

- Python 3.9 or higher
- Git (for version control)
- 100MB free disk space (for backups)

### Before You Start

1. **Backup Your Project**
   ```bash
   # Git users: commit all changes
   git add .
   git commit -m "Pre-migration backup"
   
   # Or create manual backup
   cp -r /path/to/project /path/to/project-backup
   ```

2. **Check Current Version**
   ```bash
   # Check AGENTS.md version
   grep "Version:" AGENTS.md
   
   # Check pyproject.toml
   grep "version" pyproject.toml
   ```

3. **Update AGOY CLI** (if installed)
   ```bash
   pip install --upgrade agoy-agent
   ```

---

## Migration Steps

### Step 1: Check Migration Compatibility

Run the compatibility checker:

```bash
python -m src.agoy.commands.migrate check --from=2.3.0 --to=3.0.0
```

**Expected Output:**
```
🔍 Checking migration compatibility: 2.3.0 → 3.0.0

Compatibility Score: 85/100
Checks Passed: 4/5
Checks Failed: 1/5

📋 Issues Found (3):
  ⚠️  Found deprecated command: /agoy.audit (src/docs/README.md:45)
     💡 Will be updated to: /agoy.quality.validate --scope=comprehensive
  ℹ️  pyproject.toml version needs updating
     💡 Version will be updated to 3.0.0-beta

✅ Migration is compatible!
```

### Step 2: Generate Migration Plan

Create detailed migration plan:

```bash
python -m src.agoy.commands.migrate plan --from=2.3.0 --to=3.0.0
```

**Expected Output:**
```
📋 Generating migration plan: 2.3.0 → 3.0.0

Estimated Duration: 3 minutes
Backup Required: Yes

📝 Migration Steps (8):
  1. Backup
  2. Validate
  3. Update Config
  4. Update Files
  5. Update Docs
  6. Generate Bundle
  7. Verify
  8. Cleanup

⚠️  Breaking Changes (4):
  • Constitutional framework is now required for new projects
  • Workflow phases must be followed for structured development
  • Quality gates enforce minimum thresholds
  • Some v2 commands have new equivalents

📌 Manual Steps Required (4):
  • Review and customize generated constitution.md
  • Update CI/CD pipelines to use new quality gates
  • Update team documentation with Phase 3 workflow
  • Test migrated commands in your development environment

✅ Migration plan is ready!

Next step: Run 'agoy migrate execute --backup' to start migration
```

### Step 3: Execute Migration (Dry Run First)

Test migration without making changes:

```bash
python -m src.agoy.commands.migrate execute --dry-run
```

This simulates the migration and shows what would change.

### Step 4: Execute Real Migration

Run actual migration with automatic backup:

```bash
python -m src.agoy.commands.migrate execute --backup
```

**Expected Output:**
```
🚀 EXECUTE: Migrating 2.3.0 → 3.0.0

⏳ Starting migration...

  ✅ Backup
  ✅ Validate
  ✅ Update Config
  ✅ Update Files
  ✅ Update Docs
  ✅ Generate Bundle
  ✅ Verify
  ✅ Cleanup

✅ Migration 2.3.0 → 3.0.0: completed

💾 Backup saved: .agoy/backups/agoy-backup-20251111-143025.tar.gz

📝 Changes Made:
  version_updates: 3 files
  command_updates: 5 files
  doc_updates: 2 files

⏱️  Duration: 127 seconds

✅ Migration completed successfully!

Next steps:
  1. Review changes in your project
  2. Run tests to verify functionality
  3. Update CI/CD pipelines if needed
  4. Regenerate AGOY bundle: python agoy-cli.py init
```

### Step 5: Regenerate AGOY Bundle

Generate new v3.0 agent bundle:

```bash
python agoy-cli.py init
```

This creates/updates:
- `AGENTS.md` with Phase 3 commands
- `agoy-agent/` directory with updated documentation
- Command templates with Phase 3 features

### Step 6: Verify Migration

Run verification checks:

```bash
python -m src.agoy.commands.migrate verify
```

**Expected Output:**
```
🔍 Verifying migration results...

Current Version: 3.0.0-beta
Version Series: v3
Is Stable: False

Validation Score: 92/100
Pass Rate: 92.0%

✅ Migration verification passed!
```

### Step 7: Test Your Project

1. **Run Tests**
   ```bash
   pytest tests/
   ```

2. **Test Commands**
   ```bash
   # Test v3 commands with your AI tool
   /agoy.constitution.validate
   /agoy.quality.validate
   /agoy.workflow.status
   ```

3. **Verify Documentation**
   - Check `AGENTS.md` has Phase 3 commands
   - Verify `constitution.md` was created (if new project)
   - Review updated core documentation

---

## Command Changes

### Deprecated Commands (Still Work)

| v2 Command | v3 Equivalent | Status |
|------------|---------------|--------|
| `/agoy.audit` | `/agoy.quality.validate --scope=comprehensive` | ⚠️ Deprecated |
| `/agoy.review` | `/agoy.quality.validate --scope=standard` | ⚠️ Deprecated |

**Note:** Deprecated commands will be removed in v4.0.0 (6 months from v3.0 release)

### New Commands (Phase 3)

#### Constitutional Framework
```bash
/agoy.constitution.create --source=interactive
/agoy.constitution.validate --strict
/agoy.constitution.export --format=pdf
```

#### Workflow Management
```bash
/agoy.workflow.start --phase=constitution
/agoy.workflow.transition --from=design --to=implementation
/agoy.workflow.dashboard --view=detailed
```

#### Quality Assurance
```bash
/agoy.quality.validate --scope=comprehensive
/agoy.quality.gates --status
/agoy.quality.metrics --view=trends
/agoy.quality.test --type=all --coverage
```

#### Analytics & Reporting
```bash
/agoy.analytics.dashboard --view=overview
/agoy.analytics.trends --metric=quality --forecast=14
/agoy.analytics.compare --baseline=v2.0.0 --target=v3.0.0
```

#### Change Management
```bash
/agoy.change.track --period=7
/agoy.change.submit --type=feature
/agoy.change.approve --id=CR-123
```

---

## New Features

### 1. Constitutional Framework

Create project constitution:

```bash
/agoy.constitution.create --source=interactive
```

**Benefits:**
- Define project principles
- Enforce quality gates
- Track compliance
- Document governance

### 2. Workflow Management

Start structured workflow:

```bash
/agoy.workflow.start --phase=constitution
```

**6 Phases:**
1. Constitution - Define principles
2. Design - Architecture and specs
3. Implementation - Development
4. Testing - Quality assurance
5. Documentation - Final docs
6. Archive - Project completion

### 3. Quality Gates

Check quality before phase transitions:

```bash
/agoy.quality.gates --status
```

**Features:**
- Automated quality checks
- Configurable thresholds
- Phase-specific gates
- Compliance tracking

### 4. Analytics Dashboard

Monitor project health:

```bash
/agoy.analytics.dashboard
```

**Metrics:**
- Project health score
- Development velocity
- Quality trends
- Team activity
- Risk indicators

---

## Troubleshooting

### Issue: Migration Validation Failed

**Error:**
```
❌ Migration has blocking issues
```

**Solution:**
1. Review error messages
2. Fix blocking issues
3. Re-run compatibility check
4. Try migration again

### Issue: Command Not Found

**Error:**
```
Command /agoy.quality.validate not recognized
```

**Solution:**
```bash
# Regenerate AGOY bundle
python agoy-cli.py init

# Verify AGENTS.md version
grep "Version:" AGENTS.md
```

### Issue: Tests Failing After Migration

**Solution:**
1. Check test assertions for version-specific logic
2. Update test fixtures if needed
3. Review breaking changes in CHANGELOG.md

### Issue: CI/CD Pipeline Broken

**Solution:**
1. Update pipeline to use v3 commands
2. Add quality gate checks
3. Update test commands

Example GitHub Actions update:
```yaml
# Old (v2)
- run: /agoy.audit

# New (v3)
- run: /agoy.quality.validate --scope=comprehensive
```

---

## Rollback

### If Migration Fails

Restore from automatic backup:

```bash
# List available backups
python -m src.agoy.commands.migrate list-backups

# Rollback using backup ID
python -m src.agoy.commands.migrate rollback --backup-id=20251111-143025
```

### Manual Rollback

If automatic rollback fails:

```bash
# Git users
git reset --hard HEAD

# Manual backup users
rm -rf /path/to/project
mv /path/to/project-backup /path/to/project
```

---

## Post-Migration Checklist

- [ ] Migration completed successfully
- [ ] Tests passing
- [ ] AGENTS.md shows v3.0.0-beta
- [ ] Constitution created (if new project)
- [ ] CI/CD updated (if applicable)
- [ ] Team documentation updated
- [ ] Commands tested with AI tool
- [ ] Backup verified and stored safely

---

## Getting Help

### Documentation
- [Command System](../core/command-system.md) - Full command reference
- [AI Tool Compatibility](../core/ai-tool-compatibility.md) - Integration guide
- [CHANGELOG.md](../../CHANGELOG.md) - Detailed changes

### Support
- GitHub Issues: [Report problems](https://github.com/yourusername/agoy-agent/issues)
- Discussions: [Ask questions](https://github.com/yourusername/agoy-agent/discussions)

---

## What's Next

### Recommended Steps

1. **Create Constitution** (New Projects)
   ```bash
   /agoy.constitution.create --source=interactive
   ```

2. **Start Workflow**
   ```bash
   /agoy.workflow.start --phase=constitution
   ```

3. **Set Up Quality Gates**
   - Define quality thresholds in `constitution.md`
   - Configure CI/CD integration

4. **Explore Analytics**
   ```bash
   /agoy.analytics.dashboard
   ```

### Learning Resources

- **Phase 3 Guides:**
  - [Constitutional Framework](PHASE3-CONSTITUTION.md)
  - [Workflow Management](PHASE3-WORKFLOW.md)
  - [Quality Assurance](PHASE3-QUALITY.md)

- **Command Templates:**
  - `templates/commands/constitution-commands.md`
  - `templates/commands/workflow-commands.md`
  - `templates/commands/quality-commands.md`
  - `templates/commands/analytics-commands.md`

---

**Last Updated:** November 11, 2025  
**Version:** 3.0.0-beta  
**Status:** ✅ Ready for Production

---

**Happy Migrating! 🚀**
