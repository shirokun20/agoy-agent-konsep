"""
Backup management for migrations.
"""

import hashlib
import json
import shutil
import tarfile
from datetime import datetime
from pathlib import Path
from typing import List, Optional

from .models import BackupInfo


class BackupManager:
    """Manages project backups for safe migrations."""
    
    def __init__(self, backup_dir: Optional[Path] = None):
        """Initialize backup manager.
        
        Args:
            backup_dir: Directory to store backups (default: .agoy/backups)
        """
        self.backup_dir = backup_dir or Path.cwd() / ".agoy" / "backups"
        self.backup_dir.mkdir(parents=True, exist_ok=True)
    
    def create_backup(
        self,
        project_path: Path,
        version: str,
        exclude_patterns: Optional[List[str]] = None,
    ) -> BackupInfo:
        """Create project backup.
        
        Args:
            project_path: Path to project directory
            version: Current project version
            exclude_patterns: Patterns to exclude from backup
            
        Returns:
            BackupInfo object
        """
        backup_id = self._generate_backup_id()
        backup_file = self.backup_dir / f"agoy-backup-{backup_id}.tar.gz"
        
        # Default exclude patterns
        if exclude_patterns is None:
            exclude_patterns = [
                "__pycache__",
                "*.pyc",
                ".git",
                "node_modules",
                ".venv",
                "venv",
                ".agoy/backups",
            ]
        
        # Create tar.gz archive
        files_count = 0
        with tarfile.open(backup_file, "w:gz") as tar:
            for item in project_path.rglob("*"):
                if item.is_file() and not self._should_exclude(item, project_path, exclude_patterns):
                    arcname = item.relative_to(project_path)
                    tar.add(item, arcname=arcname)
                    files_count += 1
        
        # Calculate checksum
        checksum = self._calculate_checksum(backup_file)
        
        # Create backup info
        backup_info = BackupInfo(
            backup_id=backup_id,
            project_path=project_path,
            backup_path=backup_file,
            created_at=datetime.now(),
            version=version,
            size_bytes=backup_file.stat().st_size,
            files_count=files_count,
            checksum=checksum,
            metadata={
                "exclude_patterns": ",".join(exclude_patterns),
            },
        )
        
        # Save backup metadata
        self._save_metadata(backup_info)
        
        return backup_info
    
    def restore_backup(self, backup_id: str, target_path: Optional[Path] = None) -> Path:
        """Restore project from backup.
        
        Args:
            backup_id: Backup ID to restore
            target_path: Target directory (default: original project path)
            
        Returns:
            Path to restored project
        """
        backup_info = self.get_backup_info(backup_id)
        if not backup_info:
            raise ValueError(f"Backup not found: {backup_id}")
        
        restore_path = target_path or backup_info.project_path
        restore_path.mkdir(parents=True, exist_ok=True)
        
        # Extract archive safely (prevent path traversal attacks)
        with tarfile.open(backup_info.backup_path, "r:gz") as tar:
            # Validate all members before extraction
            for member in tar.getmembers():
                # Prevent path traversal: member path must be relative and not escape restore_path
                member_path = Path(restore_path) / member.name
                try:
                    member_path.resolve().relative_to(restore_path.resolve())
                except ValueError:
                    raise ValueError(f"Unsafe member path: {member.name} (path traversal attempt)")
                
                # Prevent absolute paths
                if member.name.startswith('/') or member.name.startswith('..'):
                    raise ValueError(f"Unsafe member path: {member.name} (absolute or parent reference)")
            
            # Safe to extract after validation
            tar.extractall(restore_path, filter='data')  # Python 3.12+ filter for additional safety
        
        return restore_path
    
    def list_backups(self, version: Optional[str] = None) -> List[BackupInfo]:
        """List all backups.
        
        Args:
            version: Filter by version (optional)
            
        Returns:
            List of BackupInfo objects
        """
        backups = []
        for metadata_file in self.backup_dir.glob("*.json"):
            try:
                with open(metadata_file) as f:
                    data = json.load(f)
                    backup_info = self._deserialize_backup_info(data)
                    if version is None or backup_info.version == version:
                        backups.append(backup_info)
            except Exception:
                continue
        
        return sorted(backups, key=lambda b: b.created_at, reverse=True)
    
    def get_backup_info(self, backup_id: str) -> Optional[BackupInfo]:
        """Get backup information.
        
        Args:
            backup_id: Backup ID
            
        Returns:
            BackupInfo object or None if not found
        """
        metadata_file = self.backup_dir / f"agoy-backup-{backup_id}.json"
        if not metadata_file.exists():
            return None
        
        with open(metadata_file) as f:
            data = json.load(f)
            return self._deserialize_backup_info(data)
    
    def delete_backup(self, backup_id: str) -> bool:
        """Delete backup.
        
        Args:
            backup_id: Backup ID to delete
            
        Returns:
            True if deleted successfully
        """
        backup_file = self.backup_dir / f"agoy-backup-{backup_id}.tar.gz"
        metadata_file = self.backup_dir / f"agoy-backup-{backup_id}.json"
        
        deleted = False
        if backup_file.exists():
            backup_file.unlink()
            deleted = True
        
        if metadata_file.exists():
            metadata_file.unlink()
            deleted = True
        
        return deleted
    
    def verify_backup(self, backup_id: str) -> bool:
        """Verify backup integrity.
        
        Args:
            backup_id: Backup ID to verify
            
        Returns:
            True if backup is valid
        """
        backup_info = self.get_backup_info(backup_id)
        if not backup_info:
            return False
        
        if not backup_info.backup_path.exists():
            return False
        
        # Verify checksum
        current_checksum = self._calculate_checksum(backup_info.backup_path)
        return current_checksum == backup_info.checksum
    
    def cleanup_old_backups(self, keep_count: int = 5) -> int:
        """Clean up old backups, keeping only the most recent.
        
        Args:
            keep_count: Number of recent backups to keep
            
        Returns:
            Number of backups deleted
        """
        backups = self.list_backups()
        if len(backups) <= keep_count:
            return 0
        
        deleted_count = 0
        for backup in backups[keep_count:]:
            if self.delete_backup(backup.backup_id):
                deleted_count += 1
        
        return deleted_count
    
    def _generate_backup_id(self) -> str:
        """Generate unique backup ID."""
        timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        return timestamp
    
    def _calculate_checksum(self, file_path: Path) -> str:
        """Calculate SHA256 checksum of file."""
        sha256 = hashlib.sha256()
        with open(file_path, "rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                sha256.update(chunk)
        return sha256.hexdigest()
    
    def _should_exclude(self, path: Path, project_path: Path, patterns: List[str]) -> bool:
        """Check if path should be excluded from backup."""
        relative_path = str(path.relative_to(project_path))
        for pattern in patterns:
            if pattern in relative_path or path.name == pattern:
                return True
        return False
    
    def _save_metadata(self, backup_info: BackupInfo) -> None:
        """Save backup metadata to JSON file."""
        metadata_file = self.backup_dir / f"agoy-backup-{backup_info.backup_id}.json"
        data = {
            "backup_id": backup_info.backup_id,
            "project_path": str(backup_info.project_path),
            "backup_path": str(backup_info.backup_path),
            "created_at": backup_info.created_at.isoformat(),
            "version": backup_info.version,
            "size_bytes": backup_info.size_bytes,
            "files_count": backup_info.files_count,
            "checksum": backup_info.checksum,
            "metadata": backup_info.metadata,
        }
        
        with open(metadata_file, "w") as f:
            json.dump(data, f, indent=2)
    
    def _deserialize_backup_info(self, data: dict) -> BackupInfo:
        """Deserialize backup info from JSON data."""
        return BackupInfo(
            backup_id=data["backup_id"],
            project_path=Path(data["project_path"]),
            backup_path=Path(data["backup_path"]),
            created_at=datetime.fromisoformat(data["created_at"]),
            version=data["version"],
            size_bytes=data["size_bytes"],
            files_count=data["files_count"],
            checksum=data["checksum"],
            metadata=data.get("metadata", {}),
        )
