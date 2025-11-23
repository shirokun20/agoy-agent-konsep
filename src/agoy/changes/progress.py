"""
Change Progress Tracking

Tracks progress for change implementations:
- Task completion tracking
- Time tracking and velocity
- Blocker management
- Progress persistence
"""

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional
import json

from agoy.changes.models import ChangeProposal, ChangeState, TaskStatus


@dataclass
class ChangeProgress:
    """Progress tracking for a single change"""
    
    change_id: str
    total_tasks: int = 0
    completed_tasks: int = 0
    in_progress_tasks: int = 0
    blocked_tasks: int = 0
    started_at: Optional[datetime] = None
    last_updated: Optional[datetime] = None
    estimated_completion: Optional[datetime] = None
    time_spent_hours: float = 0.0
    blockers: List[str] = field(default_factory=list)
    notes: List[str] = field(default_factory=list)
    
    @property
    def completion_percentage(self) -> float:
        """Calculate completion percentage"""
        if self.total_tasks == 0:
            return 0.0
        return (self.completed_tasks / self.total_tasks) * 100
    
    @property
    def is_complete(self) -> bool:
        """Check if change is complete"""
        return self.completed_tasks >= self.total_tasks and self.total_tasks > 0
    
    @property
    def has_blockers(self) -> bool:
        """Check if change has blockers"""
        return len(self.blockers) > 0 or self.blocked_tasks > 0
    
    @property
    def velocity(self) -> float:
        """Calculate velocity (tasks per day)"""
        if not self.started_at or not self.last_updated:
            return 0.0
        
        days_elapsed = (self.last_updated - self.started_at).total_seconds() / 86400
        if days_elapsed == 0:
            return 0.0
        
        return self.completed_tasks / days_elapsed
    
    @property
    def estimated_days_remaining(self) -> Optional[float]:
        """Estimate days remaining based on velocity"""
        if self.velocity == 0:
            return None
        
        remaining_tasks = self.total_tasks - self.completed_tasks
        return remaining_tasks / self.velocity
    
    def to_dict(self) -> Dict:
        """Convert to dictionary for serialization"""
        return {
            "change_id": self.change_id,
            "total_tasks": self.total_tasks,
            "completed_tasks": self.completed_tasks,
            "in_progress_tasks": self.in_progress_tasks,
            "blocked_tasks": self.blocked_tasks,
            "completion_percentage": self.completion_percentage,
            "started_at": self.started_at.isoformat() if self.started_at else None,
            "last_updated": self.last_updated.isoformat() if self.last_updated else None,
            "estimated_completion": self.estimated_completion.isoformat() if self.estimated_completion else None,
            "time_spent_hours": self.time_spent_hours,
            "velocity": self.velocity,
            "estimated_days_remaining": self.estimated_days_remaining,
            "is_complete": self.is_complete,
            "has_blockers": self.has_blockers,
            "blockers": self.blockers,
            "notes": self.notes,
        }
    
    @classmethod
    def from_dict(cls, data: Dict) -> "ChangeProgress":
        """Create from dictionary"""
        return cls(
            change_id=data["change_id"],
            total_tasks=data.get("total_tasks", 0),
            completed_tasks=data.get("completed_tasks", 0),
            in_progress_tasks=data.get("in_progress_tasks", 0),
            blocked_tasks=data.get("blocked_tasks", 0),
            started_at=datetime.fromisoformat(data["started_at"]) if data.get("started_at") else None,
            last_updated=datetime.fromisoformat(data["last_updated"]) if data.get("last_updated") else None,
            estimated_completion=datetime.fromisoformat(data["estimated_completion"]) if data.get("estimated_completion") else None,
            time_spent_hours=data.get("time_spent_hours", 0.0),
            blockers=data.get("blockers", []),
            notes=data.get("notes", []),
        )


