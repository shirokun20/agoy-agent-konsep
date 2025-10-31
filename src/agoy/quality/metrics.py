"""
Quality Metrics Dashboard

Provides comprehensive quality metrics and analytics:
- Project quality score calculation
- Metrics tracking and visualization
- Trend analysis
- Dashboard generation
"""

from enum import Enum
from typing import List, Dict, Any, Optional
from pathlib import Path
from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict

from agoy.quality.validation import ValidationSystem
from agoy.quality.monitoring import ComplianceMonitor, ComplianceLevel


class MetricType(str, Enum):
    """Metric type enumeration"""

    COVERAGE = "coverage"
    QUALITY = "quality"
    COMPLIANCE = "compliance"
    PERFORMANCE = "performance"
    COMPLEXITY = "complexity"


class QualityMetric(BaseModel):
    """Single quality metric"""

    model_config = ConfigDict(use_enum_values=True)

    name: str
    type: MetricType
    value: float
    unit: str = "%"
    target: Optional[float] = None
    timestamp: datetime = Field(default_factory=datetime.now)
    metadata: Dict[str, Any] = Field(default_factory=dict)

    @property
    def meets_target(self) -> bool:
        """Check if metric meets target"""
        if self.target is None:
            return True
        return self.value >= self.target

    @property
    def percentage_of_target(self) -> float:
        """Calculate percentage of target achieved"""
        if self.target is None or self.target == 0:
            return 100.0
        return min(100.0, (self.value / self.target) * 100)

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "name": self.name,
            "type": self.type,
            "value": self.value,
            "unit": self.unit,
            "target": self.target,
            "meets_target": self.meets_target,
            "percentage_of_target": self.percentage_of_target,
            "timestamp": self.timestamp.isoformat(),
            "metadata": self.metadata,
        }


class ProjectQualityScore(BaseModel):
    """Overall project quality score"""

    model_config = ConfigDict(use_enum_values=True)

    total_score: float  # 0-100
    compliance_score: float
    quality_score: float
    coverage_score: float
    grade: str  # A+, A, B+, B, C+, C, D, F
    level: ComplianceLevel
    timestamp: datetime = Field(default_factory=datetime.now)
    breakdown: Dict[str, float] = Field(default_factory=dict)

    @property
    def is_passing(self) -> bool:
        """Check if project passes quality threshold"""
        return self.total_score >= 60.0

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "total_score": self.total_score,
            "compliance_score": self.compliance_score,
            "quality_score": self.quality_score,
            "coverage_score": self.coverage_score,
            "grade": self.grade,
            "level": self.level,
            "is_passing": self.is_passing,
            "timestamp": self.timestamp.isoformat(),
            "breakdown": self.breakdown,
        }


