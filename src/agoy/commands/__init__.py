"""
AGOY Command System

This module provides the command-line interface for AGOY Agent v3.0
with support for constitutional framework, change management, and workflow operations.
"""

import argparse
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

from rich.console import Console

from agoy.commands.constitution import ConstitutionCommands
from agoy.commands.change import ChangeCommands
from agoy.commands.workflow import WorkflowCommands
from agoy.commands.project import ProjectCommands
from agoy.exceptions import AgoyError


class AgoyCommandSystem:
    """Main command system for AGOY Agent v3.0"""

    def __init__(self):
        self.console = Console()
        self.project_path = Path.cwd()

        # Initialize command modules
        self.constitution = ConstitutionCommands(self.project_path, self.console)
        self.change = ChangeCommands(self.project_path, self.console)
        self.workflow = WorkflowCommands(self.project_path, self.console)
        self.project = ProjectCommands(self.project_path, self.console)

    def run(self, args: Optional[List[str]] = None) -> int:
        """Run command system"""
        try:
            parser = self._create_parser()
            parsed_args = parser.parse_args(args)

            if not hasattr(parsed_args, 'command'):
                parser.print_help()
                return 0

            return self._execute_command(parsed_args)

        except AgoyError as e:
            self.console.print(f"[red]Error:[/red] {e}")
            return 1
        except Exception as e:
            self.console.print(f"[red]Unexpected error:[/red] {e}")
            return 1

    def _create_parser(self) -> argparse.ArgumentParser:
        """Create main argument parser"""
        parser = argparse.ArgumentParser(
            prog="agoy",
            description="AGOY Agent v3.0 - Spec-Driven Development Platform"
        )

        subparsers = parser.add_subparsers(dest='command', help='Available commands')

        # Constitution commands
        constitution_parser = subparsers.add_parser('constitution', help='Constitutional framework commands')
        constitution_sub = constitution_parser.add_subparsers(dest='subcommand')

        # Constitution create
        create_parser = constitution_sub.add_parser('create', help='Create project constitution')
        create_parser.add_argument('--template', choices=['startup', 'enterprise', 'opensource'], default='startup')
        create_parser.add_argument('--language', default='python')

        constitution_sub.add_parser('validate', help='Validate constitution compliance')
        constitution_sub.add_parser('update', help='Update constitution principles')

        # Change commands
        change_parser = subparsers.add_parser('change', help='Change management commands')
        change_sub = change_parser.add_subparsers(dest='subcommand')

        # Change propose
        propose_parser = change_sub.add_parser('propose', help='Propose a change')
        propose_parser.add_argument('--title', required=True, help='Change title')
        propose_parser.add_argument('--type', choices=['feature', 'bugfix', 'refactor', 'architecture'], default='feature', help='Change type')
        propose_parser.add_argument('--impact', choices=['low', 'medium', 'high', 'critical'], default='medium', help='Impact level')

        change_sub.add_parser('list', help='List changes')
        change_sub.add_parser('track', help='Track change progress')

        # Workflow commands
        workflow_parser = subparsers.add_parser('workflow', help='Workflow management commands')
        workflow_sub = workflow_parser.add_subparsers(dest='subcommand')

        workflow_sub.add_parser('init', help='Initialize workflow')
        workflow_sub.add_parser('status', help='Show workflow status')
        workflow_sub.add_parser('next', help='Advance to next phase')

        # Project commands
        project_parser = subparsers.add_parser('project', help='Project management commands')
        project_sub = project_parser.add_subparsers(dest='subcommand')

        # Project init
        init_parser = project_sub.add_parser('init', help='Initialize project')
        init_parser.add_argument('--name', help='Project name')
        init_parser.add_argument('--type', choices=['web', 'application', 'library', 'tool', 'service', 'other'], default='application', help='Project type')
        init_parser.add_argument('--language', default='python', help='Primary language')

        project_sub.add_parser('status', help='Show project status')
        project_sub.add_parser('validate', help='Validate project')

        return parser

    def _execute_command(self, args: argparse.Namespace) -> int:
        """Execute the appropriate command"""
        command_map = {
            'constitution': self._handle_constitution,
            'change': self._handle_change,
            'workflow': self._handle_workflow,
            'project': self._handle_project,
        }

        if args.command in command_map:
            return command_map[args.command](args)
        else:
            self.console.print(f"[red]Unknown command:[/red] {args.command}")
            return 1

    def _handle_constitution(self, args: argparse.Namespace) -> int:
        """Handle constitution commands"""
        if args.subcommand == 'create':
            template = getattr(args, 'template', None)
            language = getattr(args, 'language', None)
            return self.constitution.create(template=template, language=language)
        elif args.subcommand == 'validate':
            return self.constitution.validate()
        elif args.subcommand == 'update':
            return self.constitution.update()
        else:
            self.console.print("[red]Unknown constitution subcommand[/red]")
            return 1

    def _handle_change(self, args: argparse.Namespace) -> int:
        """Handle change commands"""
        if args.subcommand == 'propose':
            title = getattr(args, 'title', None)
            change_type = getattr(args, 'type', None)
            impact = getattr(args, 'impact', None)
            return self.change.propose(title=title, change_type=change_type, impact=impact)
        elif args.subcommand == 'list':
            return self.change.list()
        elif args.subcommand == 'track':
            return self.change.track()
        else:
            self.console.print("[red]Unknown change subcommand[/red]")
            return 1

    def _handle_workflow(self, args: argparse.Namespace) -> int:
        """Handle workflow commands"""
        if args.subcommand == 'init':
            return self.workflow.init()
        elif args.subcommand == 'status':
            return self.workflow.status()
        elif args.subcommand == 'next':
            return self.workflow.next()
        else:
            self.console.print("[red]Unknown workflow subcommand[/red]")
            return 1

    def _handle_project(self, args: argparse.Namespace) -> int:
        """Handle project commands"""
        if args.subcommand == 'init':
            name = getattr(args, 'name', None)
            project_type = getattr(args, 'type', None)
            language = getattr(args, 'language', None)
            return self.project.init(name=name, project_type=project_type, language=language)
        elif args.subcommand == 'status':
            return self.project.status()
        elif args.subcommand == 'validate':
            return self.project.validate()
        else:
            self.console.print("[red]Unknown project subcommand[/red]")
            return 1


def main() -> int:
    """Main entry point"""
    cmd_system = AgoyCommandSystem()
    return cmd_system.run()


if __name__ == "__main__":
    sys.exit(main())
