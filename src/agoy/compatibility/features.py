"""
Feature Flags System

Provides feature flag management for gradual rollout of new features.
"""

import json
from dataclasses import dataclass
from enum import Enum
from pathlib import Path
from typing import Dict, Optional


class FeatureState(str, Enum):
    """Feature flag states"""
    
    ENABLED = "enabled"
    DISABLED = "disabled"
    EXPERIMENTAL = "experimental"
    BETA = "beta"


@dataclass
class Feature:
    """Feature flag definition"""
    
    name: str
    description: str
    state: FeatureState
    minimum_version: str
    default_enabled: bool = False
    
    def is_enabled(self) -> bool:
        """Check if feature is enabled"""
        return self.state == FeatureState.ENABLED or (
            self.state == FeatureState.BETA and self.default_enabled
        )
    
    def is_experimental(self) -> bool:
        """Check if feature is experimental"""
        return self.state == FeatureState.EXPERIMENTAL
    
    def is_beta(self) -> bool:
        """Check if feature is in beta"""
        return self.state == FeatureState.BETA


class FeatureFlags:
    """Manages feature flags"""
    
    # Default feature flags
    _features: Dict[str, Feature] = {
        "constitutional_framework": Feature(
            name="constitutional_framework",
            description="Constitutional framework for project governance",
            state=FeatureState.ENABLED,
            minimum_version="3.0.0",
            default_enabled=True
        ),
        "change_management": Feature(
            name="change_management",
            description="Change management system with state tracking",
            state=FeatureState.ENABLED,
            minimum_version="3.0.0",
            default_enabled=True
        ),
        "workflow_engine": Feature(
            name="workflow_engine",
            description="Multi-phase workflow engine",
            state=FeatureState.ENABLED,
            minimum_version="3.0.0",
            default_enabled=True
        ),
        "quality_gates": Feature(
            name="quality_gates",
            description="Automated quality gates for workflow phases",
            state=FeatureState.ENABLED,
            minimum_version="3.0.0",
            default_enabled=True
        ),
        "analytics_dashboard": Feature(
            name="analytics_dashboard",
            description="Project analytics and reporting dashboard",
            state=FeatureState.ENABLED,
            minimum_version="3.0.0",
            default_enabled=True
        ),
        "v2_compatibility": Feature(
            name="v2_compatibility",
            description="Backward compatibility with v2.x",
            state=FeatureState.ENABLED,
            minimum_version="3.0.0",
            default_enabled=True
        ),
    }
    
    _config_path: Optional[Path] = None
    
    @classmethod
    def is_enabled(cls, feature_name: str) -> bool:
        """
        Check if feature is enabled.
        
        Args:
            feature_name: Feature flag name
            
        Returns:
            True if enabled, False otherwise
        """
        feature = cls._features.get(feature_name)
        return feature.is_enabled() if feature else False
    
    @classmethod
    def enable(cls, feature_name: str) -> None:
        """
        Enable a feature.
        
        Args:
            feature_name: Feature flag name
        """
        if feature_name in cls._features:
            cls._features[feature_name].state = FeatureState.ENABLED
            cls._save_config()
    
    @classmethod
    def disable(cls, feature_name: str) -> None:
        """
        Disable a feature.
        
        Args:
            feature_name: Feature flag name
        """
        if feature_name in cls._features:
            cls._features[feature_name].state = FeatureState.DISABLED
            cls._save_config()
    
    @classmethod
    def set_state(cls, feature_name: str, state: FeatureState) -> None:
        """
        Set feature state.
        
        Args:
            feature_name: Feature flag name
            state: New state
        """
        if feature_name in cls._features:
            cls._features[feature_name].state = state
            cls._save_config()
    
    @classmethod
    def get_feature(cls, feature_name: str) -> Optional[Feature]:
        """
        Get feature details.
        
        Args:
            feature_name: Feature flag name
            
        Returns:
            Feature object, or None if not found
        """
        return cls._features.get(feature_name)
    
    @classmethod
    def get_all_features(cls) -> Dict[str, Feature]:
        """
        Get all features.
        
        Returns:
            Dictionary of all features
        """
        return cls._features.copy()
    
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
        """Load feature flags from config file"""
        if cls._config_path is None or not cls._config_path.exists():
            return
        
        try:
            with open(cls._config_path) as f:
                config = json.load(f)
            
            for name, data in config.get("features", {}).items():
                if name in cls._features:
                    cls._features[name].state = FeatureState(data["state"])
        except Exception:
            pass  # Use defaults if can't load
    
    @classmethod
    def _save_config(cls) -> None:
        """Save feature flags to config file"""
        if cls._config_path is None:
            return
        
        try:
            cls._config_path.parent.mkdir(parents=True, exist_ok=True)
            
            config = {
                "features": {
                    name: {
                        "name": feature.name,
                        "description": feature.description,
                        "state": feature.state.value,
                        "minimum_version": feature.minimum_version,
                        "default_enabled": feature.default_enabled
                    }
                    for name, feature in cls._features.items()
                }
            }
            
            with open(cls._config_path, "w") as f:
                json.dump(config, f, indent=2)
        except Exception:
            pass  # Silently fail if can't save


def is_feature_enabled(feature_name: str) -> bool:
    """
    Check if feature is enabled.
    
    Args:
        feature_name: Feature flag name
        
    Returns:
        True if enabled, False otherwise
    """
    return FeatureFlags.is_enabled(feature_name)
