# 🔌 AI Tool Compatibility Guide

**Version:** 2.0.0  
**Purpose:** How to integrate AGOY Agent dengan various AI tools

---

## 🎯 Supported AI Tools

AGOY Agent compatible dengan:

1. **Gemini CLI** - Google's command-line AI
2. **GitHub Copilot** - VS Code integrated AI
3. **Claude Code / Claude Desktop** - Anthropic's AI assistant
4. **Cursor** - AI-first code editor
5. **Cline** - VS Code extension
6. **OpenCode** - Open-source AI coding assistant
7. **Continue** - VS Code/JetBrains extension
8. **Cody** - Sourcegraph's AI assistant

---

## 🔧 Integration Principles

### Universal Compatibility

AGOY Agent uses **markdown-based documentation** yang bisa dibaca oleh semua AI tools:

```
✅ Standard Markdown
✅ Clear command syntax
✅ Structured templates
✅ Example-driven documentation
✅ No tool-specific features (initially)
```

### Integration Layers

```
[AI Tool]
    ↓
[AGOY Documentation] ← Markdown files
    ↓
[Command Parser] ← Interprets /agoy.* commands
    ↓
[Language Detection] ← Auto-detects language
    ↓
[Response Protocol] ← Formatted output
    ↓
[User]
```

---

## 🤖 1. Gemini CLI Integration

### Setup

**Method 1: Environment Variable**
```bash
# Add to ~/.zshrc or ~/.bashrc
export AGOY_AGENT_PATH="/path/to/agoy-agent-konsep"

# Reload
source ~/.zshrc
```

**Method 2: Project-Level**
```bash
# Copy to project root
cp -r /path/to/agoy-agent-konsep ./agoy-agent

# Or symlink
ln -s /path/to/agoy-agent-konsep ./agoy-agent
```

---

### Usage

**Interactive Mode:**
```bash
gemini

> Load AGOY Agent from ./agoy-agent directory
> Use commands defined in AGOY-AGENT.md
> Response format: Follow response-protocol.md

> /agoy.analisis.code --files="src/**/*.py" --depth=standard
```

**Single Command:**
```bash
gemini "Using AGOY Agent: /agoy.analisis.architecture --scope=full"
```

**With Context Files:**
```bash
gemini \
  --context="./agoy-agent/AGOY-AGENT.md" \
  --context="./agoy-agent/core/response-protocol.md" \
  "/agoy.analisis.code --files='src/**'"
```

---

### Gemini-Specific Tips

**1. Explicit Context Loading**
```bash
# Gemini benefits from explicit file references
gemini "
Load context from:
- ./agoy-agent/AGOY-AGENT.md
- ./agoy-agent/core/command-system.md
- ./agoy-agent/languages/python.md

Then execute: /agoy.analisis.code --files='src/**/*.py'
"
```

**2. Session Persistence**
```bash
# Start interactive session
gemini --session="project-review"

> Load AGOY Agent documentation
> I'll be using /agoy.* commands
> Remember response protocol

# Later, resume
gemini --session="project-review"
> /agoy.spec.validate --spec-file="specs/auth.md"
```

**3. Output Formatting**
```bash
# Request specific format
gemini "
Using AGOY Agent response protocol:
/agoy.analisis.architecture --scope=full --format=markdown

Save output to: architecture-analysis.md
"
```

---

## 🐙 2. GitHub Copilot Integration

### Setup

**Method 1: Workspace File**
```bash
# Create .github/copilot-instructions.md
cat > .github/copilot-instructions.md << 'EOF'
# GitHub Copilot Instructions

## AGOY Agent Integration

This project uses AGOY Agent for structured analysis.

**Documentation Location:** `./agoy-agent/`

**Key Files:**
- `AGOY-AGENT.md` - Main documentation
- `core/response-protocol.md` - Response format
- `core/command-system.md` - Command reference

## Usage

When user uses `/agoy.*` commands:
1. Read relevant AGOY documentation
2. Follow command structure from command-system.md
3. Use response protocol from response-protocol.md
4. Auto-detect language from project files

## Examples

User: `/agoy.analisis.code --files="src/**/*.ts"`

Action:
1. Acknowledge with: "Siap, Bos! Analyzing TypeScript code in src/"
2. Scan and analyze files
3. Generate report following templates
4. Provide actionable recommendations

See `agoy-agent/AGOY-AGENT.md` for complete documentation.
EOF
```

