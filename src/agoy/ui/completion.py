"""
Command Auto-Completion

Generates shell completion scripts for various shells:
- Bash completion
- Zsh completion
- Fish completion
"""

from enum import Enum
from typing import List, Dict, Any, Optional
from pathlib import Path


class ShellType(str, Enum):
    """Supported shell types"""

    BASH = "bash"
    ZSH = "zsh"
    FISH = "fish"


class CompletionGenerator:
    """Base completion generator"""

    def __init__(self, command_name: str = "agoy"):
        """
        Initialize completion generator

        Args:
            command_name: Command name for completion
        """
        self.command_name = command_name
        self.commands = self._get_all_commands()

    def _get_all_commands(self) -> List[str]:
        """Get all available commands"""
        return [
            # Constitution
            "/agoy.constitution.create",
            "/agoy.constitution.update",
            "/agoy.constitution.validate",
            "/agoy.constitution.enforce",
            # Specification
            "/agoy.spec.create",
            "/agoy.spec.update",
            "/agoy.spec.validate",
            "/agoy.spec.design",
            "/agoy.spec.verify",
            "/agoy.spec.list",
            # Changes
            "/agoy.change.propose",
            "/agoy.change.plan",
            "/agoy.change.track",
            "/agoy.change.validate",
            "/agoy.change.archive",
            "/agoy.change.list",
            # Workflow
            "/agoy.workflow.init",
            "/agoy.workflow.status",
            "/agoy.workflow.next",
            "/agoy.workflow.validate",
            "/agoy.workflow.reset",
            "/agoy.workflow.dashboard",
            # Quality
            "/agoy.quality.validate",
            "/agoy.quality.gates",
            "/agoy.quality.monitor",
            "/agoy.quality.dashboard",
            "/agoy.quality.test",
            # Project
            "/agoy.project.init",
            "/agoy.project.info",
            "/agoy.project.migrate",
            # Help
            "/agoy.help",
            "/agoy.help.list",
            "/agoy.help.search",
            "/agoy.help.command",
        ]

    def generate(self, shell: ShellType) -> str:
        """
        Generate completion script

        Args:
            shell: Shell type

        Returns:
            Completion script content
        """
        if shell == ShellType.BASH:
            return BashCompletion(self.command_name).generate()
        elif shell == ShellType.ZSH:
            return ZshCompletion(self.command_name).generate()
        elif shell == ShellType.FISH:
            return FishCompletion(self.command_name).generate()
        else:
            raise ValueError(f"Unsupported shell: {shell}")

    def save_completion(self, shell: ShellType, output_path: Optional[Path] = None) -> Path:
        """
        Save completion script to file

        Args:
            shell: Shell type
            output_path: Output path (default: generated path)

        Returns:
            Path to saved file
        """
        if output_path is None:
            output_path = Path.home() / ".agoy" / f"completion.{shell.value}"

        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(self.generate(shell))
        return output_path


class BashCompletion:
    """Bash completion generator"""

    def __init__(self, command_name: str = "agoy"):
        """
        Initialize bash completion

        Args:
            command_name: Command name
        """
        self.command_name = command_name

    def generate(self) -> str:
        """Generate bash completion script"""
        commands = CompletionGenerator(self.command_name).commands

        script = f"""# Bash completion for {self.command_name}
# Source this file or add to ~/.bashrc:
#   source ~/.agoy/completion.bash

_{self.command_name}_completions()
{{
    local cur prev opts
    COMPREPLY=()
    cur="${{COMP_WORDS[COMP_CWORD]}}"
    prev="${{COMP_WORDS[COMP_CWORD-1]}}"

    # Main commands
    opts="{' '.join(commands)}"

    # Command-specific options
    case "${{prev}}" in
        /agoy.constitution.create)
            opts="--template --lang --help"
            ;;
        /agoy.spec.create)
            opts="--title --type --lang --help"
            ;;
        /agoy.quality.dashboard)
            opts="--format --output --help"
            ;;
        /agoy.help)
            opts="--list --search --command --context --help"
            ;;
        --template)
            opts="startup enterprise opensource"
            ;;
        --type)
            opts="feature api data architecture"
            ;;
        --lang)
            opts="id en es ja"
            ;;
        --format)
            opts="text json html markdown"
            ;;
        *)
            ;;
    esac

    COMPREPLY=( $(compgen -W "${{opts}}" -- ${{cur}}) )
    return 0
}}

complete -F _{self.command_name}_completions {self.command_name}
"""
        return script