class QualityMetrics:
    """Quality metrics calculator"""

    def __init__(self, project_path: Path):
        """
        Initialize quality metrics

        Args:
            project_path: Path to project root
        """
        self.project_path = project_path
        self.validation_system = ValidationSystem(project_path)

    def calculate_validation_metrics(self) -> List[QualityMetric]:
        """
        Calculate validation metrics

        Returns:
            List of validation metrics
        """
        validation_results = self.validation_system.validate_all()
        metrics = []

        # Calculate error rate
        total_results = sum(len(results) for results in validation_results.values())
        if total_results > 0:
            error_count = self.validation_system.get_error_count(validation_results)
            error_rate = (error_count / total_results) * 100
            success_rate = 100 - error_rate

            metrics.append(
                QualityMetric(
                    name="Validation Success Rate",
                    type=MetricType.QUALITY,
                    value=success_rate,
                    unit="%",
                    target=95.0,
                    metadata={"total_checks": total_results, "errors": error_count},
                )
            )

        # Calculate warning rate
        if total_results > 0:
            warning_count = self.validation_system.get_warning_count(validation_results)
            warning_rate = (warning_count / total_results) * 100

            metrics.append(
                QualityMetric(
                    name="Warning Rate",
                    type=MetricType.QUALITY,
                    value=100 - warning_rate,
                    unit="%",
                    target=90.0,
                    metadata={"total_checks": total_results, "warnings": warning_count},
                )
            )

        return metrics

    def calculate_coverage_metrics(self) -> List[QualityMetric]:
        """
        Calculate coverage metrics

        Returns:
            List of coverage metrics
        """
        metrics = []

        # Specification coverage
        specs_dir = self.project_path / "agoy-specs"
        src_dir = self.project_path / "src"

        if specs_dir.exists() and src_dir.exists():
            import json

            spec_files = list(specs_dir.rglob("*.json"))
            src_files = list(src_dir.rglob("*.py"))

            if src_files:
                spec_coverage = min(100.0, (len(spec_files) / len(src_files)) * 100)
                metrics.append(
                    QualityMetric(
                        name="Specification Coverage",
                        type=MetricType.COVERAGE,
                        value=spec_coverage,
                        unit="%",
                        target=80.0,
                        metadata={"spec_files": len(spec_files), "source_files": len(src_files)},
                    )
                )

        # Test coverage
        tests_dir = self.project_path / "tests"
        if tests_dir.exists() and src_dir.exists():
            test_files = list(tests_dir.rglob("test_*.py"))
            src_files = list(src_dir.rglob("*.py"))

            if src_files:
                test_coverage = min(100.0, (len(test_files) / len(src_files)) * 100)
                metrics.append(
                    QualityMetric(
                        name="Test File Coverage",
                        type=MetricType.COVERAGE,
                        value=test_coverage,
                        unit="%",
                        target=90.0,
                        metadata={"test_files": len(test_files), "source_files": len(src_files)},
                    )
                )

        # Documentation coverage
        docs_dir = self.project_path / "docs"
        readme = self.project_path / "README.md"
        if docs_dir.exists() or readme.exists():
            doc_files = list(docs_dir.rglob("*.md")) if docs_dir.exists() else []
            if readme.exists():
                doc_files.append(readme)

            doc_coverage = min(100.0, len(doc_files) * 20)  # Simplified calculation
            metrics.append(
                QualityMetric(
                    name="Documentation Coverage",
                    type=MetricType.COVERAGE,
                    value=doc_coverage,
                    unit="%",
                    target=80.0,
                    metadata={"doc_files": len(doc_files)},
                )
            )

        return metrics

    def calculate_compliance_metrics(self) -> List[QualityMetric]:
        """
        Calculate compliance metrics

        Returns:
            List of compliance metrics
        """
        monitor = ComplianceMonitor(self.project_path)
        report = monitor.generate_compliance_report()

        metrics = []
        for compliance_metric in report.metrics:
            metrics.append(
                QualityMetric(
                    name=compliance_metric.name,
                    type=MetricType.COMPLIANCE,
                    value=compliance_metric.value,
                    unit="%",
                    target=80.0,
                    metadata=compliance_metric.details,
                )
            )

        return metrics


