"""
Analytics System

Provides comprehensive project analytics and reporting:
- Analytics engine for data processing
- Trend analysis and forecasting
- Progress tracking and metrics
- Dashboard visualizations
- Multi-format reporting (JSON, HTML, PDF)
"""

from agoy.analytics.engine import AnalyticsEngine
from agoy.analytics.models import (
    AnalyticsData,
    TrendData,
    ProgressData,
    AnalyticsReport,
)
from agoy.analytics.trends import TrendAnalyzer, TrendDirection

__all__ = [
    "AnalyticsEngine",
    "AnalyticsData",
    "TrendData",
    "ProgressData",
    "AnalyticsReport",
    "TrendAnalyzer",
    "TrendDirection",
]
