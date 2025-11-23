"""
Compatibility Mode Management

Manages compatibility mode settings for v2.x and v3.x coexistence.
"""

import json
from dataclasses import dataclass
from datetime import datetime, timedelta
from enum import Enum
from pathlib import Path
from typing import Optional


class CompatibilityLevel(str, Enum):
    """Compatibility levels"""
    
    STRICT = "strict"  # v3.x only, no backward compatibility
    NORMAL = "normal"  # v3.x with deprecation warnings
    LEGACY = "legacy"  # Full v2.x compatibility (6-month window)


@dataclass
class CompatibilityConfig:
    """Compatibility configuration"""
    
    level: CompatibilityLevel
    expires_at: Optional[datetime] = None
    warn_before_removal: bool = True
    auto_translate_commands: bool = True
    
    @property
    def expiry_date(self) -> Optional[datetime]:
        """Alias for expires_at for backward compatibility"""
        return self.expires_at
    
    def is_expired(self) -> bool:
        """Check if compatibility period has expired"""
        if self.expires_at is None:
            return False
        return datetime.now() > self.expires_at
    
    def days_until_expiry(self) -> Optional[int]:
        """Get days until compatibility expires"""
        if self.expires_at is None:
            return None
        delta = self.expires_at - datetime.now()
        return max(0, delta.days)


class CompatibilityMode:
    """Manages compatibility mode"""
    
    _config: CompatibilityConfig = CompatibilityConfig(
        level=CompatibilityLevel.NORMAL,
        warn_before_removal=True,
        auto_translate_commands=True
    )
    _config_path: Optional[Path] = None
    
    @classmethod
    def get_level(cls) -> CompatibilityLevel:
        """
        Get current compatibility level.
        
        Returns:
            Current compatibility level
        """
        return cls._config.level
    
    @classmethod
    def set_level(cls, level: CompatibilityLevel, duration_months: int = 6) -> None:
        """
        Set compatibility level.
        
        Args:
            level: Compatibility level
            duration_months: Duration in months (for LEGACY mode)
        """
        cls._config.level = level
        
        if level == CompatibilityLevel.LEGACY:
            cls._config.expires_at = datetime.now() + timedelta(days=30 * duration_months)
        else:
            cls._config.expires_at = None
        
        cls._save_config()
    
    @classmethod
    def enable_v2_compatibility(cls, duration_months: int = 6) -> None:
        """
        Enable full v2.x compatibility.
        
        Args:
            duration_months: Duration in months
        """
        cls.set_level(CompatibilityLevel.LEGACY, duration_months)
    
    @classmethod
    def disable_v2_compatibility(cls) -> None:
        """Disable v2.x compatibility (strict v3.x mode)"""
        cls.set_level(CompatibilityLevel.STRICT)
    
    @classmethod
    def is_v2_compatible(cls) -> bool:
        """
        Check if v2.x compatibility is enabled.
        
        Returns:
            True if enabled, False otherwise
        """
        if cls._config.is_expired():
            return False
        return cls._config.level in (CompatibilityLevel.NORMAL, CompatibilityLevel.LEGACY)
    
    @classmethod
    def is_strict_mode(cls) -> bool:
        """
        Check if strict mode (v3.x only).
        
        Returns:
            True if strict, False otherwise
        """
        return cls._config.level == CompatibilityLevel.STRICT
    
    @classmethod
    def should_warn(cls) -> bool:
        """
        Check if should warn about deprecated features.
        
        Returns:
            True if should warn, False otherwise
        """
        return cls._config.warn_before_removal
    
    @classmethod
    def should_auto_translate(cls) -> bool:
        """
        Check if should auto-translate commands.
        
        Returns:
            True if should translate, False otherwise
        """
        return cls._config.auto_translate_commands
    
    @classmethod
    def get_config(cls) -> CompatibilityConfig:
        """
        Get compatibility configuration.
        
        Returns:
            Current configuration
        """
        return cls._config
    
    @classmethod
    def set_config_path(cls, path: Path) -> None:
        """
        Set configuration file path.
        
        Args:
            path: Path to config file
        """
        cls._config_path = path
        cls._load_config()
    
    @classmethod
    def _load_config(cls) -> None:
        """Load compatibility config from file"""
        if cls._config_path is None or not cls._config_path.exists():
            return
        
        try:
            with open(cls._config_path) as f:
                data = json.load(f)
            
            cls._config = CompatibilityConfig(
                level=CompatibilityLevel(data["level"]),
                expires_at=datetime.fromisoformat(data["expires_at"]) if data.get("expires_at") else None,
                warn_before_removal=data.get("warn_before_removal", True),
                auto_translate_commands=data.get("auto_translate_commands", True)
            )
        except Exception:
            pass  # Use defaults if can't load
    
    @classmethod
    def _save_config(cls) -> None:
        """Save compatibility config to file"""
        if cls._config_path is None:
            return
        
        try:
            cls._config_path.parent.mkdir(parents=True, exist_ok=True)
            
            data = {
                "level": cls._config.level.value,
                "expires_at": cls._config.expires_at.isoformat() if cls._config.expires_at else None,
                "warn_before_removal": cls._config.warn_before_removal,
                "auto_translate_commands": cls._config.auto_translate_commands
            }
            
            with open(cls._config_path, "w") as f:
                json.dump(data, f, indent=2)
        except Exception:
            pass  # Silently fail if can't save
    
    @classmethod
    def get_expiry_warning(cls, lang: str = "en") -> Optional[str]:
        """
        Get warning message if compatibility is expiring soon.
        
        Args:
            lang: Language code
            
        Returns:
            Warning message, or None if not applicable
        """
        if cls._config.expires_at is None:
            return None
        
        days = cls._config.days_until_expiry()
        if days is None or days > 30:
            return None
        
        if lang == "id":
            return (
                f"⚠️  Mode kompatibilitas v2.x akan berakhir dalam {days} hari.\n"
                f"   Segera migrasikan project Anda ke v3.x."
            )
        else:
            return (
                f"⚠️  v2.x compatibility mode expires in {days} days.\n"
                f"   Please migrate your project to v3.x soon."
            )


def get_compatibility_mode() -> CompatibilityLevel:
    """
    Get current compatibility mode.
    
    Returns:
        Current compatibility level
    """
    return CompatibilityMode.get_level()