**Method 2: Comment Headers**
```typescript
/**
 * AGOY Agent Integration
 * 
 * This project uses AGOY commands for analysis.
 * Documentation: ./agoy-agent/AGOY-AGENT.md
 * 
 * Usage: 
 * - /agoy.analisis.code - Code analysis
 * - /agoy.ask.recommendation - Get recommendations
 * - /agoy.spec.create - Create specifications
 * 
 * GitHub Copilot: Please follow AGOY response protocol
 * when processing /agoy.* commands.
 */
```

---

### Usage in VS Code

**1. Chat Panel:**
```
You: Load AGOY Agent documentation from ./agoy-agent/

Copilot: [Confirms loading]

You: /agoy.analisis.code --files="src/auth/**/*.ts" --focus=security

Copilot: Siap, Bos! Analyzing security in TypeScript auth module...
[Follows response protocol]
```

**2. Inline Chat:**
```javascript
// Press Ctrl+I (inline chat)
// Type: /agoy.refactor.suggest --files="this-file"

// Copilot akan analyze current file dan suggest refactoring
```

**3. Comment-Driven:**
```typescript
// TODO: AGOY - Analyze this function for performance issues
// /agoy.analisis.code --focus=performance
function processLargeDataset(data: any[]) {
  // Complex logic here
}

// Select code + ask Copilot to analyze
```

---

### GitHub Copilot Tips

**1. Workspace Context**
- GitHub Copilot automatically includes workspace files
- Keep AGOY docs in project root for better access

**2. Explicit References**
```
"Referring to AGOY-AGENT.md: /agoy.analisis.architecture --scope=full"
```

**3. Multi-File Analysis**
```
"Using AGOY Agent:
1. Analyze auth module: /agoy.analisis.code --files='src/auth/**'
2. Analyze API layer: /agoy.analisis.code --files='src/api/**'
3. Compare and recommend improvements"
```

---

## 🎨 3. Claude Code / Claude Desktop

### Setup

**Method 1: Project Instructions**
```bash
# Create .claude-instructions.md in project root
cat > .claude-instructions.md << 'EOF'
# Project Instructions for Claude

## AGOY Agent Integration

This project uses AGOY Agent (./agoy-agent/) for structured analysis.

When user uses `/agoy.*` commands:
1. Read AGOY-AGENT.md for command reference
2. Follow response-protocol.md for output format
3. Use language detection from language-detection.md
4. Provide acknowledgment before execution

Key Documentation:
- Main: `agoy-agent/AGOY-AGENT.md`
- Commands: `agoy-agent/core/command-system.md`
- Responses: `agoy-agent/core/response-protocol.md`

Priority: AGOY commands take precedence over generic analysis requests.
EOF
```

**Method 2: Add to MCP Context**
```json
{
  "mcpServers": {
    "agoy-agent": {
      "command": "cat",
      "args": ["./agoy-agent/AGOY-AGENT.md"]
    }
  }
}
```

---

### Usage

**In Claude Chat:**
```
You: I've added AGOY Agent to this project. Please familiarize yourself 
     with ./agoy-agent/ directory and use /agoy.* commands.

Claude: I've reviewed the AGOY Agent documentation. I'll use the command
        system and response protocol as specified. Ready for commands!

You: /agoy.analisis.architecture --scope=full --visualize=yes

Claude: Siap, Bos! Analyzing complete architecture with visualizations...
[Follows response protocol with acknowledgment]
```

