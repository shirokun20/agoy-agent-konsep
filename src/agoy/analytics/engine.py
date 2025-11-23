"""
Analytics Engine

Core analytics engine for processing project metrics:
- Data collection from various sources
- Metric aggregation and calculation
- Historical data management
- Analytics report generation
"""

from typing import List, Dict, Any, Optional
from pathlib import Path
from datetime import datetime, timedelta
import json

from agoy.analytics.models import (
    AnalyticsData,
    AnalyticsReport,
    TrendData,
    ProgressData,
    TimeSeriesData,
    DataPoint,
)
from agoy.analytics.trends import TrendAnalyzer
from agoy.quality.metrics import QualityMetrics, MetricsDashboard
from agoy.quality.monitoring import ComplianceMonitor
from agoy.workflow.tracker import WorkflowTracker
from agoy.changes.manager import ChangeManager


class AnalyticsEngine:
    """Core analytics engine"""

    def __init__(self, project_path: Path, project_name: str = "Unknown Project"):
        """
        Initialize analytics engine

        Args:
            project_path: Path to project root
            project_name: Project name
        """
        self.project_path = project_path
        self.project_name = project_name
        self.analytics_dir = project_path / ".agoy" / "analytics"
        self.analytics_dir.mkdir(parents=True, exist_ok=True)

        # Initialize components
        self.quality_metrics = QualityMetrics(project_path)
        self.compliance_monitor = ComplianceMonitor(project_path, project_name)
        self.trend_analyzer = TrendAnalyzer()

        # History file
        self.history_file = self.analytics_dir / "metrics-history.json"

    def collect_current_metrics(self) -> Dict[str, float]:
        """
        Collect current project metrics

        Returns:
            Dictionary of current metrics
        """
        metrics = {}

        # Quality metrics
        validation_metrics = self.quality_metrics.calculate_validation_metrics()
        for metric in validation_metrics:
            metrics[metric.name] = metric.value

        # Coverage metrics
        coverage_metrics = self.quality_metrics.calculate_coverage_metrics()
        for metric in coverage_metrics:
            metrics[metric.name] = metric.value

        # Compliance metrics
        compliance_metrics = self.quality_metrics.calculate_compliance_metrics()
        for metric in compliance_metrics:
            metrics[metric.name] = metric.value

        # Overall scores
        dashboard = MetricsDashboard(self.project_path, self.project_name)
        score = dashboard.calculate_project_score()
        metrics["Overall Quality Score"] = score.total_score
        metrics["Quality Score"] = score.quality_score
        metrics["Coverage Score"] = score.coverage_score
        metrics["Compliance Score"] = score.compliance_score

        return metrics

    def collect_progress_data(self) -> List[ProgressData]:
        """
        Collect progress data from workflows and changes

        Returns:
            List of progress data
        """
        progress_list = []

        # Try to get workflow progress
        try:
            workflow_tracker = WorkflowTracker(project_path=self.project_path)
            if workflow_tracker.has_active_workflow():
                workflow_state = workflow_tracker.get_current_state()
                # Calculate workflow progress
                # This is a placeholder - actual implementation depends on workflow structure
                progress_list.append(
                    ProgressData(
                        task_name="Workflow Execution",
                        total_steps=len(workflow_state.get("phases", [])),
                        completed_steps=workflow_state.get("completed_phases", 0),
                        start_time=datetime.fromisoformat(workflow_state.get("start_time", datetime.now().isoformat())),
                        metadata={"current_phase": workflow_state.get("current_phase", "unknown")},
                    )
                )
        except Exception:
            pass  # No active workflow or error reading

        # Try to get change progress
        try:
            from agoy.changes.models import ChangeState
            change_manager = ChangeManager(self.project_path)
            active_changes = change_manager.list_changes(state=ChangeState.ACTIVE)
            for change in active_changes:
                # Calculate change progress
                # This is a placeholder - actual implementation depends on change structure
                progress_list.append(
                    ProgressData(
                        task_name=f"Change: {change.get('name', 'Unknown')}",
                        total_steps=change.get("total_tasks", 1),
                        completed_steps=change.get("completed_tasks", 0),
                        start_time=datetime.fromisoformat(change.get("created_at", datetime.now().isoformat())),
                        metadata={"change_type": change.get("type", "unknown")},
                    )
                )
        except Exception:
            pass  # No changes or error reading

        return progress_list

    def save_metrics_snapshot(self, metrics: Dict[str, float]) -> None:
        """
        Save metrics snapshot to history

        Args:
            metrics: Current metrics to save
        """
        snapshot = {
            "timestamp": datetime.now().isoformat(),
            "metrics": metrics,
        }

        # Load existing history
        history = []
        if self.history_file.exists():
            try:
                history = json.loads(self.history_file.read_text())
            except Exception:
                history = []

        # Add new snapshot
        history.append(snapshot)

        # Keep only last 1000 snapshots
        history = history[-1000:]

        # Save
        self.history_file.write_text(json.dumps(history, indent=2))

    def get_historical_data(
        self, metric_name: str, days: int = 30
    ) -> TimeSeriesData:
        """
        Get historical data for a metric

        Args:
            metric_name: Name of the metric
            days: Number of days to look back

        Returns:
            Time series data
        """
        if not self.history_file.exists():
            return TimeSeriesData(metric_name=metric_name)

        try:
            history = json.loads(self.history_file.read_text())
            cutoff_date = datetime.now() - timedelta(days=days)

            data_points = []
            for snapshot in history:
                timestamp = datetime.fromisoformat(snapshot["timestamp"])
                if timestamp >= cutoff_date:
                    value = snapshot["metrics"].get(metric_name)
                    if value is not None:
                        data_points.append(
                            DataPoint(timestamp=timestamp, value=value)
                        )

            return TimeSeriesData(
                metric_name=metric_name,
                data_points=data_points,
                start_time=data_points[0].timestamp if data_points else None,
                end_time=data_points[-1].timestamp if data_points else None,
            )
        except Exception:
            return TimeSeriesData(metric_name=metric_name)

    def analyze_trends(self, days: int = 30) -> List[TrendData]:
        """
        Analyze trends for all metrics

        Args:
            days: Number of days to analyze

        Returns:
            List of trend data
        """
        trends = []

        # Get current metrics
        current_metrics = self.collect_current_metrics()

        # Analyze each metric
        for metric_name, current_value in current_metrics.items():
            historical = self.get_historical_data(metric_name, days)

            if historical.point_count > 1:
                trend = self.trend_analyzer.analyze_trend(historical)
                trends.append(trend)

        return trends

    def collect_analytics_data(self) -> AnalyticsData:
        """
        Collect comprehensive analytics data

        Returns:
            Analytics data container
        """
        metrics = self.collect_current_metrics()
        trends = self.analyze_trends()
        progress = self.collect_progress_data()

        return AnalyticsData(
            project_name=self.project_name,
            metrics=metrics,
            trends=trends,
            progress=progress,
            metadata={
                "project_path": str(self.project_path),
                "collection_method": "automated",
            },
        )

    def generate_report(
        self, report_type: str = "summary"
    ) -> AnalyticsReport:
        """
        Generate analytics report

        Args:
            report_type: Type of report (summary, detailed, trend, comparison)

        Returns:
            Analytics report
        """
        data = self.collect_analytics_data()

        # Generate summary
        summary = {
            "total_metrics": len(data.metrics),
            "trend_count": len(data.trends),
            "progress_items": len(data.progress),
            "improving_trends": sum(1 for t in data.trends if t.is_improving),
            "declining_trends": sum(1 for t in data.trends if t.is_declining),
            "completed_progress": sum(1 for p in data.progress if p.is_complete),
        }

        # Generate insights
        insights = []
        if summary["improving_trends"] > 0:
            insights.append(
                f"{summary['improving_trends']} metrics showing improvement"
            )
        if summary["declining_trends"] > 0:
            insights.append(
                f"{summary['declining_trends']} metrics showing decline"
            )
        if summary["completed_progress"] > 0:
            insights.append(
                f"{summary['completed_progress']} tasks completed"
            )

        # Generate recommendations
        recommendations = []
        for trend in data.trends:
            if trend.is_declining and trend.current_value < 70:
                recommendations.append(
                    f"Address declining {trend.metric_name} (currently {trend.current_value:.1f}%)"
                )

        # Create report
        report = AnalyticsReport(
            report_id=f"{self.project_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            report_type=report_type,
            project_name=self.project_name,
            data=data,
            summary=summary,
            insights=insights,
            recommendations=recommendations,
        )

        return report

    def export_report_json(self, report: AnalyticsReport, output_path: Path) -> None:
        """
        Export report as JSON

        Args:
            report: Analytics report
            output_path: Output file path
        """
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(json.dumps(report.to_dict(), indent=2))

    def start_monitoring(self, interval_minutes: int = 60) -> None:
        """
        Start periodic metrics monitoring

        Args:
            interval_minutes: Monitoring interval in minutes
        """
        # Collect and save current metrics
        metrics = self.collect_current_metrics()
        self.save_metrics_snapshot(metrics)