class ZshCompletion:
    """Zsh completion generator"""

    def __init__(self, command_name: str = "agoy"):
        """
        Initialize zsh completion

        Args:
            command_name: Command name
        """
        self.command_name = command_name

    def generate(self) -> str:
        """Generate zsh completion script"""
        commands = CompletionGenerator(self.command_name).commands

        # Group commands by category
        constitution_cmds = [cmd for cmd in commands if ".constitution." in cmd]
        spec_cmds = [cmd for cmd in commands if ".spec." in cmd]
        change_cmds = [cmd for cmd in commands if ".change." in cmd]
        workflow_cmds = [cmd for cmd in commands if ".workflow." in cmd]
        quality_cmds = [cmd for cmd in commands if ".quality." in cmd]
        project_cmds = [cmd for cmd in commands if ".project." in cmd]
        help_cmds = [cmd for cmd in commands if ".help" in cmd]

        script = f"""#compdef {self.command_name}
# Zsh completion for {self.command_name}
# Install to: ~/.zsh/completion/_{self.command_name}
# Add to ~/.zshrc:
#   fpath=(~/.zsh/completion $fpath)
#   autoload -Uz compinit && compinit

_{self.command_name}() {{
    local line state

    _arguments -C \\
        "1: :->cmds" \\
        "*::arg:->args"

    case $state in
        cmds)
            local -a commands
            commands=(
                "Constitution Commands:"
{chr(10).join(f'                "{cmd}:Constitution management"' for cmd in constitution_cmds)}

                "Specification Commands:"
{chr(10).join(f'                "{cmd}:Specification management"' for cmd in spec_cmds)}

                "Change Commands:"
{chr(10).join(f'                "{cmd}:Change management"' for cmd in change_cmds)}

                "Workflow Commands:"
{chr(10).join(f'                "{cmd}:Workflow management"' for cmd in workflow_cmds)}

                "Quality Commands:"
{chr(10).join(f'                "{cmd}:Quality assurance"' for cmd in quality_cmds)}

                "Project Commands:"
{chr(10).join(f'                "{cmd}:Project management"' for cmd in project_cmds)}

                "Help Commands:"
{chr(10).join(f'                "{cmd}:Help system"' for cmd in help_cmds)}
            )
            _describe "command" commands
            ;;
        args)
            case $line[1] in
                /agoy.constitution.create)
                    _arguments \\
                        "--template[Constitution template]:template:(startup enterprise opensource)" \\
                        "--lang[Output language]:lang:(id en es ja)" \\
                        "--help[Show help]"
                    ;;
                /agoy.spec.create)
                    _arguments \\
                        "--title[Specification title]:title:" \\
                        "--type[Specification type]:type:(feature api data architecture)" \\
                        "--lang[Output language]:lang:(id en es ja)" \\
                        "--help[Show help]"
                    ;;
                /agoy.quality.dashboard)
                    _arguments \\
                        "--format[Output format]:format:(text json html markdown)" \\
                        "--output[Output file]:file:_files" \\
                        "--help[Show help]"
                    ;;
                /agoy.help)
                    _arguments \\
                        "--list[List all commands]" \\
                        "--search[Search help]:query:" \\
                        "--command[Show command help]:command:" \\
                        "--context[Show contextual help]" \\
                        "--help[Show help]"
                    ;;
            esac
            ;;
    esac
}}

_{self.command_name} "$@"
"""
        return script


