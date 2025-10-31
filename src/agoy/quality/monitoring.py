"""
Compliance Monitoring System

Tracks compliance metrics over time and generates compliance reports:
- Constitutional compliance monitoring
- Spec compliance tracking
- Quality standards adherence
- Trend analysis
"""

from enum import Enum
from typing import List, Dict, Any, Optional
from pathlib import Path
from datetime import datetime, timedelta

from pydantic import BaseModel, Field, ConfigDict

from agoy.quality.validation import ValidationSystem


class ComplianceLevel(str, Enum):
    """Compliance level enumeration"""

    EXCELLENT = "excellent"  # 95-100%
    GOOD = "good"  # 80-94%
    ACCEPTABLE = "acceptable"  # 60-79%
    POOR = "poor"  # 40-59%
    CRITICAL = "critical"  # 0-39%


class ComplianceMetric(BaseModel):
    """Single compliance metric"""

    model_config = ConfigDict(use_enum_values=True)

    name: str
    category: str
    value: float  # 0.0-100.0
    level: ComplianceLevel
    timestamp: datetime = Field(default_factory=datetime.now)
    trend: Optional[str] = None  # "improving", "stable", "declining"
    details: Dict[str, Any] = Field(default_factory=dict)

    @property
    def is_compliant(self) -> bool:
        """Check if metric is compliant (>= 60%)"""
        return self.value >= 60.0

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "name": self.name,
            "category": self.category,
            "value": self.value,
            "level": self.level,
            "timestamp": self.timestamp.isoformat(),
            "trend": self.trend,
            "details": self.details,
        }


class ComplianceReport(BaseModel):
    """Compliance monitoring report"""

    model_config = ConfigDict(use_enum_values=True)

    project_name: str
    timestamp: datetime = Field(default_factory=datetime.now)
    overall_score: float  # 0.0-100.0
    overall_level: ComplianceLevel
    metrics: List[ComplianceMetric] = Field(default_factory=list)
    recommendations: List[str] = Field(default_factory=list)
    period_start: Optional[datetime] = None
    period_end: Optional[datetime] = None

    @property
    def compliance_rate(self) -> float:
        """Calculate percentage of compliant metrics"""
        if not self.metrics:
            return 0.0
        compliant_count = sum(1 for m in self.metrics if m.is_compliant)
        return (compliant_count / len(self.metrics)) * 100

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "project_name": self.project_name,
            "timestamp": self.timestamp.isoformat(),
            "overall_score": self.overall_score,
            "overall_level": self.overall_level,
            "compliance_rate": self.compliance_rate,
            "metrics": [m.to_dict() for m in self.metrics],
            "recommendations": self.recommendations,
            "period_start": self.period_start.isoformat() if self.period_start else None,
            "period_end": self.period_end.isoformat() if self.period_end else None,
        }


