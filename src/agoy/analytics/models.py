"""
Analytics Data Models

Defines data structures for analytics operations:
- Analytics data containers
- Trend analysis results
- Progress tracking data
- Report structures
"""

from enum import Enum
from typing import List, Dict, Any, Optional
from datetime import datetime
from pathlib import Path

from pydantic import BaseModel, Field, ConfigDict


class TrendDirection(str, Enum):
    """Trend direction enumeration"""

    IMPROVING = "improving"
    STABLE = "stable"
    DECLINING = "declining"
    UNKNOWN = "unknown"


class DataPoint(BaseModel):
    """Single data point in a time series"""

    timestamp: datetime
    value: float
    label: Optional[str] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "timestamp": self.timestamp.isoformat(),
            "value": self.value,
            "label": self.label,
            "metadata": self.metadata,
        }


class TrendData(BaseModel):
    """Trend analysis data"""

    model_config = ConfigDict(use_enum_values=True)

    metric_name: str
    direction: TrendDirection
    current_value: float
    previous_value: Optional[float] = None
    change_rate: float  # Percentage change
    moving_average: float
    data_points: List[DataPoint] = Field(default_factory=list)
    confidence: float = 1.0  # 0.0 to 1.0
    timestamp: datetime = Field(default_factory=datetime.now)

    @property
    def is_improving(self) -> bool:
        """Check if trend is improving"""
        return self.direction == TrendDirection.IMPROVING

    @property
    def is_declining(self) -> bool:
        """Check if trend is declining"""
        return self.direction == TrendDirection.DECLINING

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "metric_name": self.metric_name,
            "direction": self.direction,
            "current_value": self.current_value,
            "previous_value": self.previous_value,
            "change_rate": self.change_rate,
            "moving_average": self.moving_average,
            "data_points": [dp.to_dict() for dp in self.data_points],
            "confidence": self.confidence,
            "is_improving": self.is_improving,
            "is_declining": self.is_declining,
            "timestamp": self.timestamp.isoformat(),
        }


class ProgressData(BaseModel):
    """Progress tracking data"""

    task_name: str
    total_steps: int
    completed_steps: int
    start_time: datetime
    last_update: datetime = Field(default_factory=datetime.now)
    estimated_completion: Optional[datetime] = None
    velocity: float = 0.0  # Steps per hour
    blockers: List[str] = Field(default_factory=list)
    metadata: Dict[str, Any] = Field(default_factory=dict)

    @property
    def completion_percentage(self) -> float:
        """Calculate completion percentage"""
        if self.total_steps == 0:
            return 0.0
        return (self.completed_steps / self.total_steps) * 100

    @property
    def is_complete(self) -> bool:
        """Check if task is complete"""
        return self.completed_steps >= self.total_steps

    @property
    def has_blockers(self) -> bool:
        """Check if task has blockers"""
        return len(self.blockers) > 0

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "task_name": self.task_name,
            "total_steps": self.total_steps,
            "completed_steps": self.completed_steps,
            "completion_percentage": self.completion_percentage,
            "start_time": self.start_time.isoformat(),
            "last_update": self.last_update.isoformat(),
            "estimated_completion": (
                self.estimated_completion.isoformat() if self.estimated_completion else None
            ),
            "velocity": self.velocity,
            "is_complete": self.is_complete,
            "has_blockers": self.has_blockers,
            "blockers": self.blockers,
            "metadata": self.metadata,
        }


class AnalyticsData(BaseModel):
    """Container for analytics data"""

    project_name: str
    collection_time: datetime = Field(default_factory=datetime.now)
    metrics: Dict[str, float] = Field(default_factory=dict)
    trends: List[TrendData] = Field(default_factory=list)
    progress: List[ProgressData] = Field(default_factory=list)
    metadata: Dict[str, Any] = Field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "project_name": self.project_name,
            "collection_time": self.collection_time.isoformat(),
            "metrics": self.metrics,
            "trends": [t.to_dict() for t in self.trends],
            "progress": [p.to_dict() for p in self.progress],
            "metadata": self.metadata,
        }


class AnalyticsReport(BaseModel):
    """Analytics report structure"""

    report_id: str
    report_type: str  # summary, detailed, trend, comparison
    project_name: str
    generation_time: datetime = Field(default_factory=datetime.now)
    data: AnalyticsData
    summary: Dict[str, Any] = Field(default_factory=dict)
    insights: List[str] = Field(default_factory=list)
    recommendations: List[str] = Field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "report_id": self.report_id,
            "report_type": self.report_type,
            "project_name": self.project_name,
            "generation_time": self.generation_time.isoformat(),
            "data": self.data.to_dict(),
            "summary": self.summary,
            "insights": self.insights,
            "recommendations": self.recommendations,
        }


class TimeSeriesData(BaseModel):
    """Time series data for historical analysis"""

    metric_name: str
    data_points: List[DataPoint] = Field(default_factory=list)
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    interval: str = "daily"  # hourly, daily, weekly, monthly

    @property
    def point_count(self) -> int:
        """Get number of data points"""
        return len(self.data_points)

    @property
    def latest_value(self) -> Optional[float]:
        """Get latest value"""
        if not self.data_points:
            return None
        return self.data_points[-1].value

    @property
    def earliest_value(self) -> Optional[float]:
        """Get earliest value"""
        if not self.data_points:
            return None
        return self.data_points[0].value

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "metric_name": self.metric_name,
            "data_points": [dp.to_dict() for dp in self.data_points],
            "start_time": self.start_time.isoformat() if self.start_time else None,
            "end_time": self.end_time.isoformat() if self.end_time else None,
            "interval": self.interval,
            "point_count": self.point_count,
            "latest_value": self.latest_value,
            "earliest_value": self.earliest_value,
        }