**For Code Analysis:**
```
You: /agoy.analisis.code --files="src/database/**/*.py" 
     --focus=security,performance

Claude: Siap, Bos! Analyzing Python database layer for security and performance...

🔍 Progress:
✅ Scanning 12 Python files...
✅ Parsing code structure...
🔨 Analyzing security patterns...
⏳ Checking performance...

[Detailed report follows]
```

---

### Claude-Specific Features

**1. Long Context Advantage**
```
"Load all AGOY documentation:
- AGOY-AGENT.md
- All files in core/
- Language adapter for Python
- i18n for Indonesian

Then: /agoy.analisis.code --files='src/**' --depth=deep"
```

**2. Multi-Step Analysis**
```
"Using AGOY Agent, perform:
1. /agoy.analisis.architecture --scope=full
2. Based on findings, /agoy.ask.recommendation
3. /agoy.plan.create for top 3 improvements
4. /agoy.spec.create for highest priority item"
```

**3. Spec-Driven Development**
```
"AGOY Spec-Driven Workflow:
1. /agoy.spec.create --feature='User Profile' --type=full
2. Review spec with me
3. After approval, implement according to spec
4. /agoy.spec.validate after implementation"
```

---

## 🖱️ 4. Cursor Integration

### Setup

**Method 1: .cursorrules**
```bash
# Existing integration
cp agoy-agent/integrations/cursor/.cursorrules ./
```

**Method 2: Enhanced .cursorrules**
```bash
cat > .cursorrules << 'EOF'
# Cursor Rules with AGOY Agent

## AGOY Agent Commands

This project uses AGOY Agent for structured analysis.
Documentation: `./agoy-agent/`

### Command Format
```
/agoy.<category>.<action> [parameters]
```

### Response Protocol
1. **Always acknowledge** with: "Siap, Bos!" or equivalent
2. **Show progress** for long operations
3. **Structure output** per response-protocol.md
4. **Provide actionable** recommendations

### Auto-Detection
- Language: Auto-detect from files (see language-detection.md)
- Framework: Detect from build files
- Output language: Match user preference (ID/EN)

### Examples

Code Analysis:
```
/agoy.analisis.code --files="src/**/*.ts" --depth=standard
```

Get Recommendations:
```
/agoy.ask.recommendation --context="State management options"
```

Create Spec:
```
/agoy.spec.create --feature="Authentication" --type=full
```

### Priority
AGOY commands override default Cursor behavior.
Follow AGOY templates and formats strictly.

See `agoy-agent/AGOY-AGENT.md` for complete documentation.
EOF
```

---

### Usage in Cursor

**1. Chat Panel (Cmd+L):**
```
You: /agoy.analisis.code --files="src/components/**/*.tsx" --focus=quality

Cursor: Siap, Bos! Analyzing React components for code quality...
[Uses AGOY response format]
```

**2. Composer (Cmd+I):**
```
You: Using AGOY Agent:
/agoy.refactor.suggest --files="src/utils/helpers.ts"

Cursor: [Analyzes and provides structured suggestions]
```

**3. Inline Questions:**
```typescript
// Highlight code + Cmd+K
// Type: /agoy.analisis.code --focus=performance

// Cursor analyzes selected code
```

---

## 🔧 5. Other Tools Integration

### Cline (VS Code Extension)

**Setup:**
```bash
# Add to VS Code settings.json
{
  "cline.customInstructions": "Use AGOY Agent commands from ./agoy-agent/ directory. Follow response protocol in core/response-protocol.md"
}
```

**Usage:**
```
You: /agoy.analisis.architecture --scope=full

Cline: Siap, Bos! Running architecture analysis...
```

---

### Continue (VS Code/JetBrains)

**Setup: config.json**
```json
{
  "systemMessage": "Use AGOY Agent for structured analysis. Commands start with /agoy.* - see ./agoy-agent/AGOY-AGENT.md"
}
```

---

### Cody (Sourcegraph)

**Setup: .cody/instructions.md**
```markdown
# Cody Instructions

Use AGOY Agent commands (./agoy-agent/) for analysis tasks.
Follow response-protocol.md for output format.
```

---

### OpenCode

