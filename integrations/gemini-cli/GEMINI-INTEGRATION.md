# 🤖 Gemini CLI Integration Guide

**Version:** 2.0.0  
**AI Tool:** Google Gemini CLI  
**AGOY Agent Version:** 2.0.0+

---

## 🎯 Overview

Integrate AGOY Agent dengan Gemini CLI untuk structured code analysis, recommendations, dan spec-driven development.

**Benefits:**
- Command-line workflow
- Fast analysis
- Scriptable automation
- Batch processing

---

## 📋 Prerequisites

### 1. Install Gemini CLI

```bash
# Install via pip (example - adjust based on actual Gemini CLI installation)
pip install google-generativeai-cli

# Or download from official source
# Follow: https://ai.google.dev/gemini-api/docs/
```

---

### 2. Setup API Key

```bash
# Set environment variable
export GEMINI_API_KEY="your-api-key-here"

# Add to shell profile (~/.zshrc atau ~/.bashrc)
echo 'export GEMINI_API_KEY="your-api-key-here"' >> ~/.zshrc
source ~/.zshrc
```

---

### 3. Install AGOY Agent

```bash
# Option A: Global installation
git clone https://github.com/your-repo/agoy-agent-konsep
export AGOY_AGENT_PATH="$HOME/agoy-agent-konsep"

# Option B: Per-project
cd your-project
git clone https://github.com/your-repo/agoy-agent-konsep ./agoy-agent
```

---

## 🚀 Quick Start

### Interactive Mode

```bash
gemini

# In Gemini CLI:
> Load AGOY Agent documentation from ./agoy-agent/ directory
> Use commands defined in AGOY-AGENT.md
> Follow response protocol from core/response-protocol.md
> Output language: Indonesian (use "Siap, Bos!" acknowledgments)
> I'm ready for /agoy.* commands

> /agoy.analisis.architecture --scope=full
```

---

### Single Command Mode

```bash
gemini "
Load context:
- ./agoy-agent/AGOY-AGENT.md
- ./agoy-agent/core/response-protocol.md
- ./agoy-agent/languages/python.md

Execute: /agoy.analisis.code --files='src/**/*.py' --depth=standard --ui-lang=id
"
```

---

## 🔧 Usage Patterns

### Pattern 1: Quick Code Review

**Gemini Command:**
```bash
gemini "
Context: AGOY Agent from ./agoy-agent/
Task: /agoy.analisis.code --files='src/auth/**/*.ts' --focus=security --ui-lang=id
Output: Save to analysis-report.md
"
```

**Expected Output:**
```markdown
Siap, Bos! Menganalisis security di TypeScript auth module

🔍 Progress:
✅ Memindai file... 8 file ditemukan
✅ Parsing struktur kode...
🔨 Menganalisis security patterns...
⏳ Generating laporan...

[... detailed analysis ...]
```

---

### Pattern 2: Architecture Analysis

**Gemini Command:**
```bash
gemini --session="project-analysis" "
Load AGOY Agent from ./agoy-agent/
Execute: /agoy.analisis.architecture --scope=full --visualize=yes
Remember findings untuk next command
"
```

---

### Pattern 3: Get Recommendations

**Gemini Command:**
```bash
gemini "
AGOY Agent: ./agoy-agent/
Command: /agoy.ask.recommendation \
  --context='State management untuk dashboard' \
  --options-count=4 \
  --ui-lang=id
"
```

---

### Pattern 4: Spec-Driven Development

**Step 1: Create Spec**
```bash
gemini "
AGOY: ./agoy-agent/
/agoy.spec.create \
  --feature='User Profile Management' \
  --type=full \
  --detail-level=comprehensive \
  --lang=python

Save output to: specs/user-profile.md
"
```

**Step 2: Validate Implementation**
```bash
gemini "
AGOY: ./agoy-agent/
/agoy.spec.validate \
  --spec-file='specs/user-profile.md' \
  --impl-files='src/profile/**/*.py' \
  --strict=yes
"
```

---

## 🎨 Advanced Usage

### Batch Analysis Script

**analyze-project.sh:**
```bash
#!/bin/bash

echo "Starting AGOY Agent analysis via Gemini CLI..."

# Architecture analysis
gemini "AGOY: ./agoy-agent/; /agoy.analisis.architecture --scope=full" \
  > reports/architecture-analysis.md

# Code quality per module
for module in auth profile payment; do
  echo "Analyzing $module..."
  gemini "AGOY: ./agoy-agent/; /agoy.analisis.code --files='src/$module/**' --depth=standard" \
    > "reports/$module-analysis.md"
done

# Security audit
gemini "AGOY: ./agoy-agent/; /agoy.analisis.security --severity=high" \
  > reports/security-audit.md

echo "Analysis complete! Reports saved to reports/"
```

**Usage:**
```bash
chmod +x analyze-project.sh
./analyze-project.sh
```

---

### CI/CD Integration

**GitHub Actions Example:**

**.github/workflows/agoy-analysis.yml:**
```yaml
name: AGOY Code Analysis

on:
  pull_request:
    branches: [ main, develop ]

jobs:
  analyze:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Setup Gemini CLI
      run: pip install google-generativeai-cli
      
    - name: Clone AGOY Agent
      run: git clone https://github.com/your-repo/agoy-agent-konsep ./agoy-agent
      
    - name: Run AGOY Analysis
      env:
        GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}
      run: |
        gemini "AGOY: ./agoy-agent/; /agoy.analisis.code --files='src/**' --depth=standard" \
          > analysis-report.md
          
    - name: Comment PR
      uses: actions/github-script@v6
      with:
        script: |
          const fs = require('fs');
          const report = fs.readFileSync('analysis-report.md', 'utf8');
          github.rest.issues.createComment({
            issue_number: context.issue.number,
            owner: context.repo.owner,
            repo: context.repo.repo,
            body: report
          });
```

