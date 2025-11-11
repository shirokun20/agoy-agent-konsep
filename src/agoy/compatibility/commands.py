"""
Command Mapping and Aliasing

Maps v2.x commands to v3.x commands for backward compatibility.
"""

from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass
class CommandMapping:
    """Maps old command to new command"""
    
    old_command: str
    new_command: str
    deprecated_in: str
    removed_in: str
    notes: Optional[str] = None
    
    def get_deprecation_message(self, lang: str = "en") -> str:
        """
        Get deprecation warning message.
        
        Args:
            lang: Language code (en, id)
            
        Returns:
            Deprecation message
        """
        if lang == "id":
            return (
                f"⚠️  Peringatan: Command `{self.old_command}` sudah deprecated sejak v{self.deprecated_in}\n"
                f"   Akan dihapus di v{self.removed_in}. Gunakan `{self.new_command}` sebagai gantinya."
            )
        else:
            return (
                f"⚠️  Warning: Command `{self.old_command}` is deprecated since v{self.deprecated_in}\n"
                f"   Will be removed in v{self.removed_in}. Use `{self.new_command}` instead."
            )


class CommandMapper:
    """Maps and translates commands between versions"""
    
    # Command mappings (v2.x → v3.x)
    MAPPINGS: Dict[str, CommandMapping] = {
        # v2.x command mappings to v3.x Phase 3 commands
        "/agoy.audit": CommandMapping(
            old_command="/agoy.audit",
            new_command="/agoy.quality.validate",
            deprecated_in="3.0.0",
            removed_in="4.0.0",
            notes="Quality validation moved to quality namespace in Phase 3"
        ),
        "/agoy.init": CommandMapping(
            old_command="/agoy.init",
            new_command="/agoy.project.init",
            deprecated_in="3.0.0",
            removed_in="4.0.0",
            notes="Project initialization moved to project namespace"
        ),
        "/agoy.generate": CommandMapping(
            old_command="/agoy.generate",
            new_command="/agoy.project.generate",
            deprecated_in="3.0.0",
            removed_in="4.0.0",
            notes="Bundle generation moved to project namespace"
        ),
    }
    
    @classmethod
    def map_command(cls, old_command: str) -> Optional[str]:
        """
        Map old command to new command.
        
        Args:
            old_command: Old command name
            
        Returns:
            New command name, or None if no mapping exists
        """
        mapping = cls.MAPPINGS.get(old_command)
        return mapping.new_command if mapping else None
    
    @classmethod
    def get_mapping(cls, old_command: str) -> Optional[CommandMapping]:
        """
        Get command mapping details.
        
        Args:
            old_command: Old command name
            
        Returns:
            CommandMapping if exists, None otherwise
        """
        return cls.MAPPINGS.get(old_command)
    
    @classmethod
    def is_deprecated(cls, command: str) -> bool:
        """
        Check if command is deprecated.
        
        Args:
            command: Command name
            
        Returns:
            True if deprecated, False otherwise
        """
        return command in cls.MAPPINGS
    
    @classmethod
    def get_all_deprecated(cls) -> List[str]:
        """
        Get all deprecated commands.
        
        Returns:
            List of deprecated command names
        """
        return list(cls.MAPPINGS.keys())
    
    @classmethod
    def add_mapping(
        cls,
        old_command: str,
        new_command: str,
        deprecated_in: str,
        removed_in: str,
        notes: Optional[str] = None
    ) -> None:
        """
        Add a command mapping.
        
        Args:
            old_command: Old command name
            new_command: New command name
            deprecated_in: Version when deprecated
            removed_in: Version when will be removed
            notes: Optional notes
        """
        cls.MAPPINGS[old_command] = CommandMapping(
            old_command=old_command,
            new_command=new_command,
            deprecated_in=deprecated_in,
            removed_in=removed_in,
            notes=notes
        )


def get_command_mapping(command: str) -> Optional[CommandMapping]:
    """
    Get command mapping for a command.
    
    Args:
        command: Command name
        
    Returns:
        CommandMapping if exists, None otherwise
    """
    return CommandMapper.get_mapping(command)


def translate_command(command: str, warn: bool = True) -> str:
    """
    Translate old command to new command.
    
    Args:
        command: Original command
        warn: Whether to print deprecation warning
        
    Returns:
        Translated command (or original if no mapping)
    """
    mapping = CommandMapper.get_mapping(command)
    
    if mapping:
        if warn:
            print(mapping.get_deprecation_message())
        return mapping.new_command
    
    return command
