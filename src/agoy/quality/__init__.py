"""
AGOY Agent - Quality Assurance Module

This module provides comprehensive quality assurance capabilities including:
- Multi-level validation system
- Automated quality gates
- Compliance monitoring
- Quality metrics dashboard
- Automated testing framework

Version: 3.0.0-alpha
Phase: 2 Week 7
"""

from agoy.quality.validation import (
    ValidationLevel,
    ValidationSystem,
    ValidationResult,
    MultiLevelValidator,
)
from agoy.quality.gates import (
    QualityGate,
    QualityGateResult,
    QualityGateSystem,
    GateStatus,
)
from agoy.quality.monitoring import (
    ComplianceMonitor,
    ComplianceReport,
    ComplianceMetric,
    ComplianceLevel,
)
from agoy.quality.metrics import (
    QualityMetrics,
    MetricsDashboard,
    MetricType,
    ProjectQualityScore,
)
from agoy.quality.testing import (
    Executor,
    ExecutionReport,
    ExecutionResult,
    FrameworkType,
    ExecutionStatus,
)

__all__ = [
    # Validation
    "ValidationLevel",
    "ValidationSystem",
    "ValidationResult",
    "MultiLevelValidator",
    # Quality Gates
    "QualityGate",
    "QualityGateResult",
    "QualityGateSystem",
    "GateStatus",
    # Compliance Monitoring
    "ComplianceMonitor",
    "ComplianceReport",
    "ComplianceMetric",
    "ComplianceLevel",
    # Metrics
    "QualityMetrics",
    "MetricsDashboard",
    "MetricType",
    "ProjectQualityScore",
    # Testing
    "Executor",
    "ExecutionReport",
    "ExecutionResult",
    "FrameworkType",
    "ExecutionStatus",
]

__version__ = "3.0.0-alpha"