class FishCompletion:
    """Fish completion generator"""

    def __init__(self, command_name: str = "agoy"):
        """
        Initialize fish completion

        Args:
            command_name: Command name
        """
        self.command_name = command_name

    def generate(self) -> str:
        """Generate fish completion script"""
        commands = CompletionGenerator(self.command_name).commands

        lines = [
            f"# Fish completion for {self.command_name}",
            f"# Install to: ~/.config/fish/completions/{self.command_name}.fish",
            "",
        ]

        # Add completions for each command
        for cmd in commands:
            # Extract command parts
            cmd_clean = cmd.replace("/agoy.", "").replace(".", " ")
            category = cmd.split(".")[1] if "." in cmd else "general"

            lines.append(
                f"complete -c {self.command_name} -n '__fish_use_subcommand' "
                f"-a '{cmd}' -d '{category.capitalize()} command'"
            )

        # Add option completions
        option_completions = [
            "# Option completions",
            "",
            # Template options
            f"complete -c {self.command_name} -n '__fish_seen_subcommand_from constitution.create' "
            f"-l template -d 'Constitution template' -a 'startup enterprise opensource'",
            # Language options
            f"complete -c {self.command_name} -n '__fish_seen_subcommand_from create' "
            f"-l lang -d 'Output language' -a 'id en es ja'",
            # Type options
            f"complete -c {self.command_name} -n '__fish_seen_subcommand_from spec.create' "
            f"-l type -d 'Specification type' -a 'feature api data architecture'",
            # Format options
            f"complete -c {self.command_name} -n '__fish_seen_subcommand_from dashboard' "
            f"-l format -d 'Output format' -a 'text json html markdown'",
            # Help option
            f"complete -c {self.command_name} -l help -d 'Show help'",
        ]

        lines.extend(option_completions)
        return "\n".join(lines)


def generate_all_completions(output_dir: Optional[Path] = None) -> Dict[ShellType, Path]:
    """
    Generate completion scripts for all supported shells

    Args:
        output_dir: Output directory (default: ~/.agoy)

    Returns:
        Dictionary mapping shell type to output path
    """
    if output_dir is None:
        output_dir = Path.home() / ".agoy"

    generator = CompletionGenerator()
    paths = {}

    for shell in ShellType:
        output_path = output_dir / f"completion.{shell.value}"
        generator.save_completion(shell, output_path)
        paths[shell] = output_path

    return paths


def print_installation_instructions(shell: ShellType, completion_path: Path) -> str:
    """
    Get installation instructions for a shell

    Args:
        shell: Shell type
        completion_path: Path to completion script

    Returns:
        Installation instructions
    """
    if shell == ShellType.BASH:
        return f"""Bash Completion Installation:

1. Source the completion file in your ~/.bashrc:
   echo 'source {completion_path}' >> ~/.bashrc

2. Reload your shell:
   source ~/.bashrc

3. Test completion:
   agoy [TAB]
"""
    elif shell == ShellType.ZSH:
        return f"""Zsh Completion Installation:

1. Create completion directory if it doesn't exist:
   mkdir -p ~/.zsh/completion

2. Copy completion file:
   cp {completion_path} ~/.zsh/completion/_agoy

3. Add to ~/.zshrc:
   echo 'fpath=(~/.zsh/completion $fpath)' >> ~/.zshrc
   echo 'autoload -Uz compinit && compinit' >> ~/.zshrc

4. Reload your shell:
   source ~/.zshrc

5. Test completion:
   agoy [TAB]
"""
    elif shell == ShellType.FISH:
        return f"""Fish Completion Installation:

1. Create completion directory if it doesn't exist:
   mkdir -p ~/.config/fish/completions

2. Copy completion file:
   cp {completion_path} ~/.config/fish/completions/agoy.fish

3. Reload completions:
   fish_update_completions

4. Test completion:
   agoy [TAB]
"""
    else:
        return "Unsupported shell type"
