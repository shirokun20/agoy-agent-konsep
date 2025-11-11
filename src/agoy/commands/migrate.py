"""
Migration CLI commands.

Provides command-line interface for project migrations.
"""

import sys
from pathlib import Path
from typing import Optional

from ..migration import (
    BackupManager,
    MigrationEngine,
    MigrationValidator,
)


class MigrationCLI:
    """CLI interface for migration commands."""
    
    def __init__(self, project_path: Optional[Path] = None):
        """Initialize migration CLI.
        
        Args:
            project_path: Project path (default: current directory)
        """
        self.project_path = project_path or Path.cwd()
        self.engine = MigrationEngine(self.project_path)
        self.backup_manager = BackupManager()
        self.validator = MigrationValidator(self.project_path)
    
    def check(self, from_version: str = "2.3.0", to_version: str = "3.0.0") -> int:
        """Check migration compatibility.
        
        Args:
            from_version: Source version
            to_version: Target version
            
        Returns:
            Exit code (0 = success)
        """
        print(f"\n🔍 Checking migration compatibility: {from_version} → {to_version}\n")
        
        # Validate migration
        result = self.validator.validate_migration(from_version, to_version)
        
        # Print results
        print(f"Compatibility Score: {result.compatibility_score}/100")
        print(f"Checks Passed: {result.checks_passed}/{result.checks_total}")
        print(f"Checks Failed: {result.checks_failed}/{result.checks_total}")
        
        if result.issues:
            print(f"\n📋 Issues Found ({len(result.issues)}):\n")
            for issue in result.issues:
                print(f"  {issue}")
                if issue.suggestion:
                    print(f"     💡 {issue.suggestion}")
        
        if result.is_valid:
            print("\n✅ Migration is compatible!")
            return 0
        else:
            print("\n❌ Migration has blocking issues. Please fix errors before proceeding.")
            return 1
    
    def plan(self, from_version: str = "2.3.0", to_version: str = "3.0.0") -> int:
        """Generate migration plan.
        
        Args:
            from_version: Source version
            to_version: Target version
            
        Returns:
            Exit code (0 = success)
        """
        print(f"\n📋 Generating migration plan: {from_version} → {to_version}\n")
        
        try:
            plan = self.engine.plan_migration(from_version, to_version)
            
            # Print plan details
            print(f"Estimated Duration: {plan.estimated_duration // 60} minutes")
            print(f"Backup Required: {'Yes' if plan.backup_required else 'No'}")
            print(f"\n📝 Migration Steps ({len(plan.steps)}):")
            for i, step in enumerate(plan.steps, 1):
                print(f"  {i}. {step.value.replace('_', ' ').title()}")
            
            if plan.breaking_changes:
                print(f"\n⚠️  Breaking Changes ({len(plan.breaking_changes)}):")
                for change in plan.breaking_changes:
                    print(f"  • {change}")
            
            if plan.manual_steps:
                print(f"\n📌 Manual Steps Required ({len(plan.manual_steps)}):")
                for step in plan.manual_steps:
                    print(f"  • {step}")
            
            if plan.issues:
                print(f"\n📋 Issues to Address ({len(plan.issues)}):")
                for issue in plan.issues:
                    print(f"  {issue}")
            
            if plan.has_errors():
                print("\n❌ Plan has errors. Fix issues before executing migration.")
                return 1
            else:
                print("\n✅ Migration plan is ready!")
                print("\nNext step: Run 'agoy migrate execute --backup' to start migration")
                return 0
                
        except Exception as e:
            print(f"\n❌ Error generating plan: {e}")
            return 1
    
    def execute(
        self,
        from_version: str = "2.3.0",
        to_version: str = "3.0.0",
        dry_run: bool = False,
        backup: bool = True,
    ) -> int:
        """Execute migration.
        
        Args:
            from_version: Source version
            to_version: Target version
            dry_run: Simulate without making changes
            backup: Create backup before migration
            
        Returns:
            Exit code (0 = success)
        """
        mode = "DRY RUN" if dry_run else "EXECUTE"
        print(f"\n🚀 {mode}: Migrating {from_version} → {to_version}\n")
        
        try:
            # Generate plan
            plan = self.engine.plan_migration(from_version, to_version)
            
            if plan.has_errors() and not dry_run:
                print("❌ Migration plan has errors. Cannot proceed.")
                return 1
            
            # Execute migration
            print("⏳ Starting migration...\n")
            result = self.engine.execute_migration(plan, dry_run=dry_run, create_backup=backup)
            
            # Print progress
            for step in result.steps_completed:
                print(f"  ✅ {step.value.replace('_', ' ').title()}")
            
            for step in result.steps_failed:
                print(f"  ❌ {step.value.replace('_', ' ').title()}")
            
            # Print results
            print(f"\n{result.get_summary()}")
            
            if result.backup_path:
                print(f"\n💾 Backup saved: {result.backup_path}")
            
            if result.changes_made:
                print(f"\n📝 Changes Made:")
                for category, changes in result.changes_made.items():
                    print(f"  {category}: {len(changes)} files")
            
            if result.duration:
                print(f"\n⏱️  Duration: {result.duration} seconds")
            
            if result.is_success():
                if dry_run:
                    print("\n✅ Dry run completed successfully!")
                    print("Run without --dry-run to apply changes.")
                else:
                    print("\n✅ Migration completed successfully!")
                    print("\nNext steps:")
                    print("  1. Review changes in your project")
                    print("  2. Run tests to verify functionality")
                    print("  3. Update CI/CD pipelines if needed")
                    print("  4. Regenerate AGOY bundle: python agoy-cli.py init")
                return 0
            else:
                print("\n❌ Migration failed!")
                if result.backup_path:
                    print(f"Restore from backup: agoy migrate rollback --backup-id={result.backup_path.stem}")
                return 1
                
        except Exception as e:
            print(f"\n❌ Migration error: {e}")
            return 1
    
    def verify(self) -> int:
        """Verify migration results.
        
        Returns:
            Exit code (0 = success)
        """
        print("\n🔍 Verifying migration results...\n")
        
        # Check current version
        from ..compatibility.version import VersionDetector
        detector = VersionDetector()
        version_info = detector.detect_from_project(self.project_path)
        
        if version_info:
            print(f"Current Version: {version_info.version}")
            print(f"Version Series: {version_info.series.value}")
            print(f"Is Stable: {version_info.is_stable()}")
        
        # Validate project structure
        validation = self.validator.validate_migration("2.3.0", "3.0.0")
        
        print(f"\nValidation Score: {validation.compatibility_score}/100")
        print(f"Pass Rate: {validation.get_pass_rate():.1f}%")
        
        if validation.issues:
            print(f"\n📋 Issues Found ({len(validation.issues)}):")
            for issue in validation.issues:
                print(f"  {issue}")
        
        if validation.is_valid and not validation.has_blocking_issues():
            print("\n✅ Migration verification passed!")
            return 0
        else:
            print("\n⚠️  Migration verification found issues.")
            return 1
    
    def rollback(self, backup_id: str) -> int:
        """Rollback migration using backup.
        
        Args:
            backup_id: Backup ID to restore
            
        Returns:
            Exit code (0 = success)
        """
        print(f"\n🔄 Rolling back migration using backup: {backup_id}\n")
        
        try:
            success = self.engine.rollback_migration(backup_id)
            
            if success:
                print("✅ Rollback completed successfully!")
                return 0
            else:
                print("❌ Rollback failed!")
                return 1
                
        except Exception as e:
            print(f"❌ Rollback error: {e}")
            return 1
    
    def list_backups(self) -> int:
        """List available backups.
        
        Returns:
            Exit code (0 = success)
        """
        print("\n💾 Available Backups:\n")
        
        backups = self.backup_manager.list_backups()
        
        if not backups:
            print("No backups found.")
            return 0
        
        for backup in backups:
            status = "✅" if self.backup_manager.verify_backup(backup.backup_id) else "❌"
            print(f"{status} {backup}")
            print(f"   Created: {backup.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"   Files: {backup.files_count}")
            print()
        
        return 0


def main():
    """Main CLI entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description="AGOY Migration Tool")
    subparsers = parser.add_subparsers(dest="command", help="Migration commands")
    
    # Check command
    check_parser = subparsers.add_parser("check", help="Check migration compatibility")
    check_parser.add_argument("--from", dest="from_version", default="2.3.0", help="Source version")
    check_parser.add_argument("--to", dest="to_version", default="3.0.0", help="Target version")
    
    # Plan command
    plan_parser = subparsers.add_parser("plan", help="Generate migration plan")
    plan_parser.add_argument("--from", dest="from_version", default="2.3.0", help="Source version")
    plan_parser.add_argument("--to", dest="to_version", default="3.0.0", help="Target version")
    
    # Execute command
    exec_parser = subparsers.add_parser("execute", help="Execute migration")
    exec_parser.add_argument("--from", dest="from_version", default="2.3.0", help="Source version")
    exec_parser.add_argument("--to", dest="to_version", default="3.0.0", help="Target version")
    exec_parser.add_argument("--dry-run", action="store_true", help="Simulate without making changes")
    exec_parser.add_argument("--backup", action="store_true", default=True, help="Create backup")
    exec_parser.add_argument("--no-backup", action="store_false", dest="backup", help="Skip backup")
    
    # Verify command
    subparsers.add_parser("verify", help="Verify migration results")
    
    # Rollback command
    rollback_parser = subparsers.add_parser("rollback", help="Rollback migration")
    rollback_parser.add_argument("--backup-id", required=True, help="Backup ID to restore")
    
    # List backups command
    subparsers.add_parser("list-backups", help="List available backups")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return 1
    
    cli = MigrationCLI()
    
    if args.command == "check":
        return cli.check(args.from_version, args.to_version)
    elif args.command == "plan":
        return cli.plan(args.from_version, args.to_version)
    elif args.command == "execute":
        return cli.execute(args.from_version, args.to_version, args.dry_run, args.backup)
    elif args.command == "verify":
        return cli.verify()
    elif args.command == "rollback":
        return cli.rollback(args.backup_id)
    elif args.command == "list-backups":
        return cli.list_backups()
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