class ComplianceMonitor:
    """Compliance monitoring system"""

    def __init__(self, project_path: Path, project_name: str = "Unknown Project"):
        """
        Initialize compliance monitor

        Args:
            project_path: Path to project root
            project_name: Project name
        """
        self.project_path = project_path
        self.project_name = project_name
        self.validation_system = ValidationSystem(project_path)
        self.history_file = project_path / ".agoy" / "compliance-history.json"

    def calculate_compliance_level(self, score: float) -> ComplianceLevel:
        """
        Calculate compliance level from score

        Args:
            score: Compliance score (0-100)

        Returns:
            Compliance level
        """
        if score >= 95:
            return ComplianceLevel.EXCELLENT
        elif score >= 80:
            return ComplianceLevel.GOOD
        elif score >= 60:
            return ComplianceLevel.ACCEPTABLE
        elif score >= 40:
            return ComplianceLevel.POOR
        else:
            return ComplianceLevel.CRITICAL

    def monitor_constitutional_compliance(self) -> ComplianceMetric:
        """
        Monitor constitutional compliance

        Returns:
            Compliance metric
        """
        validation_results = self.validation_system.validate_all()
        constitutional_results = validation_results.get("constitutional", [])

        total_checks = len(constitutional_results) if constitutional_results else 1
        errors = sum(1 for r in constitutional_results if r.is_error)
        warnings = sum(1 for r in constitutional_results if r.is_warning)

        # Calculate score (errors are -100%, warnings are -50%)
        score = max(0.0, 100.0 - (errors * 100 / total_checks) - (warnings * 50 / total_checks))
        level = self.calculate_compliance_level(score)

        return ComplianceMetric(
            name="Constitutional Compliance",
            category="governance",
            value=score,
            level=level,
            details={"total_checks": total_checks, "errors": errors, "warnings": warnings},
        )

    def monitor_specification_compliance(self) -> ComplianceMetric:
        """
        Monitor specification compliance

        Returns:
            Compliance metric
        """
        specs_dir = self.project_path / "agoy-specs"
        if not specs_dir.exists():
            return ComplianceMetric(
                name="Specification Compliance",
                category="documentation",
                value=0.0,
                level=ComplianceLevel.CRITICAL,
                details={"error": "Specifications directory not found"},
            )

        import json

        spec_files = list(specs_dir.rglob("*.json"))
        if not spec_files:
            return ComplianceMetric(
                name="Specification Compliance",
                category="documentation",
                value=0.0,
                level=ComplianceLevel.CRITICAL,
                details={"error": "No specifications found"},
            )

        total_specs = len(spec_files)
        complete_specs = 0

        for spec_file in spec_files:
            try:
                spec_data = json.loads(spec_file.read_text())
                # Check completeness
                has_requirements = bool(spec_data.get("requirements"))
                has_acceptance_criteria = bool(spec_data.get("acceptance_criteria"))
                has_description = bool(spec_data.get("description"))

                if has_requirements and has_acceptance_criteria and has_description:
                    complete_specs += 1
            except Exception:
                pass

        score = (complete_specs / total_specs) * 100
        level = self.calculate_compliance_level(score)

        return ComplianceMetric(
            name="Specification Compliance",
            category="documentation",
            value=score,
            level=level,
            details={"total_specs": total_specs, "complete_specs": complete_specs},
        )

    def monitor_code_quality_compliance(self) -> ComplianceMetric:
        """
        Monitor code quality compliance

        Returns:
            Compliance metric
        """
        src_dir = self.project_path / "src"
        if not src_dir.exists():
            return ComplianceMetric(
                name="Code Quality Compliance",
                category="quality",
                value=0.0,
                level=ComplianceLevel.CRITICAL,
                details={"error": "Source directory not found"},
            )

        py_files = list(src_dir.rglob("*.py"))
        if not py_files:
            return ComplianceMetric(
                name="Code Quality Compliance",
                category="quality",
                value=0.0,
                level=ComplianceLevel.CRITICAL,
                details={"error": "No Python files found"},
            )

        # Simple quality checks
        total_files = len(py_files)
        quality_files = 0

        for py_file in py_files:
            try:
                content = py_file.read_text()
                # Check for basic quality indicators
                has_docstring = '"""' in content or "'''" in content
                has_type_hints = "->" in content or ": " in content
                has_imports = "import " in content

                if has_docstring and has_type_hints and has_imports:
                    quality_files += 1
            except Exception:
                pass

        score = (quality_files / total_files) * 100
        level = self.calculate_compliance_level(score)

        return ComplianceMetric(
            name="Code Quality Compliance",
            category="quality",
            value=score,
            level=level,
            details={"total_files": total_files, "quality_files": quality_files},
        )

    def monitor_test_coverage_compliance(self) -> ComplianceMetric:
        """
        Monitor test coverage compliance

        Returns:
            Compliance metric
        """
        tests_dir = self.project_path / "tests"
        src_dir = self.project_path / "src"

        if not tests_dir.exists():
            return ComplianceMetric(
                name="Test Coverage Compliance",
                category="quality",
                value=0.0,
                level=ComplianceLevel.CRITICAL,
                details={"error": "Tests directory not found"},
            )

        test_files = list(tests_dir.rglob("test_*.py"))
        src_files = list(src_dir.rglob("*.py")) if src_dir.exists() else []

        if not src_files:
            return ComplianceMetric(
                name="Test Coverage Compliance",
                category="quality",
                value=0.0,
                level=ComplianceLevel.CRITICAL,
                details={"error": "No source files to test"},
            )

        # Simple coverage estimation: test files / source files ratio
        coverage_ratio = min(100.0, (len(test_files) / len(src_files)) * 100)
        level = self.calculate_compliance_level(coverage_ratio)

        return ComplianceMetric(
            name="Test Coverage Compliance",
            category="quality",
            value=coverage_ratio,
            level=level,
            details={"test_files": len(test_files), "source_files": len(src_files)},
        )

    def generate_compliance_report(self) -> ComplianceReport:
        """
        Generate comprehensive compliance report

        Returns:
            Compliance report
        """
        metrics = [
            self.monitor_constitutional_compliance(),
            self.monitor_specification_compliance(),
            self.monitor_code_quality_compliance(),
            self.monitor_test_coverage_compliance(),
        ]

        # Calculate overall score
        overall_score = sum(m.value for m in metrics) / len(metrics)
        overall_level = self.calculate_compliance_level(overall_score)

        # Generate recommendations
        recommendations = []
        for metric in metrics:
            if metric.level in [ComplianceLevel.POOR, ComplianceLevel.CRITICAL]:
                recommendations.append(f"Improve {metric.name} (currently {metric.value:.1f}%)")

        return ComplianceReport(
            project_name=self.project_name,
            overall_score=overall_score,
            overall_level=overall_level,
            metrics=metrics,
            recommendations=recommendations,
            period_start=datetime.now() - timedelta(days=30),
            period_end=datetime.now(),
        )

    def save_report(self, report: ComplianceReport) -> None:
        """
        Save compliance report to history

        Args:
            report: Compliance report to save
        """
        import json

        self.history_file.parent.mkdir(parents=True, exist_ok=True)

        # Load existing history
        history = []
        if self.history_file.exists():
            try:
                history = json.loads(self.history_file.read_text())
            except Exception:
                history = []

        # Add new report
        history.append(report.to_dict())

        # Keep only last 100 reports
        history = history[-100:]

        # Save
        self.history_file.write_text(json.dumps(history, indent=2))

    def get_compliance_trend(self, metric_name: str, days: int = 30) -> List[float]:
        """
        Get compliance trend for a metric

        Args:
            metric_name: Name of the metric
            days: Number of days to look back

        Returns:
            List of scores over time
        """
        import json

        if not self.history_file.exists():
            return []

        try:
            history = json.loads(self.history_file.read_text())
            cutoff_date = datetime.now() - timedelta(days=days)

            scores = []
            for report in history:
                report_date = datetime.fromisoformat(report["timestamp"])
                if report_date >= cutoff_date:
                    for metric in report.get("metrics", []):
                        if metric["name"] == metric_name:
                            scores.append(metric["value"])

            return scores
        except Exception:
            return []
