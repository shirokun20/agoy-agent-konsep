#!/usr/bin/env python3
"""AGOY CLI (v2.1.0)

Clean minimal implementation replacing corrupted prior file.
Features:
 - Interactive & flag (non-interactive) modes
 - Auto copy documentation bundle (agoy-agent/)
 - Generate per-tool integration files
 - Enriched OpenCode config (JSON)
 - Dry-run support & basic integrity check
"""

import os
import sys
import shutil
import json
import argparse
from pathlib import Path

AGOY_VERSION = "2.2.0"  # Simplified config + AGENTS.md generation


def banner():
    return f"AGOY Agent Integration Generator v{AGOY_VERSION}"


def log(msg: str):
    print(f"[AGOY] {msg}")


def ack(lang: str) -> str:
    return {
        'id': 'Siap, Bos!', 'en': 'Acknowledged.', 'es': '¡Entendido!', 'ja': '了解しました！'
    }.get(lang, 'Acknowledged.')


def write_file(path: Path, content: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf-8')
    log(f"Created {path}")


def load_agents_templates():
    """Load i18n templates for AGENTS.md generation"""
    try:
        template_path = Path.cwd() / 'i18n' / 'agents_templates.json'
        with open(template_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        log(f"Warn: Could not load agents templates: {e}")
        return None


def gen_agents_md(lang: str, pls: list, templates: dict = None) -> str:
    """Generate AGENTS.md content based on language and programming languages"""
    if not templates:
        templates = load_agents_templates()
    if not templates:
        return "# AGOY Agent\n\nDocumentation templates not found."
    
    t = templates.get(lang, templates['en'])
    cmds = templates.get('commands', {})
    
    # Acknowledgments from i18n
    ack_map = {
        'id': {'casual': ['siap bos', 'siap komandan', 'oke bos'], 
               'formal': ['siap, tuan', 'baik, pak'], 
               'technical': ['understood', 'processing', 'executing']},
        'en': {'casual': ['roger that', 'got it', 'on it'], 
               'formal': ['acknowledged', 'affirmative', 'confirmed'], 
               'technical': ['processing', 'executing', 'running']},
        'es': {'casual': ['entendido jefe', 'vale', 'ok'], 
               'formal': ['afirmativo', 'confirmado'], 
               'technical': ['procesando', 'ejecutando']},
        'ja': {'casual': ['了解です', 'わかりました', 'やります'], 
               'formal': ['承知しました', '確認しました'], 
               'technical': ['処理中', '実行中']}
    }
    
    acks = ack_map.get(lang, ack_map['en'])
    
    # Build content
    content = [
        t['header'],
        "",
        t['acknowledgment_section'],
        t['acknowledgment_intro'],
        "",
        f"{t['acknowledgment_casual']} {', '.join(acks['casual'])}",
        f"{t['acknowledgment_formal']} {', '.join(acks['formal'])}",
        f"{t['acknowledgment_technical']} {', '.join(acks['technical'])}",
        "",
        t['setup_section'],
        t['setup_intro'],
        ""
    ]
    
    # Add commands for each programming language
    for pl in pls:
        if pl in cmds:
            content.append(f"### {pl.capitalize()}")
            content.append("")
            content.append("```bash")
            content.append(f"# Setup")
            content.append(cmds[pl]['setup'])
            content.append("")
            content.append(f"# Run")
            content.append(cmds[pl]['run'])
            content.append("")
            content.append(f"# Test")
            content.append(cmds[pl]['test'])
            content.append("```")
            content.append("")
    
    # Style section
    content.extend([
        t['style_section'],
        ""
    ])
    for principle in t['style_principles']:
        content.append(f"- {principle}")
    content.append("")
    
    # Test section
    content.extend([
        t['test_section'],
        t['test_intro'],
        ""
    ])
    
    # Integration section
    content.extend([
        t['integration_section'],
        t['integration_intro'],
        ""
    ])
    for tool in t['integration_tools']:
        content.append(f"- {tool}")
    content.append("")
    content.append(t['integration_note'])
    content.append("")
    
    return '\n'.join(content)


def copy_docs(target: Path, force: bool = False):
    src_root = Path.cwd()
    dest_root = target / 'agoy-agent'
    dest_root.mkdir(parents=True, exist_ok=True)
    items = ['AGOY-AGENT.md', 'core', 'languages', 'i18n', 'templates', 'examples', 'integrations']
    copied = []
    for name in items:
        src = src_root / name
        if not src.exists():
            continue
        dest = dest_root / name
        try:
            if src.is_file():
                if dest.exists() and not force: continue
                shutil.copy2(src, dest); copied.append(str(dest))
            else:
                if dest.exists() and force:
                    shutil.rmtree(dest)
                if not dest.exists():
                    shutil.copytree(src, dest); copied.append(str(dest))
        except Exception as e:
            log(f"Warn copy {src} -> {dest}: {e}")
    log(f"Docs copied ({len(copied)})" if copied else "Docs already present")
    return copied


# Generators ---------------------------------------------------------------
def gen_gemini(lang, pls):
    return f"""# Gemini CLI (AGOY)\nLangs: {', '.join(pls)}\nOutput: {lang}\nAck: {ack(lang)}\nDocs: ./agoy-agent/\n"""


def gen_copilot(lang, pls):
    return f"""# GitHub Copilot (AGOY)\nAck: {ack(lang)} Output: {lang}\nUse /agoy.* with --ui-lang={lang}\nDocs: ./agoy-agent/\n"""


def gen_cursor(lang, pls):
    return f"""# Cursor Rules (AGOY)\nLangs: {', '.join(pls)} Output: {lang} Ack: {ack(lang)}\nDocs: ./agoy-agent/\n"""


def gen_claude(lang, pls):
    return f"""# Claude Code (AGOY)\nAck: {ack(lang)} Output: {lang} Docs: ./agoy-agent/\n"""


def gen_cline(lang, pls):
    return f"""# Cline Instructions (AGOY)\nAck: {ack(lang)} Output: {lang} Docs: ./agoy-agent/\n"""


def gen_continue(lang, pls):
    return json.dumps({
        "systemMessage": f"Use AGOY Agent (./agoy-agent). Langs: {', '.join(pls)} Output: {lang} Ack: {ack(lang)}",
        "contextProviders": [{"name": "file", "params": {"include": ["agoy-agent/**/*.md"]}}],
        "slashCommands": [
            {"name": "agoy-analyze", "description": "Code analysis", "prompt": f"/agoy.analisis.code --files='${{input}}' --ui-lang={lang}"},
            {"name": "agoy-arch", "description": "Architecture", "prompt": f"/agoy.analisis.architecture --scope=full --ui-lang={lang}"}
        ]
    }, indent=2)


def gen_opencode(lang, pls):
    """Simplified OpenCode config focusing on AGENTS.md"""
    cfg = {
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
        "agent_note": f"AGOY Agent | Langs: {', '.join(pls)} | Output: {lang} | Ack: {ack(lang)}",
        "keybinds": {
            "leader": "ctrl+x",
            "agent_cycle": "tab"
        }
    }
    return json.dumps(cfg, indent=2)


def gen_cody(lang, pls):
    return f"""# Cody (AGOY)\nAck: {ack(lang)} Output: {lang}\nDocs: ./agoy-agent/\n"""


GEN_MAP = {
    'gemini-cli': (gen_gemini, '.gemini-instructions.md'),
    'github-copilot': (gen_copilot, '.github/copilot-instructions.md'),
    'cursor': (gen_cursor, '.cursorrules'),
    'claude': (gen_claude, '.claude-instructions.md'),
    'cline': (gen_cline, '.vscode/cline-instructions.md'),
    'continue': (gen_continue, '.continue/config.json'),
    'opencode': (gen_opencode, 'opencode.json'),
    'cody': (gen_cody, '.cody/instructions.md'),
}


def generate(lang, pls, tools, target, copy=True, force=False, dry=False):
    target = Path(target)
    
    # Always generate AGENTS.md first (industry standard)
    agents_md_path = target / 'AGENTS.md'
    agents_content = gen_agents_md(lang, pls)
    planned = [agents_md_path]
    if not dry:
        write_file(agents_md_path, agents_content)
        log(f"✓ AGENTS.md created (lang: {lang}, pls: {', '.join(pls)})")
    
    # Copy documentation bundle
    copied = []
    if copy and not dry:
        copied = copy_docs(target, force=force)
    
    # Generate tool-specific files
    for code, name, _ in tools:
        if code in GEN_MAP:
            fn, rel = GEN_MAP[code]
            content = fn(lang, pls)
            path = target / rel
            planned.append(path)
            if not dry:
                write_file(path, content)
    
    if dry:
        log("Dry-run planned files:")
        for p in planned:
            log(f"  {p}")
    
    return copied


def readme(lang, pls, tools, target, docs_copied, dry=False):
    tool_lines = '\n'.join([f'- {name}' for _, name, _ in tools])
    content = f"""# AGOY Integration
Version: {AGOY_VERSION}
Output Language: {lang}
Programming Languages: {', '.join(pls)}
Ack: {ack(lang)}
Tools:\n{tool_lines}
Docs: {'copied (agoy-agent/)' if docs_copied else 'not copied'}
{'(dry-run)' if dry else ''}
"""
    write_file(Path(target) / 'AGOY-INTEGRATION-README.md', content)


def parse_args():
    p = argparse.ArgumentParser(description='AGOY CLI')
    p.add_argument('--output-lang')
    p.add_argument('--pl')
    p.add_argument('--tools')
    p.add_argument('--target')
    p.add_argument('--skip-docs', action='store_true')
    p.add_argument('--force-docs', action='store_true')
    p.add_argument('--dry-run', action='store_true')
    p.add_argument('--version', action='store_true')
    return p.parse_args()


def interactive_flow():
    # Language
    langs = {'1': ('id', 'Bahasa Indonesia'), '2': ('en', 'English'), '3': ('es', 'Español'), '4': ('ja', '日本語')}
    for k, (_, name) in langs.items(): print(f"  [{k}] {name}")
    lang = (input('\nOutput language (1-4) [1]: ').strip() or '1')
    if lang not in langs: lang = '1'
    lang_code = langs[lang][0]
    # Programming languages
    pl_opts = {
        '1': ('kotlin', 'Kotlin'), '2': ('javascript', 'JavaScript'), '3': ('typescript', 'TypeScript'),
        '4': ('python', 'Python'), '5': ('java', 'Java'), '6': ('go', 'Go'), '7': ('rust', 'Rust'),
        '8': ('php', 'PHP'), '9': ('ruby', 'Ruby'), '10': ('swift', 'Swift')
    }
    for k, (_, n) in pl_opts.items(): print(f"  [{k}] {n}")
    raw_pl = input('\nSelect languages (e.g. 1,4,6): ').strip()
    pls = []
    for part in raw_pl.split(','):
        part = part.strip()
        if part in pl_opts: pls.append(pl_opts[part][0])
    if not pls: pls = ['python']
    # Tools
    tool_opts = {
        '1': ('gemini-cli', 'Gemini CLI', '.gemini-instructions.md'),
        '2': ('github-copilot', 'GitHub Copilot', '.github/copilot-instructions.md'),
        '3': ('cursor', 'Cursor', '.cursorrules'),
        '4': ('claude', 'Claude Code', '.claude-instructions.md'),
        '5': ('cline', 'Cline', '.vscode/cline-instructions.md'),
        '6': ('continue', 'Continue', '.continue/config.json'),
        '7': ('opencode', 'OpenCode', 'opencode.json'),
        '8': ('cody', 'Cody', '.cody/instructions.md'),
    }
    for k, (_, n, _) in tool_opts.items(): print(f"  [{k}] {n}")
    raw_t = input("\nSelect tools (e.g. 1,2) or 'a' for all: ").strip()
    if raw_t.lower() == 'a':
        tools = list(tool_opts.values())
    else:
        tools = []
        for part in raw_t.split(','):
            part = part.strip()
            if part in tool_opts: tools.append(tool_opts[part])
    if not tools: tools = [tool_opts['1']]
    target = input(f"\nTarget path [{os.getcwd()}]: ").strip() or os.getcwd()
    if not Path(target).exists():
        print("Path does not exist."); sys.exit(1)
    print(f"\nSummary:\n  Output: {lang_code}\n  Languages: {', '.join(pls)}\n  Tools: {', '.join([n for _, n, _ in tools])}\n  Target: {target}")
    if (input('\nProceed? (Y/n): ').strip().lower() or 'y') != 'y':
        print('Cancelled.'); sys.exit(0)
    return lang_code, pls, tools, target, False, False, False


def main():
    print(banner())
    args = parse_args()
    if args.version:
        print(f"AGOY CLI Version {AGOY_VERSION}"); return
    interactive = not (args.output_lang and args.pl and args.tools and args.target)
    if interactive:
        lang, pls, tools, target, skip_docs, force_docs, dry = interactive_flow()
    else:
        lang = args.output_lang.strip()
        pls = [p.strip() for p in args.pl.split(',') if p.strip()]
        tool_map = {
            'gemini-cli': ('gemini-cli', 'Gemini CLI', '.gemini-instructions.md'),
            'github-copilot': ('github-copilot', 'GitHub Copilot', '.github/copilot-instructions.md'),
            'cursor': ('cursor', 'Cursor', '.cursorrules'),
            'claude': ('claude', 'Claude Code', '.claude-instructions.md'),
            'cline': ('cline', 'Cline', '.vscode/cline-instructions.md'),
            'continue': ('continue', 'Continue', '.continue/config.json'),
            'opencode': ('opencode', 'OpenCode', 'opencode.json'),
            'cody': ('cody', 'Cody', '.cody/instructions.md'),
        }
        tools = []
        for t in [t.strip() for t in args.tools.split(',') if t.strip()]:
            if t in tool_map: tools.append(tool_map[t])
            else: log(f"Unknown tool skipped: {t}")
        target = args.target
        Path(target).mkdir(parents=True, exist_ok=True)
        skip_docs = args.skip_docs; force_docs = args.force_docs; dry = args.dry_run
        log("Non-interactive summary:")
        log(f"Output: {lang}")
        log(f"Languages: {', '.join(pls)}")
        log(f"Tools: {', '.join([n for _, n, _ in tools])}")
        log(f"Target: {target}")

    copied = generate(lang, pls, tools, target, copy=not skip_docs, force=force_docs, dry=dry)
    if not dry:
        readme(lang, pls, tools, target, bool(copied), dry=False)
        essentials = ['agoy-agent/AGOY-AGENT.md', 'agoy-agent/core/response-protocol.md']
        missing = [e for e in essentials if not (Path(target) / e).exists()]
        if missing:
            log("Missing docs: " + ', '.join(missing))
        else:
            log("Integrity OK")
        print(f"\nDone. Run: /agoy.analisis.architecture --scope=full --ui-lang={lang}\n{ack(lang)}")
    else:
        log("Dry-run complete. No files written.")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\nCancelled.')
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)

