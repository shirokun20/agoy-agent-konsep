"""
Migration data models.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Dict, List, Optional


class MigrationStatus(Enum):
    """Migration status."""
    
    PENDING = "pending"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"
    ROLLED_BACK = "rolled_back"


class MigrationStep(Enum):
    """Migration step types."""
    
    BACKUP = "backup"
    VALIDATE = "validate"
    UPDATE_CONFIG = "update_config"
    UPDATE_FILES = "update_files"
    UPDATE_DOCS = "update_docs"
    GENERATE_BUNDLE = "generate_bundle"
    VERIFY = "verify"
    CLEANUP = "cleanup"


@dataclass
class MigrationIssue:
    """Migration issue or warning."""
    
    severity: str  # error, warning, info
    message: str
    file_path: Optional[Path] = None
    line_number: Optional[int] = None
    suggestion: Optional[str] = None
    auto_fixable: bool = False
    
    def __str__(self) -> str:
        icon = {"error": "❌", "warning": "⚠️", "info": "ℹ️"}.get(self.severity, "•")
        location = f" ({self.file_path}:{self.line_number})" if self.file_path else ""
        return f"{icon} {self.message}{location}"


@dataclass
class MigrationPlan:
    """Migration execution plan."""
    
    from_version: str
    to_version: str
    steps: List[MigrationStep]
    estimated_duration: int  # seconds
    backup_required: bool = True
    breaking_changes: List[str] = field(default_factory=list)
    manual_steps: List[str] = field(default_factory=list)
    issues: List[MigrationIssue] = field(default_factory=list)
    
    def has_errors(self) -> bool:
        """Check if plan has any errors."""
        return any(issue.severity == "error" for issue in self.issues)
    
    def has_warnings(self) -> bool:
        """Check if plan has any warnings."""
        return any(issue.severity == "warning" for issue in self.issues)
    
    def get_errors(self) -> List[MigrationIssue]:
        """Get all errors."""
        return [i for i in self.issues if i.severity == "error"]
    
    def get_warnings(self) -> List[MigrationIssue]:
        """Get all warnings."""
        return [i for i in self.issues if i.severity == "warning"]


@dataclass
class MigrationResult:
    """Migration execution result."""
    
    status: MigrationStatus
    from_version: str
    to_version: str
    started_at: datetime
    completed_at: Optional[datetime] = None
    duration: Optional[int] = None  # seconds
    steps_completed: List[MigrationStep] = field(default_factory=list)
    steps_failed: List[MigrationStep] = field(default_factory=list)
    backup_path: Optional[Path] = None
    issues: List[MigrationIssue] = field(default_factory=list)
    changes_made: Dict[str, List[str]] = field(default_factory=dict)
    
    def is_success(self) -> bool:
        """Check if migration was successful."""
        return self.status == MigrationStatus.COMPLETED
    
    def is_failed(self) -> bool:
        """Check if migration failed."""
        return self.status == MigrationStatus.FAILED
    
    def get_summary(self) -> str:
        """Get migration summary."""
        status_icon = {
            MigrationStatus.COMPLETED: "✅",
            MigrationStatus.FAILED: "❌",
            MigrationStatus.ROLLED_BACK: "🔄",
        }.get(self.status, "⏳")
        
        return f"{status_icon} Migration {self.from_version} → {self.to_version}: {self.status.value}"


@dataclass
class BackupInfo:
    """Backup information."""
    
    backup_id: str
    project_path: Path
    backup_path: Path
    created_at: datetime
    version: str
    size_bytes: int
    files_count: int
    checksum: str
    metadata: Dict[str, str] = field(default_factory=dict)
    
    def get_size_mb(self) -> float:
        """Get backup size in MB."""
        return self.size_bytes / (1024 * 1024)
    
    def __str__(self) -> str:
        return f"Backup {self.backup_id} (v{self.version}) - {self.get_size_mb():.2f}MB"


@dataclass
class ValidationResult:
    """Migration validation result."""
    
    is_valid: bool
    compatibility_score: int  # 0-100
    issues: List[MigrationIssue] = field(default_factory=list)
    checks_passed: int = 0
    checks_failed: int = 0
    checks_total: int = 0
    
    def get_pass_rate(self) -> float:
        """Get check pass rate percentage."""
        if self.checks_total == 0:
            return 0.0
        return (self.checks_passed / self.checks_total) * 100
    
    def has_blocking_issues(self) -> bool:
        """Check if there are blocking issues."""
        return any(issue.severity == "error" for issue in self.issues)
