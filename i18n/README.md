# 🌍 AGOY Agent Internationalization (i18n)

**Version:** 2.0.0  
**Purpose:** Multilingual response templates and translation system for AGOY Agent

---

## 📁 File Structure

```
i18n/
├── README.md                    # This file - i18n system documentation
├── agents_templates.json        # ✅ ACTIVE - Loaded by generator
├── en.md                        # 📖 REFERENCE - English templates
├── id.md                        # 📖 REFERENCE - Indonesian templates
├── es.md                        # 📖 REFERENCE - Spanish templates
└── ja.md                        # 📖 REFERENCE - Japanese templates
```

---

## 🎯 File Purpose

### `agents_templates.json` ✅ ACTIVE

**Status:** Actively loaded by `generator.py`  
**Purpose:** Machine-readable template data for AGOY generator

**Used By:**
- `src/agoy/generator.py` (line 957)
- Loaded via `_load_templates_json()` method

**Contains:**
- Setup commands per language (en, id, es, ja)
- Language-specific section headers
- Acknowledgment phrases
- Commands per programming language

**Format:** JSON (structured key-value pairs)

---

### `en.md`, `id.md`, `es.md`, `ja.md` 📖 REFERENCE

**Status:** Documentation/Reference only (NOT loaded by code)  
**Purpose:** Human-readable templates for contributors and AI agents

**Contains:**
- Acknowledgment phrases (formal/casual/professional)
- Command name translations
- Template translations (headers, priorities, status, severity)
- Response templates (Code Analysis, Recommendation, Clarification)
- Progress indicators
- Common phrases
- Usage examples
- Quality standards

**Format:** Markdown (human-readable, with examples)

**Note:** These files serve as:
1. **Documentation** for developers to understand response patterns
2. **Reference** for AI agents to understand tone and style
3. **Source of truth** for maintaining consistent translations

---

## 🌐 Supported Languages

| Code | Language | Region | File | Status |
|------|----------|--------|------|--------|
| `en` | English | Global | `en.md` | ✅ Complete |
| `id` | Indonesian | Indonesia | `id.md` | ✅ Complete |
| `es` | Spanish | Global (LATAM & Spain) | `es.md` | ✅ Complete |
| `ja` | Japanese | Japan | `ja.md` | ✅ Complete |

---

## 🔧 How It Works

### For Generator (Python Code)

```python
# generator.py loads only JSON
templates_file = self.i18n_path / "agents_templates.json"
with open(templates_file, "r", encoding="utf-8") as f:
    templates = json.load(f)
```

**Used for:**
- Generating AGENTS.md with language-specific commands
- Setting up projects with correct setup instructions
- Providing localized error messages

---

### For AI Agents (Markdown Reference)

AI agents (like GitHub Copilot, Claude, Cursor, etc.) use `.md` files as reference to understand:

1. **Tone & Style**
   - Formal vs casual vs professional
   - Cultural appropriateness
   - Technical terminology conventions

2. **Response Patterns**
   - How to structure code analysis
   - How to provide recommendations
   - When and how to ask for clarification

3. **Examples**
   - Real-world usage scenarios
   - Expected input/output format
   - Best practices

---

## 📝 Usage Guidelines

### CLI Parameter

```bash
# English (default)
./agoy-cli.py --ui-lang=en

# Indonesian
./agoy-cli.py --ui-lang=id

# Spanish
./agoy-cli.py --ui-lang=es

# Japanese
./agoy-cli.py --ui-lang=ja
```

### In Code

```python
from agoy.generator import AgoyGenerator

generator = AgoyGenerator()
templates = generator._load_templates_json()

# Access language-specific data
en_header = templates["en"]["header"]
id_setup = templates["id"]["setup_section"]
es_commands = templates["es"]["commands"]
ja_acknowledgment = templates["ja"]["acknowledgment_intro"]
```

---

## 🎨 Response Tone by Language

### English (`en`)
- **Default:** Professional
- **Acknowledgment:** "Acknowledged." "Processing request."
- **Tone:** Clear, concise, technical
- **Example:** "Acknowledged. Analyzing Python code in src/"

### Indonesian (`id`)
- **Default:** Formal
- **Acknowledgment:** "Siap, Bos!" "Baik, Boss!"
- **Tone:** Friendly but professional
- **Example:** "Siap, Bos! Menganalisis kode Python di src/"

### Spanish (`es`)
- **Default:** Formal
- **Acknowledgment:** "¡Entendido, Jefe!" "¡A la orden!"
- **Tone:** Professional with warmth
- **Example:** "¡Entendido, Jefe! Analizando código Python en src/"

