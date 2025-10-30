# 🔌 AI Tool Compatibility Guide

**Version:** 2.3.0  
**Purpose:** Universal integration with AI coding assistants

---

## 🎯 Supported AI Tools (2025)

AGOY Agent works with:

| Tool | Platform | Integration |
|------|----------|-------------|
| **GitHub Copilot** | VS Code, JetBrains | ✅ Native |
| **Claude Desktop/Code** | Desktop app | ✅ Native |
| **Cursor** | Editor | ✅ Native |
| **Cline** | VS Code | ✅ Extension |
| **Continue** | VS Code, JetBrains | ✅ Extension |
| **Windsurf** | Editor | ✅ Native |
| **Cody** | VS Code | ✅ Extension |
| **Gemini** | CLI, API | ✅ API |
| **Any AI with file access** | Various | ✅ Universal |

**Key:** All tools can read `AGENTS.md` + `agoy-agent/` folder automatically.

---

## 🔧 Integration Principle

**Universal Markdown Approach:**
- ✅ Standard Markdown files (readable by ALL AI tools)
- ✅ Clear command syntax (`/agoy.*`)
- ✅ Structured templates
- ✅ No tool-specific dependencies

**How It Works:**
```
User → AI Tool → Reads AGENTS.md & agoy-agent/ → Interprets /agoy.* commands → Structured Response
```

---

## 🚀 Quick Start

### 1. Generate Bundle

```bash
python agoy-cli.py init
```

**Output:**
```
AGENTS.md              # Main agent instructions
agoy-agent/
  ├── core/            # Command & response protocols
  ├── languages/       # Language-specific guides
  └── templates/       # Report templates
```

### 2. Verify Integration

Ask your AI tool:

> *"Can you read AGENTS.md and list the available /agoy commands?"*

**Expected response should include:**
- `/agoy.audit` - Comprehensive code analysis
- `/agoy.review` - Code review with suggestions
- `/agoy.spec` - Generate specifications
- `/agoy.test` - Test analysis & generation
- etc.

### 3. Start Using Commands

```
User: /agoy.audit
AI: [Reads AGENTS.md → Executes comprehensive analysis → Returns structured report]

User: /agoy.spec "add user authentication feature"
AI: [Uses spec-template.md → Generates detailed specification]
```

---

## 💡 Best Practices

| Practice | Description |
|----------|-------------|
| **✅ Keep documentation updated** | Regenerate bundle when templates change |
| **✅ Use standard commands** | Stick to `/agoy.*` format for consistency |
| **✅ Provide context** | Add `--files` or `--scope` parameters when needed |
| **✅ Verify responses** | Check that AI follows response-protocol.md format |
| **❌ Don't modify generated files** | Edit source templates instead, then regenerate |
| **❌ Don't rely on tool-specific features** | Keep prompts universal for portability |

---

## 🔍 Troubleshooting

| Issue | Solution |
|-------|----------|
| **AI doesn't recognize commands** | Confirm `AGENTS.md` is in project root or workspace |
| **Wrong language detected** | Check file extensions match `language-detection.md` |
| **Inconsistent responses** | Remind AI to follow `response-protocol.md` |
| **Missing templates** | Run `python agoy-cli.py init` to regenerate bundle |

---

## 📚 Related Documentation

- **[Command System](command-system.md)** - Complete command reference
- **[Response Protocol](response-protocol.md)** - Response format specifications
- **[Language Detection](language-detection.md)** - Auto-detection rules
- **[CLI Usage](../README.md)** - Bundle generation options

---

**Last Updated:** 2025 (v2.3.0)