class ChangeProgressTracker:
    """Tracks progress for all changes in a project"""
    
    def __init__(self, project_path: Path):
        """
        Initialize progress tracker
        
        Args:
            project_path: Path to project root
        """
        self.project_path = project_path
        self.changes_path = project_path / "agoy-changes"
        self.progress_file = self.changes_path / ".progress.json"
        self.progress_cache: Dict[str, ChangeProgress] = {}
        
        # Load existing progress
        self.load_progress()
    
    def get_or_create_progress(self, change_id: str) -> ChangeProgress:
        """
        Get or create progress for a change
        
        Args:
            change_id: Change identifier
            
        Returns:
            ChangeProgress object
        """
        if change_id not in self.progress_cache:
            self.progress_cache[change_id] = ChangeProgress(
                change_id=change_id,
                started_at=datetime.now(),
                last_updated=datetime.now(),
            )
        return self.progress_cache[change_id]
    
    def update_from_proposal(self, proposal: ChangeProposal) -> ChangeProgress:
        """
        Update progress from change proposal
        
        Args:
            proposal: Change proposal
            
        Returns:
            Updated progress
        """
        progress = self.get_or_create_progress(proposal.change_id)
        
        # Update task counts
        if proposal.tasks:
            progress.total_tasks = len(proposal.tasks)
            progress.completed_tasks = sum(
                1 for task in proposal.tasks 
                if task.status == TaskStatus.COMPLETED
            )
            progress.in_progress_tasks = sum(
                1 for task in proposal.tasks 
                if task.status == TaskStatus.IN_PROGRESS
            )
            progress.blocked_tasks = sum(
                1 for task in proposal.tasks 
                if task.status == TaskStatus.BLOCKED
            )
        
        progress.last_updated = datetime.now()
        
        # Save updated progress
        self.save_progress()
        
        return progress
    
    def add_blocker(self, change_id: str, blocker: str) -> None:
        """
        Add a blocker to a change
        
        Args:
            change_id: Change identifier
            blocker: Blocker description
        """
        progress = self.get_or_create_progress(change_id)
        if blocker not in progress.blockers:
            progress.blockers.append(blocker)
        progress.last_updated = datetime.now()
        self.save_progress()
    
    def remove_blocker(self, change_id: str, blocker: str) -> None:
        """
        Remove a blocker from a change
        
        Args:
            change_id: Change identifier
            blocker: Blocker description
        """
        progress = self.get_or_create_progress(change_id)
        if blocker in progress.blockers:
            progress.blockers.remove(blocker)
        progress.last_updated = datetime.now()
        self.save_progress()
    
    def add_time(self, change_id: str, hours: float) -> None:
        """
        Add time spent on a change
        
        Args:
            change_id: Change identifier
            hours: Hours spent
        """
        progress = self.get_or_create_progress(change_id)
        progress.time_spent_hours += hours
        progress.last_updated = datetime.now()
        self.save_progress()
    
    def add_note(self, change_id: str, note: str) -> None:
        """
        Add a progress note
        
        Args:
            change_id: Change identifier
            note: Progress note
        """
        progress = self.get_or_create_progress(change_id)
        timestamped_note = f"[{datetime.now().strftime('%Y-%m-%d %H:%M')}] {note}"
        progress.notes.append(timestamped_note)
        progress.last_updated = datetime.now()
        self.save_progress()
    
    def estimate_completion(self, change_id: str) -> Optional[datetime]:
        """
        Estimate completion date for a change
        
        Args:
            change_id: Change identifier
            
        Returns:
            Estimated completion date or None
        """
        progress = self.get_or_create_progress(change_id)
        
        if progress.estimated_days_remaining is None:
            return None
        
        return datetime.now() + timedelta(days=progress.estimated_days_remaining)
    
    def get_progress(self, change_id: str) -> Optional[ChangeProgress]:
        """
        Get progress for a change
        
        Args:
            change_id: Change identifier
            
        Returns:
            ChangeProgress or None if not found
        """
        return self.progress_cache.get(change_id)
    
    def list_all_progress(self) -> List[ChangeProgress]:
        """
        Get all tracked progress
        
        Returns:
            List of all progress objects
        """
        return list(self.progress_cache.values())
    
    def get_active_changes_progress(self) -> List[ChangeProgress]:
        """
        Get progress for active (incomplete) changes
        
        Returns:
            List of progress for incomplete changes
        """
        return [p for p in self.progress_cache.values() if not p.is_complete]
    
    def get_blocked_changes(self) -> List[ChangeProgress]:
        """
        Get changes with blockers
        
        Returns:
            List of progress for blocked changes
        """
        return [p for p in self.progress_cache.values() if p.has_blockers]
    
    def save_progress(self) -> None:
        """Save progress to file"""
        if not self.changes_path.exists():
            self.changes_path.mkdir(parents=True, exist_ok=True)
        
        data = {
            "version": "1.0",
            "last_updated": datetime.now().isoformat(),
            "changes": {
                change_id: progress.to_dict()
                for change_id, progress in self.progress_cache.items()
            }
        }
        
        self.progress_file.write_text(json.dumps(data, indent=2))
    
    def load_progress(self) -> None:
        """Load progress from file"""
        if not self.progress_file.exists():
            return
        
        try:
            data = json.loads(self.progress_file.read_text())
            
            for change_id, progress_data in data.get("changes", {}).items():
                self.progress_cache[change_id] = ChangeProgress.from_dict(progress_data)
        except Exception:
            pass  # Ignore load errors
    
    def generate_progress_report(self) -> str:
        """
        Generate a text progress report
        
        Returns:
            Formatted progress report
        """
        lines = []
        lines.append("=" * 70)
        lines.append("CHANGE PROGRESS REPORT")
        lines.append("=" * 70)
        lines.append("")
        
        active = self.get_active_changes_progress()
        blocked = self.get_blocked_changes()
        completed = [p for p in self.progress_cache.values() if p.is_complete]
        
        lines.append(f"📊 Summary")
        lines.append(f"   Active Changes: {len(active)}")
        lines.append(f"   Completed Changes: {len(completed)}")
        lines.append(f"   Blocked Changes: {len(blocked)}")
        lines.append("")
        
        if active:
            lines.append("🔄 Active Changes")
            lines.append("-" * 70)
            for progress in active:
                status = "⚠️" if progress.has_blockers else "✅"
                lines.append(f"   {status} {progress.change_id}")
                lines.append(f"      Progress: {progress.completion_percentage:.1f}% ({progress.completed_tasks}/{progress.total_tasks} tasks)")
                lines.append(f"      Velocity: {progress.velocity:.2f} tasks/day")
                if progress.estimated_days_remaining:
                    lines.append(f"      ETA: {progress.estimated_days_remaining:.1f} days")
                if progress.blockers:
                    lines.append(f"      Blockers: {', '.join(progress.blockers)}")
                lines.append("")
        
        if blocked:
            lines.append("⚠️  Blocked Changes")
            lines.append("-" * 70)
            for progress in blocked:
                lines.append(f"   • {progress.change_id}")
                lines.append(f"      Blockers: {', '.join(progress.blockers)}")
                lines.append("")
        
        lines.append("=" * 70)
        lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append("=" * 70)
        
        return "\n".join(lines)