---

### Pre-commit Hook

**.git/hooks/pre-commit:**
```bash
#!/bin/bash

echo "Running AGOY Agent analysis..."

# Quick analysis of staged files
STAGED_FILES=$(git diff --cached --name-only --diff-filter=ACMR | grep -E '\.(py|js|ts|kt)$')

if [ ! -z "$STAGED_FILES" ]; then
  gemini "
  AGOY: ./agoy-agent/
  /agoy.analisis.code --files='$STAGED_FILES' --depth=quick --focus=critical
  " | tee /dev/tty | grep -q "🔴 Masalah Kritis"
  
  if [ $? -eq 0 ]; then
    echo "❌ Critical issues found! Please fix before committing."
    exit 1
  fi
fi

echo "✅ AGOY analysis passed!"
exit 0
```

---

## 📊 Output Formats

### Markdown (Default)

```bash
gemini "AGOY: ./agoy-agent/; /agoy.analisis.code --format=markdown" \
  > analysis.md
```

---

### JSON (For Automation)

```bash
gemini "AGOY: ./agoy-agent/; /agoy.analisis.code --format=json" \
  > analysis.json

# Process with jq
cat analysis.json | jq '.metrics.quality_score'
```

---

### HTML (For Reports)

```bash
gemini "AGOY: ./agoy-agent/; /agoy.analisis.code --format=html" \
  > analysis.html

# Open in browser
open analysis.html
```

---

## 🎯 Best Practices

### DO ✅

1. **Use Sessions for Related Tasks**
   ```bash
   gemini --session="refactoring" "..."
   # All commands in same session share context
   ```

2. **Explicit Context Loading**
   ```bash
   # Always specify AGOY path
   gemini "AGOY: ./agoy-agent/; [command]"
   ```

3. **Save Outputs**
   ```bash
   # Save for later reference
   gemini "..." > reports/analysis-$(date +%Y%m%d).md
   ```

4. **Use Parameters**
   ```bash
   # Be specific
   /agoy.analisis.code --files="src/**" --depth=deep --focus=security
   ```

---

### DON'T ❌

1. **Don't Forget Context**
   ```bash
   # ❌ Bad: No AGOY context
   gemini "/agoy.analisis.code"
   
   # ✅ Good: Explicit context
   gemini "AGOY: ./agoy-agent/; /agoy.analisis.code"
   ```

2. **Don't Use Generic Commands**
   ```bash
   # ❌ Bad: Too generic
   gemini "analyze my code"
   
   # ✅ Good: Specific AGOY command
   gemini "AGOY: ./agoy-agent/; /agoy.analisis.code --files='src/**' --depth=standard"
   ```

---

## 🔍 Troubleshooting

### Issue: Commands Not Recognized

**Problem:**
```
Error: Unknown command /agoy.analisis.code
```

**Solution:**
```bash
# Explicitly load AGOY documentation
gemini "
Load and understand these files:
1. ./agoy-agent/AGOY-AGENT.md
2. ./agoy-agent/core/command-system.md
3. ./agoy-agent/core/response-protocol.md

Then execute: /agoy.analisis.code --files='src/**'
"
```

---

### Issue: No Acknowledgment

**Problem:**
Agent doesn't respond with "Siap, Bos!"

**Solution:**
```bash
# Remind about protocol
gemini "
AGOY Agent from ./agoy-agent/
IMPORTANT: Follow response protocol - start with acknowledgment
Use Indonesian: 'Siap, Bos!'

/agoy.analisis.code --files='src/**' --ui-lang=id
"
```

---

### Issue: Wrong Language Detected

**Problem:**
Analysis uses wrong programming language rules

**Solution:**
```bash
# Explicitly specify language
gemini "AGOY: ./agoy-agent/; /agoy.analisis.code --files='src/**' --lang=python"
```

---

## 📈 Performance Tips

### Optimize for Speed

```bash
# Quick depth for fast feedback
/agoy.analisis.code --depth=quick

# Focus on specific areas
/agoy.analisis.code --focus=security --depth=quick

# Limit file scope
/agoy.analisis.code --files="src/critical/**"
```

---

### Optimize for Detail

```bash
# Deep analysis for comprehensive review
/agoy.analisis.code --depth=deep

# Multiple focus areas
/agoy.analisis.code --focus=quality,security,performance --depth=deep
```

---

## 🔗 Related Resources

- **AGOY Agent Docs:** `../AGOY-AGENT.md`
- **Command System:** `../core/command-system.md`
- **Response Protocol:** `../core/response-protocol.md`
- **Gemini CLI Docs:** https://ai.google.dev/gemini-api/docs/

---

## 📝 Quick Reference

**Essential Commands:**
```bash
# Architecture analysis
/agoy.analisis.architecture --scope=full

# Code quality check
/agoy.analisis.code --files="src/**" --depth=standard

# Security audit
/agoy.analisis.security --severity=high

# Get recommendations
/agoy.ask.recommendation --context="..." --options-count=4

# Create specification
/agoy.spec.create --feature="..." --type=full

# Validate implementation
/agoy.spec.validate --spec-file="..." --impl-files="..."
```

---

**Last Updated:** October 30, 2025  
**Version:** 2.0.0  
**Status:** ✅ Production Ready