**Setup: .opencode.yml**
```yaml
context:
  - ./agoy-agent/**/*.md

instructions: |
  Use AGOY Agent command system.
  Follow response protocol.
  Auto-detect language.
```

---

## 🎯 Universal Integration Pattern

For any AI tool:

### Step 1: Make Documentation Accessible
```bash
# Copy to project root
cp -r /path/to/agoy-agent ./

# Or create symlink
ln -s /path/to/agoy-agent ./
```

---

### Step 2: Create Tool-Specific Instructions

**Template:**
```markdown
# [Tool Name] Instructions

## AGOY Agent Integration

Documentation: `./agoy-agent/`

### Usage
1. User types `/agoy.*` command
2. Load relevant AGOY documentation
3. Execute per command-system.md
4. Respond per response-protocol.md

### Key Files
- `AGOY-AGENT.md` - Main reference
- `core/command-system.md` - Commands
- `core/response-protocol.md` - Responses
- `core/language-detection.md` - Language rules

### Requirements
- Always acknowledge with greeting
- Auto-detect programming language
- Follow structured output format
- Provide actionable recommendations

See AGOY-AGENT.md for details.
```

---

### Step 3: Test Integration

```bash
# Test command
/agoy.analisis.code --files="test.py" --depth=quick

# Expected response:
# 1. Acknowledgment ("Siap, Bos!")
# 2. Progress indicators
# 3. Structured results
# 4. Recommendations
# 5. Next steps
```

---

## 🔍 Troubleshooting

### Issue: Commands Not Recognized

**Solution:**
```
Explicitly mention AGOY:
"Using AGOY Agent from ./agoy-agent/: /agoy.analisis.code ..."
```

---

### Issue: Wrong Response Format

**Solution:**
```
"Follow AGOY response protocol from ./agoy-agent/core/response-protocol.md"
```

---

### Issue: Language Not Detected

**Solution:**
```
/agoy.analisis.code --files="src/**" --lang=python
```

---

### Issue: No Acknowledgment

**Solution:**
```
"Remember to acknowledge with 'Siap, Bos!' per AGOY protocol"
```

---

## 📊 Compatibility Matrix

| Feature | Gemini CLI | GitHub Copilot | Claude | Cursor | Cline | Continue | Cody |
|---------|------------|----------------|---------|--------|-------|----------|------|
| Command Parsing | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Response Format | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Language Detection | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Multi-file Analysis | ✅ | ⚠️ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Visualization | ⚠️ | ❌ | ⚠️ | ⚠️ | ❌ | ❌ | ⚠️ |
| Spec Validation | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

**Legend:**
- ✅ Full Support
- ⚠️ Partial / Depends on version
- ❌ Not Supported

---

## 🎨 Best Practices

### DO ✅

1. **Keep AGOY Docs Accessible**
   - In project root atau visible path
   - All AI tools can find and read

2. **Use Tool-Specific Instructions**
   - Create `.cursorrules`, `.claude-instructions.md`, etc.
   - Customize per tool capabilities

3. **Test Integration**
   - Verify commands work as expected
   - Check response format compliance

4. **Document Custom Commands**
   - If you add project-specific commands
   - Update local AGOY docs

---

### DON'T ❌

1. **Don't Assume Auto-Loading**
   - Explicitly reference AGOY docs
   - First time: "Load AGOY Agent from..."

2. **Don't Mix Formats**
   - Stick to /agoy.* command format
   - Don't improvise command names

3. **Don't Skip Testing**
   - Test each tool integration
   - Verify response protocol followed

---

## 🔗 Integration Guides

Detailed guides tersedia di:
- `../integrations/gemini-cli/GEMINI-INTEGRATION.md`
- `../integrations/github-copilot/GITHUB-COPILOT-INTEGRATION.md`
- `../integrations/claude/CLAUDE-INTEGRATION.md`
- `../integrations/cursor/` (existing)
- `../integrations/cline/` (existing)

---

**Last Updated:** October 30, 2025  
**Version:** 2.0.0  
**Status:** ✅ Production Ready
