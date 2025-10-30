# OpenCode Integration Guide

AGOY Agent integration for OpenCode - a terminal-based AI coding assistant.

## Overview

OpenCode is a powerful CLI tool that brings AI assistance directly into your terminal workflow. This integration focuses on the industry-standard **AGENTS.md** file, which OpenCode (and 20k+ other projects) use as the primary source of agent instructions.

## What's New in v2.2.0

**Simplified Configuration:** We've removed unnecessary `model`, `small_model`, and `provider` fields from `opencode.json`. OpenCode handles provider configuration through its own settings, so we focus purely on **documentation-centric** integration.

**AGENTS.md First:** All integrations now generate a localized `AGENTS.md` file with:
- Language-specific acknowledgment phrases
- Programming language commands (setup, run, test)
- AGOY philosophy and code style guidelines
- Integration notes for AI tools

## Generated Files

- `AGENTS.md` - **Primary file** (industry standard for AI coding agents)
- `opencode.json` - Minimal OpenCode configuration pointing to AGENTS.md
- `agoy-agent/` - Full documentation bundle (optional with `--skip-docs`)

## Simplified Configuration Structure

The new minimal `opencode.json` includes:

### Key Fields

- **`$schema`**: JSON schema URL for validation
- **`instructions`**: Points to `AGENTS.md` (primary) and optional supplementary docs
- **`permissions`**: Fine-grained read/write/execute permissions
- **`tools`**: Enabled capabilities (web-search, execute-command, edit-file)
- **`modes`**: Different operational contexts (build, plan) with tailored instructions
- **`agent_note`**: Quick reference summary
- **`keybinds`**: Custom keyboard shortcuts

**Removed in v2.2.0:** `model`, `small_model`, `provider` sections - OpenCode handles these via its own settings/CLI flags.

### Example Simplified Configuration

```json
{
  "$schema": "https://opencode.ai/config.json",
  "instructions": [
    "AGENTS.md",
    "agoy-agent/AGOY-AGENT.md"
  ],
  "permissions": {
    "read": ["*"],
    "write": ["*"],
    "execute": {
      "git *": "allow",
      "npm install": "ask",
      "pip install": "ask",
      "*": "ask"
    }
  },
  "tools": ["web-search", "execute-command", "edit-file"],
  "modes": {
    "build": {
      "description": "Development mode with full context",
      "instructions": ["AGENTS.md", "agoy-agent/templates/code-analysis-report.md"]
    },
    "plan": {
      "description": "Planning mode for architecture",
      "instructions": ["AGENTS.md", "agoy-agent/templates/architecture-analysis-report.md"]
    }
  },
  "agent_note": "AGOY Agent | Langs: kotlin, python | Output: id | Ack: Siap, Bos!",
  "keybinds": {
    "leader": "ctrl+x",
    "agent_cycle": "tab"
  }
}
```

## AGENTS.md Structure

The generated `AGENTS.md` file follows the industry-standard format (see [agents.md](https://agents.md/)) and includes:

1. **Header** - Project title and description (localized)
2. **Acknowledgment Protocol** - Response phrases in selected language
3. **Setup Commands** - Installation and initialization steps per programming language
4. **Programming Language Sections** - Specific commands (setup, run, test, build) for each selected language
5. **Code Style & Philosophy** - AGOY principles and conventions
6. **Testing Instructions** - How to run tests
7. **Integration Notes** - List of compatible AI tools

### Example AGENTS.md (Indonesian + Kotlin)

```markdown
# AGOY Agent - Asisten Pengembangan Adaptif Multi-bahasa

## Protokol Respon
AGOY Agent menggunakan frasa respon yang dinamis dan adaptif:

**Kasual:** siap bos, siap komandan, oke bos
**Formal:** siap, tuan, baik, pak
**Technical:** understood, processing, executing

## Perintah Setup
Untuk memulai development dengan proyek ini:

### Kotlin

\```bash
# Setup
gradle wrapper --gradle-version 8.5
./gradlew build

# Run
./gradlew run

# Test
./gradlew test
\```

## Gaya Kode & Filosofi AGOY

- **Adaptif:** Sesuaikan gaya kode dengan konvensi bahasa pemrograman yang digunakan
- **Responsif:** Tanggapi dengan konteks yang tepat dan relevan
- **Konsisten:** Pertahankan pola yang sudah ada dalam codebase
- **Jelas:** Prioritaskan keterbacaan daripada kepintaran berlebihan

## Instruksi Testing
Jalankan test sebelum commit:

## Catatan Integrasi AI Tools
File ini digunakan oleh berbagai AI coding tools:

- OpenCode, Cursor, VS Code Copilot
- Claude Desktop, Cline, Continue
- Gemini CLI, Cody, dan tools lainnya

AGOY Agent dirancang untuk bekerja seamless dengan semua tools di atas.
```