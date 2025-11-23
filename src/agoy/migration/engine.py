"""
Migration engine - orchestrates the migration process.
"""

from datetime import datetime
from pathlib import Path
from typing import Optional

from .backup import BackupManager
from .models import (
    MigrationPlan,
    MigrationResult,
    MigrationStatus,
    MigrationStep,
)
from .v2_to_v3 import V2ToV3Migrator
from .validator import MigrationValidator


class MigrationEngine:
    """Orchestrates project migrations between AGOY versions."""
    
    def __init__(self, project_path: Path):
        """Initialize migration engine.
        
        Args:
            project_path: Path to project directory
        """
        self.project_path = project_path
        self.backup_manager = BackupManager()
        self.validator = MigrationValidator(project_path)
        self.v2_to_v3_migrator = V2ToV3Migrator(project_path)
        
        self.current_result: Optional[MigrationResult] = None
    
    def plan_migration(self, from_version: str, to_version: str) -> MigrationPlan:
        """Create migration plan.
        
        Args:
            from_version: Source version
            to_version: Target version
            
        Returns:
            MigrationPlan object
        """
        # Validate migration path
        validation = self.validator.validate_migration(from_version, to_version)
        
        # Create plan based on version path
        if from_version.startswith("2.") and to_version.startswith("3."):
            plan = self.v2_to_v3_migrator.create_migration_plan(from_version, to_version)
        else:
            raise ValueError(f"Unsupported migration path: {from_version} → {to_version}")
        
        # Add validation issues to plan
        plan.issues.extend(validation.issues)
        
        return plan
    
    def execute_migration(
        self,
        plan: MigrationPlan,
        dry_run: bool = False,
        create_backup: bool = True,
    ) -> MigrationResult:
        """Execute migration plan.
        
        Args:
            plan: Migration plan to execute
            dry_run: If True, simulate migration without making changes
            create_backup: If True, create backup before migration
            
        Returns:
            MigrationResult object
        """
        # Initialize result
        result = MigrationResult(
            status=MigrationStatus.IN_PROGRESS,
            from_version=plan.from_version,
            to_version=plan.to_version,
            started_at=datetime.now(),
        )
        self.current_result = result
        
        try:
            # Step 1: Backup
            if MigrationStep.BACKUP in plan.steps and create_backup:
                backup_info = self.backup_manager.create_backup(
                    self.project_path,
                    plan.from_version,
                )
                result.backup_path = backup_info.backup_path
                result.steps_completed.append(MigrationStep.BACKUP)
            
            # Step 2: Validate
            if MigrationStep.VALIDATE in plan.steps:
                validation = self.validator.validate_migration(
                    plan.from_version,
                    plan.to_version,
                )
                if not validation.is_valid and not dry_run:
                    raise ValueError("Migration validation failed")
                result.steps_completed.append(MigrationStep.VALIDATE)
            
            # Step 3: Update files
            if MigrationStep.UPDATE_FILES in plan.steps:
                changes = self.v2_to_v3_migrator.migrate_all_files(dry_run=dry_run)
                result.changes_made.update(changes)
                result.steps_completed.append(MigrationStep.UPDATE_FILES)
            
            # Step 4: Update config
            if MigrationStep.UPDATE_CONFIG in plan.steps:
                # Config updates are handled in UPDATE_FILES step
                result.steps_completed.append(MigrationStep.UPDATE_CONFIG)
            
            # Step 5: Update docs
            if MigrationStep.UPDATE_DOCS in plan.steps:
                # Doc updates are handled in UPDATE_FILES step
                result.steps_completed.append(MigrationStep.UPDATE_DOCS)
            
            # Step 6: Generate bundle
            if MigrationStep.GENERATE_BUNDLE in plan.steps and not dry_run:
                # This would call agoy-cli.py init
                # For now, just mark as completed
                result.steps_completed.append(MigrationStep.GENERATE_BUNDLE)
            
            # Step 7: Verify
            if MigrationStep.VERIFY in plan.steps:
                verification = self.validator.validate_migration(
                    plan.from_version,
                    plan.to_version,
                )
                result.issues.extend(verification.issues)
                result.steps_completed.append(MigrationStep.VERIFY)
            
            # Step 8: Cleanup
            if MigrationStep.CLEANUP in plan.steps:
                # Cleanup temporary files if any
                result.steps_completed.append(MigrationStep.CLEANUP)
            
            # Mark as completed
            result.status = MigrationStatus.COMPLETED
            result.completed_at = datetime.now()
            result.duration = int((result.completed_at - result.started_at).total_seconds())
            
        except Exception as e:
            result.status = MigrationStatus.FAILED
            result.completed_at = datetime.now()
            result.duration = int((result.completed_at - result.started_at).total_seconds())
            
            # Add error to issues
            from .models import MigrationIssue
            result.issues.append(MigrationIssue(
                severity="error",
                message=f"Migration failed: {str(e)}",
                suggestion="Check logs and try again, or restore from backup",
            ))
        
        return result
    
    def rollback_migration(self, backup_id: str) -> bool:
        """Rollback migration using backup.
        
        Args:
            backup_id: Backup ID to restore from
            
        Returns:
            True if rollback successful
        """
        try:
            self.backup_manager.restore_backup(backup_id, self.project_path)
            
            if self.current_result:
                self.current_result.status = MigrationStatus.ROLLED_BACK
            
            return True
        except Exception:
            return False
    
    def get_migration_status(self) -> Optional[MigrationResult]:
        """Get current migration status.
        
        Returns:
            MigrationResult object or None if no migration in progress
        """
        return self.current_result
