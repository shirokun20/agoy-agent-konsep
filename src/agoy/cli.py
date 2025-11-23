"""
AGOY Agent CLI - Command Line Interface

This module provides the CLI interface for AGOY Agent using Rich library
for beautiful terminal output.
"""

import argparse
import os
import sys
from pathlib import Path
from typing import List, Optional, Tuple

from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.progress import BarColumn, Progress, SpinnerColumn, TextColumn
from rich.prompt import Confirm, Prompt
from rich.table import Table

from agoy import __version__
from agoy.exceptions import GenerationError, TemplateError, ValidationError
from agoy.generator import AgoyGenerator, GenerationStats, get_acknowledgment


class AgoyCLI:
    """
    CLI interface for AGOY Agent with Rich UI.

    Provides both interactive and non-interactive modes for generating
    AGOY Agent documentation bundles.
    """

    VERSION = __version__  # Import from agoy.__init__ for single source of truth

    # Language options: code -> (name, emoji_name, acknowledgment)
    LANGUAGE_OPTIONS = {
        "1": ("id", "🇮🇩 Bahasa Indonesia", "Siap, Bos!"),
        "2": ("en", "🇺🇸 English", "Acknowledged."),
        "3": ("es", "🇪🇸 Español", "¡Entendido!"),
        "4": ("ja", "🇯🇵 日本語", "了解しました"),
    }

    # Programming language options: code -> (lang_name, use_case)
    PROG_LANG_OPTIONS = {
        "1": ("kotlin", "Android, Spring Boot, Backend"),
        "2": ("javascript", "React, Node.js, Web Frontend"),
        "3": ("typescript", "Angular, Next.js, Type-safe Web"),
        "4": ("python", "Django, FastAPI, Data Science"),
        "5": ("java", "Spring, Enterprise, Android"),
        "6": ("go", "Backend, Microservices, CLI"),
        "7": ("rust", "Systems, Performance, WebAssembly"),
        "8": ("php", "Laravel, WordPress, Web Backend"),
        "9": ("dart", "Flutter, Mobile Apps, Cross-platform"),
        "10": ("ruby", "Rails, Web Apps, Scripting"),
        "11": ("swift", "iOS, macOS, Apple Platforms"),
        "12": ("cpp", "Systems, Game Dev, Performance"),
        "13": ("csharp", ".NET, Unity, Enterprise Apps"),
    }

    def __init__(self) -> None:
        """Initialize CLI with console and generator."""
        self.console = Console()
        self.generator = AgoyGenerator()

    def run(self, args: Optional[List[str]] = None) -> int:
        """
        Main CLI entry point.

        Args:
            args: Command line arguments (defaults to sys.argv[1:])

        Returns:
            Exit code (0 = success, non-zero = error)
        """
        try:
            # Show banner
            self._show_banner()

            # Get arguments
            if args is None:
                args = sys.argv[1:]

            # Check if this is a command or bundle generation
            if args and args[0] in ['constitution', 'change', 'workflow', 'project', 'migrate']:
                # Use new command system
                from agoy.commands import AgoyCommandSystem
                cmd_system = AgoyCommandSystem()
                return cmd_system.run(args)

            # Parse arguments for bundle generation
            parsed_args = self._parse_args(args)

            # Handle --version
            if parsed_args.version:
                self.console.print(f"[cyan]AGOY CLI Version {self.VERSION}[/cyan]")
                return 0

            # Determine if interactive mode
            interactive = not (
                parsed_args.output_lang and parsed_args.prog_langs and parsed_args.target
            )

            # Get configuration
            if interactive:
                lang, prog_langs, target, dry_run = self._interactive_flow()
            else:
                lang = parsed_args.output_lang.strip()
                prog_langs = [p.strip() for p in parsed_args.prog_langs.split(",") if p.strip()]
                target = Path(parsed_args.target).expanduser().resolve()
                dry_run = parsed_args.dry_run

                # Show config in non-interactive mode
                self.console.print(
                    f"\n[dim]Output: {lang} | Languages: {', '.join(prog_langs)} | "
                    f"Target: {target}[/dim]\n"
                )

            # Generate bundle
            self.console.print()
            stats = self._generate_with_progress(lang, prog_langs, target, dry_run)

            # Show success message
            if not dry_run:
                self._show_success_message(stats, lang, prog_langs, target)
            else:
                self.console.print("\n[yellow]⚠ Dry-run complete. No files written.[/yellow]\n")

            return 0

        except ValidationError as e:
            self._error(f"Validation failed: {e}")
            return 1
        except (GenerationError, TemplateError) as e:
            self._error(f"Generation failed: {e}")
            return 1
        except KeyboardInterrupt:
            self.console.print("\n[yellow]⚠ Cancelled by user.[/yellow]\n")
            return 130
        except Exception as e:
            self._error(f"Unexpected error: {e}")
            if os.getenv("DEBUG"):
                raise
            return 1

    def _show_banner(self) -> None:
        """Display application banner."""
        banner_text = """
[bold cyan]     █████╗  ██████╗  ██████╗ ██╗   ██╗[/bold cyan]
[bold cyan]    ██╔══██╗██╔════╝ ██╔═══██╗╚██╗ ██╔╝[/bold cyan]
[bold cyan]    ███████║██║  ███╗██║   ██║ ╚████╔╝[/bold cyan]
[bold cyan]    ██╔══██║██║   ██║██║   ██║  ╚██╔╝[/bold cyan]
[bold cyan]    ██║  ██║╚██████╔╝╚██████╔╝   ██║[/bold cyan]
[bold cyan]    ╚═╝  ╚═╝ ╚═════╝  ╚═════╝    ╚═╝[/bold cyan]

[bold white]  Universal AI Development Assistant[/bold white]
[dim]Multi-Language • Multi-Tool • Multi-Platform[/dim]
        """
        self.console.print(
            Panel(
                banner_text,
                border_style="cyan",
                padding=(0, 2),
            )
        )
        self.console.print(
            f"[dim]Version {self.VERSION} • Production Ready ✨[/dim]",
            justify="center",
        )
        self.console.print()

    def _interactive_flow(self) -> Tuple[str, List[str], Path, bool]:
        """
        Interactive flow for configuration.

        Returns:
            Tuple of (output_lang, prog_langs, target_path, dry_run)
        """
        # Step 1: Select output language
        lang = self._select_output_language()

        # Step 2: Select programming languages
        prog_langs = self._select_programming_languages()

        # Step 3: Select target directory
        target = self._select_target_directory()

        # Step 4: Show summary and confirm
        if not self._show_config_summary(lang, prog_langs, target):
            self.console.print("\n[yellow]⚠ Cancelled by user.[/yellow]\n")
            sys.exit(0)

        return lang, prog_langs, target, False

    def _select_output_language(self) -> str:
        """
        Interactive output language selection.

        Returns:
            Language code (id, en, es, ja)
        """
        self.console.print()
        self.console.print(
            Panel(
                "[bold cyan]Step 1 of 3[/bold cyan]\n"
                "Select the output language for AGENTS.md and documentation",
                title="🌍 Output Language",
                border_style="cyan",
                padding=(1, 2),
            )
        )

        # Create language selection table
        table = Table(
            show_header=True,
            box=box.SIMPLE,  # Changed from ROUNDED for better terminal compatibility
            padding=(0, 2),
            border_style="cyan",
        )
        table.add_column("Option", style="cyan bold", justify="center")
        table.add_column("Language", style="white bold")
        table.add_column("Response Style", style="dim")

        for key, (_, name, ack) in self.LANGUAGE_OPTIONS.items():
            table.add_row(key, name, ack)

        self.console.print(table)
        self.console.print()

        # Get user choice
        choice = Prompt.ask(
            "[bold cyan]›[/bold cyan] Select language",
            choices=list(self.LANGUAGE_OPTIONS.keys()),
            default="1",
        )

        return self.LANGUAGE_OPTIONS[choice][0]

    def _select_programming_languages(self) -> List[str]:
        """
        Interactive programming languages selection.

        Returns:
            List of programming language codes
        """
        self.console.print()
        self.console.print(
            Panel(
                "[bold cyan]Step 2 of 3[/bold cyan]\n"
                "Select programming languages for your project\n"
                "[dim]Multiple selections supported (e.g., 1,4,6)[/dim]",
                title="💻 Programming Languages",
                border_style="cyan",
                padding=(1, 2),
            )
        )

        # Create programming language selection table
        table = Table(
            show_header=True,
            box=box.SIMPLE,  # Changed from ROUNDED for better terminal compatibility
            padding=(0, 2),
            border_style="cyan",
        )
        table.add_column("Option", style="cyan bold", justify="center")
        table.add_column("Language", style="white bold")
        table.add_column("Best For", style="dim")

        for key, (lang_name, use_case) in self.PROG_LANG_OPTIONS.items():
            table.add_row(key, lang_name.capitalize(), use_case)

        self.console.print(table)
        self.console.print()

        # Get user choice
        input_str = Prompt.ask(
            "[bold cyan]›[/bold cyan] Select languages (comma-separated)",
            default="1,4",
        )

        # Parse selection
        prog_langs = []
        for choice in input_str.split(","):
            choice = choice.strip()
            if choice in self.PROG_LANG_OPTIONS:
                prog_langs.append(self.PROG_LANG_OPTIONS[choice][0])

        # Fallback to python if no valid selection
        if not prog_langs:
            prog_langs = ["python"]

        return prog_langs

    def _select_target_directory(self) -> Path:
        """
        Interactive target directory selection.

        Returns:
            Target directory path
        """
        self.console.print()
        self.console.print(
            Panel(
                "[bold cyan]Step 3 of 3[/bold cyan]\n"
                "Specify where to generate the AGOY Agent bundle",
                title="📁 Target Directory",
                border_style="cyan",
                padding=(1, 2),
            )
        )

        target_str = Prompt.ask(
            "[bold cyan]›[/bold cyan] Target path",
            default=os.getcwd(),
        )

        return Path(target_str).expanduser().resolve()

    def _show_config_summary(self, lang: str, prog_langs: List[str], target: Path) -> bool:
        """
        Show configuration summary and confirm.

        Args:
            lang: Output language code
            prog_langs: List of programming languages
            target: Target directory path

        Returns:
            True if user confirms, False otherwise
        """
        self.console.print()
        self.console.print(
            Panel.fit(
                "[bold white]Configuration Summary[/bold white]\n\n"
                f"[cyan]Output Language:[/cyan] {lang.upper()}\n"
                f"[cyan]Programming Languages:[/cyan] {', '.join(prog_langs)}\n"
                f"[cyan]Target Directory:[/cyan] {target}\n\n"
                "[dim]Files to generate:[/dim]\n"
                "  • AGENTS.md (main config)\n"
                "  • agoy-agent/core/ (4 docs)\n"
                "  • agoy-agent/templates/ (4 templates)\n"
                f"  • agoy-agent/languages/ ({len(prog_langs)} adapters)",
                title="📋 Ready to Generate",
                border_style="green",
                padding=(1, 2),
            )
        )

        return Confirm.ask(
            "\n[bold green]› Proceed with generation?[/bold green]",
            default=True,
        )

    def _generate_with_progress(
        self,
        lang: str,
        prog_langs: List[str],
        target: Path,
        dry_run: bool,
    ) -> GenerationStats:
        """
        Generate bundle with progress display.

        Args:
            lang: Output language code
            prog_langs: List of programming languages
            target: Target directory path
            dry_run: If True, don't write files

        Returns:
            GenerationStats with file counts
        """
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
            console=self.console,
        ) as progress:
            task = progress.add_task("[cyan]Generating AGOY bundle...", total=100)

            # Generate bundle (generator handles all steps internally)
            stats = self.generator.generate_bundle(
                output_lang=lang,
                prog_langs=prog_langs,
                target_path=target,
                dry_run=dry_run,
            )

            # Complete progress
            progress.update(task, completed=100, description="[green]✓ Generation complete")

        return stats

    def _show_success_message(
        self,
        stats: GenerationStats,
        lang: str,
        prog_langs: List[str],
        target: Path,
    ) -> None:
        """
        Display success message with statistics.

        Args:
            stats: Generation statistics
            lang: Output language code
            prog_langs: List of programming languages
            target: Target directory path
        """
        self.console.print()
        self.console.print(
            Panel(
                "[bold green]✨ Generation Complete! ✨[/bold green]\n\n"
                "[bold white]What was generated:[/bold white]\n"
                f"  [green]✓[/green] AGENTS.md ([cyan]{lang.upper()}[/cyan])\n"
                f"  [green]✓[/green] Core documentation ([cyan]{stats.core_files} files[/cyan])\n"
                f"  [green]✓[/green] Report templates ([cyan]{stats.template_files} templates[/cyan])\n"
                f"  [green]✓[/green] Language adapters ([cyan]{len(prog_langs)} languages[/cyan])\n"
                f"  [green]✓[/green] Bundle README\n\n"
                "[bold white]Statistics:[/bold white]\n"
                f"  [dim]Total Files:[/dim] [cyan]{stats.total_files}[/cyan]\n"
                f"  [dim]Total Lines:[/dim] [cyan]{stats.total_lines:,}[/cyan]\n"
                f"  [dim]Location:[/dim] [cyan]{target}[/cyan]\n\n"
                "[bold white]Next Steps:[/bold white]\n"
                "  1. Copy [cyan]AGENTS.md[/cyan] to your project root\n"
                "  2. Copy [cyan]agoy-agent/[/cyan] folder to your project\n"
                "  3. AI tools will automatically read the config\n\n"
                "[bold white]Try these commands:[/bold white]\n"
                "  [dim]•[/dim] /agoy.analisis.architecture --scope=full\n"
                '  [dim]•[/dim] /agoy.analisis.code --files="src/**" --depth=deep\n'
                '  [dim]•[/dim] /agoy.ask.recommendation --context="your question"\n\n'
                f"[bold cyan]{get_acknowledgment(lang)} 🚀[/bold cyan]",
                title="🎉 Success",
                border_style="green",
                padding=(1, 2),
            )
        )

    def _parse_args(self, args: Optional[List[str]]) -> argparse.Namespace:
        """
        Parse command line arguments.

        Args:
            args: Command line arguments (None = sys.argv[1:])

        Returns:
            Parsed arguments namespace
        """
        parser = argparse.ArgumentParser(
            prog="agoy",
            description="AGOY CLI v{} - Universal AI Development Assistant".format(self.VERSION),
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  agoy                                           # Interactive mode
  agoy -l id -p python,javascript -t ./output   # CLI mode
  agoy --dry-run -l en -p python -t .           # Dry run
  agoy --version                                 # Show version

For more information: https://github.com/agoy-agent
            """,
        )

        parser.add_argument(
            "--output-lang",
            "-l",
            type=str,
            help="Output language (id, en, es, ja)",
        )

        parser.add_argument(
            "--prog-langs",
            "-p",
            type=str,
            help="Programming languages (comma-separated)",
        )

        parser.add_argument(
            "--target",
            "-t",
            type=str,
            help="Target directory for bundle generation",
        )

        parser.add_argument(
            "--dry-run",
            "-d",
            action="store_true",
            help="Dry run (validate only, don't write files)",
        )

        parser.add_argument(
            "--version",
            "-v",
            action="store_true",
            help="Show version information",
        )

        return parser.parse_args(args)

    def _log(self, msg: str, style: str = "cyan") -> None:
        """Log message with bullet point."""
        self.console.print(f"[{style}]●[/{style}] {msg}")

    def _success(self, msg: str) -> None:
        """Display success message."""
        self.console.print(f"[green]✓[/green] {msg}")

    def _error(self, msg: str) -> None:
        """Display error message."""
        self.console.print(f"[red]✗[/red] {msg}", style="bold red")


def main() -> int:
    """
    Main entry point for CLI.

    Returns:
        Exit code
    """
    cli = AgoyCLI()
    return cli.run()


if __name__ == "__main__":
    sys.exit(main())
