"""
Deprecation Management System

Provides @deprecated decorator and deprecation tracking for functions, classes, and modules.
"""

import functools
import warnings
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional


@dataclass
class DeprecationInfo:
    """Information about a deprecated item"""
    
    name: str
    deprecated_in: str
    removed_in: str
    reason: str
    replacement: Optional[str] = None
    timestamp: datetime = field(default_factory=datetime.now)
    
    def get_message(self, lang: str = "en") -> str:
        """
        Get deprecation message.
        
        Args:
            lang: Language code (en, id)
            
        Returns:
            Deprecation message
        """
        if lang == "id":
            msg = (
                f"⚠️  {self.name} sudah deprecated sejak v{self.deprecated_in} "
                f"dan akan dihapus di v{self.removed_in}.\n"
                f"   Alasan: {self.reason}"
            )
            if self.replacement:
                msg += f"\n   Gunakan {self.replacement} sebagai gantinya."
        else:
            msg = (
                f"⚠️  {self.name} is deprecated since v{self.deprecated_in} "
                f"and will be removed in v{self.removed_in}.\n"
                f"   Reason: {self.reason}"
            )
            if self.replacement:
                msg += f"\n   Use {self.replacement} instead."
        
        return msg


class DeprecationManager:
    """Manages deprecation tracking and warnings"""
    
    _deprecations: Dict[str, DeprecationInfo] = {}
    _warned: set = set()
    _log_path: Optional[Path] = None
    
    @classmethod
    def register(
        cls,
        name: str,
        deprecated_in: str,
        removed_in: str,
        reason: str,
        replacement: Optional[str] = None
    ) -> None:
        """
        Register a deprecation.
        
        Args:
            name: Name of deprecated item
            deprecated_in: Version when deprecated
            removed_in: Version when will be removed
            reason: Reason for deprecation
            replacement: Optional replacement suggestion
        """
        info = DeprecationInfo(
            name=name,
            deprecated_in=deprecated_in,
            removed_in=removed_in,
            reason=reason,
            replacement=replacement
        )
        cls._deprecations[name] = info
        cls._log_deprecation(info)
    
    @classmethod
    def warn(cls, name: str, lang: str = "en", once: bool = True) -> None:
        """
        Issue deprecation warning.
        
        Args:
            name: Name of deprecated item
            lang: Language for message
            once: Whether to warn only once
        """
        if name not in cls._deprecations:
            return
        
        # Check if already warned
        if once and name in cls._warned:
            return
        
        info = cls._deprecations[name]
        message = info.get_message(lang)
        
        warnings.warn(message, DeprecationWarning, stacklevel=2)
        cls._warned.add(name)
    
    @classmethod
    def get_deprecations(cls) -> List[DeprecationInfo]:
        """
        Get all registered deprecations.
        
        Returns:
            List of deprecation info
        """
        return list(cls._deprecations.values())
    
    @classmethod
    def is_deprecated(cls, name: str) -> bool:
        """
        Check if item is deprecated.
        
        Args:
            name: Item name
            
        Returns:
            True if deprecated, False otherwise
        """
        return name in cls._deprecations
    
    @classmethod
    def set_log_path(cls, path: Path) -> None:
        """
        Set path for deprecation log file.
        
        Args:
            path: Path to log file
        """
        cls._log_path = path
    
    @classmethod
    def _log_deprecation(cls, info: DeprecationInfo) -> None:
        """
        Log deprecation to file.
        
        Args:
            info: Deprecation info
        """
        if cls._log_path is None:
            return
        
        try:
            cls._log_path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(cls._log_path, "a") as f:
                f.write(f"[{info.timestamp.isoformat()}] {info.name}: {info.get_message()}\n")
        except Exception:
            pass  # Silently fail if can't log


def deprecated(
    deprecated_in: str,
    removed_in: str,
    reason: str,
    replacement: Optional[str] = None,
    lang: str = "en"
) -> Callable:
    """
    Decorator to mark functions/classes as deprecated.
    
    Args:
        deprecated_in: Version when deprecated
        removed_in: Version when will be removed
        reason: Reason for deprecation
        replacement: Optional replacement suggestion
        lang: Language for warnings
        
    Returns:
        Decorator function
        
    Example:
        @deprecated(
            deprecated_in="3.0.0",
            removed_in="11.0.0",
            reason="Use new API",
            replacement="new_function()"
        )
        def old_function():
            pass
    """
    def decorator(obj: Any) -> Any:
        name = getattr(obj, "__qualname__", getattr(obj, "__name__", str(obj)))
        
        # Register deprecation
        DeprecationManager.register(
            name=name,
            deprecated_in=deprecated_in,
            removed_in=removed_in,
            reason=reason,
            replacement=replacement
        )
        
        # Wrap function/method
        if callable(obj):
            @functools.wraps(obj)
            def wrapper(*args: Any, **kwargs: Any) -> Any:
                DeprecationManager.warn(name, lang=lang, once=True)
                return obj(*args, **kwargs)
            return wrapper
        
        # For classes, wrap __init__
        if isinstance(obj, type):
            original_init = obj.__init__
            
            @functools.wraps(original_init)
            def new_init(self: Any, *args: Any, **kwargs: Any) -> None:
                DeprecationManager.warn(name, lang=lang, once=True)
                original_init(self, *args, **kwargs)
            
            obj.__init__ = new_init
        
        return obj
    
    return decorator


def get_migration_suggestion(deprecated_item: str) -> Optional[str]:
    """
    Get migration suggestion for deprecated item.
    
    Args:
        deprecated_item: Name of deprecated item
        
    Returns:
        Migration suggestion, or None if not found
    """
    if DeprecationManager.is_deprecated(deprecated_item):
        info = DeprecationManager._deprecations[deprecated_item]
        return info.replacement
    return None