### Japanese (`ja`)
- **Default:** Formal (Keigo)
- **Acknowledgment:** "了解しました！" "承知いたしました！"
- **Tone:** Polite, respectful, professional
- **Example:** "了解しました！src/のPythonコードを分析しています"

---

## 🔄 Adding New Languages

To add a new language (e.g., French `fr`):

### Step 1: Create `fr.md`

```markdown
# 🇫🇷 Français - AGOY Agent

**Version:** 2.0.0  
**Language Code:** fr  
**Region:** Global (France, Canada, etc.)

[... follow structure of en.md ...]
```

### Step 2: Update `agents_templates.json`

```json
{
  "fr": {
    "header": "# AGOY Agent - Assistant de Développement Adaptatif Multi-langues",
    "acknowledgment_section": "## Protocole de Réponse",
    "acknowledgment_intro": "AGOY Agent utilise des phrases de réponse dynamiques et adaptatives:",
    // ... etc
  }
}
```

### Step 3: Update CLI

Add to `PROG_LANG_OPTIONS` in `cli.py`:

```python
UI_LANG_OPTIONS = {
    "1": ("en", "English"),
    "2": ("id", "Indonesian"),
    "3": ("es", "Spanish"),
    "4": ("ja", "Japanese"),
    "5": ("fr", "French"),  # NEW
}
```

### Step 4: Test

```bash
./agoy-cli.py --ui-lang=fr
```

---

## 📚 Template Structure

All language files (`*.md`) follow this structure:

1. **Header** - Version, language code, region, disclaimer
2. **Acknowledgments** - Formal, casual, professional styles
3. **Command Names** - Category translations
4. **Template Translations** - Headers, priorities, status, severity
5. **Response Templates** - Code Analysis, Recommendation, Clarification
6. **Progress Indicators** - Emoji-based status messages
7. **Common Phrases** - Analysis, recommendations, actions, quality
8. **Examples** - 3 detailed usage scenarios
9. **Usage Guidelines** - When to use, command flexibility
10. **Quality Standards** - Tone, accuracy, clarity requirements
11. **Related Files** - Cross-references

---

## 🎯 Quality Standards

All translations must maintain:

### Technical Accuracy
- Correct terminology
- Consistent technical terms
- Proper use of programming concepts

### Cultural Appropriateness
- Respectful tone
- Natural phrasing
- Culturally sensitive examples

### Consistency
- Same structure across all languages
- Parallel sections
- Equivalent content depth

### Completeness
- All sections translated
- All examples provided
- No missing content

---

## 🔗 Integration Points

### Generator
- Loads `agents_templates.json`
- Generates `AGENTS.md` with language-specific content
- Creates project structure with localized commands

### CLI
- Reads `--ui-lang` parameter
- Selects appropriate language
- Displays localized messages

### AI Agents
- Reference `.md` files for tone and style
- Follow response patterns
- Maintain consistency

---

## 📊 Current Status

| Component | Status | Notes |
|-----------|--------|-------|
| `agents_templates.json` | ✅ Complete | 4 languages (en, id, es, ja) |
| `en.md` | ✅ Complete | English reference templates |
| `id.md` | ✅ Complete | Indonesian reference templates |
| `es.md` | ✅ Complete | Spanish reference templates |
| `ja.md` | ✅ Complete | Japanese reference templates |
| Generator integration | ✅ Working | Loads JSON correctly |
| CLI integration | ⏳ Partial | Needs UI language selection |

---

## 🚀 Next Steps

1. **Enhance CLI** - Add interactive language selection
2. **Add More Languages** - French, German, Portuguese, etc.
3. **Dynamic Loading** - Load markdown files at runtime (optional)
4. **Validation Tool** - Check translation completeness
5. **Documentation** - Add translation guidelines for contributors

---

## 🤝 Contributing

### Adding Translations

1. Copy `en.md` as template
2. Translate all sections maintaining structure
3. Add to `agents_templates.json`
4. Test with CLI
5. Submit PR

### Translation Guidelines

- Keep technical terms in English when appropriate
- Maintain consistent tone per language
- Provide culturally appropriate examples
- Test with native speakers
- Follow existing structure exactly

---

## 📖 References

- **Response Protocol:** `../core/response-protocol.md`
- **Command System:** `../core/command-system.md`
- **Language Detection:** `../core/language-detection.md`

---

**Last Updated:** October 30, 2025  
**Version:** 2.0.0  
**Status:** ✅ Production Ready