class MetricsDashboard:
    """Quality metrics dashboard"""

    def __init__(self, project_path: Path, project_name: str = "Unknown Project"):
        """
        Initialize metrics dashboard

        Args:
            project_path: Path to project root
            project_name: Project name
        """
        self.project_path = project_path
        self.project_name = project_name
        self.metrics_calculator = QualityMetrics(project_path)
        self.compliance_monitor = ComplianceMonitor(project_path, project_name)

    def calculate_project_score(self) -> ProjectQualityScore:
        """
        Calculate overall project quality score

        Returns:
            Project quality score
        """
        # Get all metrics
        validation_metrics = self.metrics_calculator.calculate_validation_metrics()
        coverage_metrics = self.metrics_calculator.calculate_coverage_metrics()
        compliance_metrics = self.metrics_calculator.calculate_compliance_metrics()

        # Calculate weighted scores
        def avg_metric_value(metrics: List[QualityMetric]) -> float:
            if not metrics:
                return 0.0
            return sum(m.value for m in metrics) / len(metrics)

        quality_score = avg_metric_value(validation_metrics)
        coverage_score = avg_metric_value(coverage_metrics)
        compliance_score = avg_metric_value(compliance_metrics)

        # Weighted total: Quality 40%, Coverage 30%, Compliance 30%
        total_score = (quality_score * 0.4) + (coverage_score * 0.3) + (compliance_score * 0.3)

        # Calculate grade
        if total_score >= 97:
            grade = "A+"
        elif total_score >= 93:
            grade = "A"
        elif total_score >= 90:
            grade = "A-"
        elif total_score >= 87:
            grade = "B+"
        elif total_score >= 83:
            grade = "B"
        elif total_score >= 80:
            grade = "B-"
        elif total_score >= 77:
            grade = "C+"
        elif total_score >= 73:
            grade = "C"
        elif total_score >= 70:
            grade = "C-"
        elif total_score >= 60:
            grade = "D"
        else:
            grade = "F"

        # Determine level
        if total_score >= 95:
            level = ComplianceLevel.EXCELLENT
        elif total_score >= 80:
            level = ComplianceLevel.GOOD
        elif total_score >= 60:
            level = ComplianceLevel.ACCEPTABLE
        elif total_score >= 40:
            level = ComplianceLevel.POOR
        else:
            level = ComplianceLevel.CRITICAL

        breakdown = {
            "quality": quality_score,
            "coverage": coverage_score,
            "compliance": compliance_score,
        }

        return ProjectQualityScore(
            total_score=total_score,
            compliance_score=compliance_score,
            quality_score=quality_score,
            coverage_score=coverage_score,
            grade=grade,
            level=level,
            breakdown=breakdown,
        )

    def generate_dashboard(self) -> str:
        """
        Generate dashboard text output

        Returns:
            Formatted dashboard string
        """
        score = self.calculate_project_score()

        lines = []
        lines.append("=" * 70)
        lines.append(f"QUALITY METRICS DASHBOARD - {self.project_name}")
        lines.append("=" * 70)
        lines.append("")

        # Overall Score
        lines.append("📊 OVERALL QUALITY SCORE")
        lines.append("-" * 70)
        lines.append(f"   Total Score: {score.total_score:.1f}/100")
        lines.append(f"   Grade: {score.grade}")
        lines.append(f"   Level: {score.level.upper()}")
        lines.append(f"   Status: {'✅ PASSING' if score.is_passing else '❌ NEEDS IMPROVEMENT'}")
        lines.append("")

        # Breakdown
        lines.append("📈 SCORE BREAKDOWN")
        lines.append("-" * 70)
        lines.append(f"   Quality Score:     {score.quality_score:6.1f}% (Weight: 40%)")
        lines.append(f"   Coverage Score:    {score.coverage_score:6.1f}% (Weight: 30%)")
        lines.append(f"   Compliance Score:  {score.compliance_score:6.1f}% (Weight: 30%)")
        lines.append("")

        # Detailed Metrics
        lines.append("📋 DETAILED METRICS")
        lines.append("-" * 70)

        # Validation Metrics
        validation_metrics = self.metrics_calculator.calculate_validation_metrics()
        if validation_metrics:
            lines.append("")
            lines.append("   Validation Metrics:")
            for metric in validation_metrics:
                status = "✅" if metric.meets_target else "⚠️"
                lines.append(
                    f"     {status} {metric.name}: {metric.value:.1f}{metric.unit}"
                    + (f" (Target: {metric.target}{metric.unit})" if metric.target else "")
                )

        # Coverage Metrics
        coverage_metrics = self.metrics_calculator.calculate_coverage_metrics()
        if coverage_metrics:
            lines.append("")
            lines.append("   Coverage Metrics:")
            for metric in coverage_metrics:
                status = "✅" if metric.meets_target else "⚠️"
                lines.append(
                    f"     {status} {metric.name}: {metric.value:.1f}{metric.unit}"
                    + (f" (Target: {metric.target}{metric.unit})" if metric.target else "")
                )

        # Compliance Metrics
        compliance_metrics = self.metrics_calculator.calculate_compliance_metrics()
        if compliance_metrics:
            lines.append("")
            lines.append("   Compliance Metrics:")
            for metric in compliance_metrics:
                status = "✅" if metric.meets_target else "⚠️"
                lines.append(
                    f"     {status} {metric.name}: {metric.value:.1f}{metric.unit}"
                    + (f" (Target: {metric.target}{metric.unit})" if metric.target else "")
                )

        lines.append("")
        lines.append("=" * 70)
        lines.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append("=" * 70)

        return "\n".join(lines)

    def export_metrics(self) -> Dict[str, Any]:
        """
        Export all metrics as dictionary

        Returns:
            Dictionary with all metrics
        """
        score = self.calculate_project_score()
        validation_metrics = self.metrics_calculator.calculate_validation_metrics()
        coverage_metrics = self.metrics_calculator.calculate_coverage_metrics()
        compliance_metrics = self.metrics_calculator.calculate_compliance_metrics()

        return {
            "project_name": self.project_name,
            "timestamp": datetime.now().isoformat(),
            "overall_score": score.to_dict(),
            "metrics": {
                "validation": [m.to_dict() for m in validation_metrics],
                "coverage": [m.to_dict() for m in coverage_metrics],
                "compliance": [m.to_dict() for m in compliance_metrics],
            },
        }
