"""
Trend Analysis System

Provides trend analysis capabilities:
- Statistical trend calculations
- Trend direction determination
- Moving averages
- Rate of change analysis
- Forecasting (basic)
"""

from typing import List, Optional
from statistics import mean, stdev
from datetime import datetime, timedelta

from agoy.analytics.models import (
    TrendData,
    TrendDirection,
    TimeSeriesData,
    DataPoint,
)


class TrendAnalyzer:
    """Trend analysis engine"""

    def __init__(self, smoothing_window: int = 5):
        """
        Initialize trend analyzer

        Args:
            smoothing_window: Window size for moving average calculation
        """
        self.smoothing_window = smoothing_window

    def calculate_moving_average(self, values: List[float], window: Optional[int] = None) -> float:
        """
        Calculate moving average

        Args:
            values: List of values
            window: Window size (uses default if None)

        Returns:
            Moving average value
        """
        if not values:
            return 0.0

        window = window or self.smoothing_window
        window = min(window, len(values))

        if window <= 0:
            return mean(values)

        recent_values = values[-window:]
        return mean(recent_values)

    def calculate_rate_of_change(
        self, current: float, previous: float
    ) -> float:
        """
        Calculate rate of change as percentage

        Args:
            current: Current value
            previous: Previous value

        Returns:
            Rate of change percentage
        """
        if previous == 0:
            return 0.0 if current == 0 else 100.0

        return ((current - previous) / previous) * 100

    def determine_direction(
        self, values: List[float], threshold: float = 5.0
    ) -> TrendDirection:
        """
        Determine trend direction

        Args:
            values: List of values
            threshold: Threshold for considering change significant (%)

        Returns:
            Trend direction
        """
        if len(values) < 2:
            return TrendDirection.UNKNOWN

        # Calculate linear regression slope
        n = len(values)
        x = list(range(n))
        x_mean = mean(x)
        y_mean = mean(values)

        numerator = sum((x[i] - x_mean) * (values[i] - y_mean) for i in range(n))
        denominator = sum((x[i] - x_mean) ** 2 for i in range(n))

        if denominator == 0:
            return TrendDirection.STABLE

        slope = numerator / denominator

        # Convert slope to percentage change
        if y_mean != 0:
            slope_percentage = (slope / y_mean) * 100
        else:
            slope_percentage = 0.0

        # Determine direction based on slope
        if slope_percentage > threshold:
            return TrendDirection.IMPROVING
        elif slope_percentage < -threshold:
            return TrendDirection.DECLINING
        else:
            return TrendDirection.STABLE

    def calculate_confidence(self, values: List[float]) -> float:
        """
        Calculate confidence level for trend analysis

        Args:
            values: List of values

        Returns:
            Confidence level (0.0 to 1.0)
        """
        if len(values) < 2:
            return 0.0

        # More data points = higher confidence
        data_confidence = min(1.0, len(values) / 30.0)

        # Lower standard deviation = higher confidence
        try:
            std = stdev(values)
            avg = mean(values)
            if avg != 0:
                coefficient_of_variation = std / abs(avg)
                stability_confidence = max(0.0, 1.0 - coefficient_of_variation)
            else:
                stability_confidence = 0.5
        except Exception:
            stability_confidence = 0.5

        # Combined confidence
        return (data_confidence + stability_confidence) / 2

    def analyze_trend(
        self, time_series: TimeSeriesData
    ) -> TrendData:
        """
        Analyze trend from time series data

        Args:
            time_series: Time series data

        Returns:
            Trend analysis result
        """
        if not time_series.data_points:
            return TrendData(
                metric_name=time_series.metric_name,
                direction=TrendDirection.UNKNOWN,
                current_value=0.0,
                change_rate=0.0,
                moving_average=0.0,
                confidence=0.0,
            )

        # Extract values
        values = [dp.value for dp in time_series.data_points]
        current_value = values[-1]
        previous_value = values[-2] if len(values) > 1 else current_value

        # Calculate metrics
        moving_avg = self.calculate_moving_average(values)
        change_rate = self.calculate_rate_of_change(current_value, previous_value)
        direction = self.determine_direction(values)
        confidence = self.calculate_confidence(values)

        return TrendData(
            metric_name=time_series.metric_name,
            direction=direction,
            current_value=current_value,
            previous_value=previous_value,
            change_rate=change_rate,
            moving_average=moving_avg,
            data_points=time_series.data_points,
            confidence=confidence,
        )

    def forecast_next_value(
        self, time_series: TimeSeriesData, periods: int = 1
    ) -> List[DataPoint]:
        """
        Forecast future values (basic linear extrapolation)

        Args:
            time_series: Time series data
            periods: Number of periods to forecast

        Returns:
            List of forecasted data points
        """
        if len(time_series.data_points) < 2:
            return []

        # Calculate linear regression parameters
        values = [dp.value for dp in time_series.data_points]
        n = len(values)
        x = list(range(n))
        x_mean = mean(x)
        y_mean = mean(values)

        numerator = sum((x[i] - x_mean) * (values[i] - y_mean) for i in range(n))
        denominator = sum((x[i] - x_mean) ** 2 for i in range(n))

        if denominator == 0:
            # No trend, return last value
            last_point = time_series.data_points[-1]
            last_time = last_point.timestamp
            forecasts = []
            for i in range(1, periods + 1):
                forecasts.append(
                    DataPoint(
                        timestamp=last_time + timedelta(days=i),
                        value=last_point.value,
                        label="forecast",
                    )
                )
            return forecasts

        slope = numerator / denominator
        intercept = y_mean - slope * x_mean

        # Generate forecasts
        last_point = time_series.data_points[-1]
        last_time = last_point.timestamp
        forecasts = []

        for i in range(1, periods + 1):
            forecast_value = slope * (n + i - 1) + intercept
            forecast_value = max(0.0, min(100.0, forecast_value))  # Clamp to 0-100

            forecasts.append(
                DataPoint(
                    timestamp=last_time + timedelta(days=i),
                    value=forecast_value,
                    label="forecast",
                )
            )

        return forecasts

    def detect_anomalies(
        self, time_series: TimeSeriesData, threshold: float = 2.0
    ) -> List[DataPoint]:
        """
        Detect anomalies in time series

        Args:
            time_series: Time series data
            threshold: Standard deviation threshold

        Returns:
            List of anomalous data points
        """
        if len(time_series.data_points) < 3:
            return []

        values = [dp.value for dp in time_series.data_points]
        avg = mean(values)

        try:
            std = stdev(values)
        except Exception:
            return []

        anomalies = []
        for point in time_series.data_points:
            z_score = abs((point.value - avg) / std) if std > 0 else 0
            if z_score > threshold:
                anomalies.append(point)

        return anomalies

    def compare_trends(
        self, trend1: TrendData, trend2: TrendData
    ) -> dict:
        """
        Compare two trends

        Args:
            trend1: First trend
            trend2: Second trend

        Returns:
            Comparison results
        """
        return {
            "metrics": [trend1.metric_name, trend2.metric_name],
            "directions": [trend1.direction, trend2.direction],
            "current_values": [trend1.current_value, trend2.current_value],
            "change_rates": [trend1.change_rate, trend2.change_rate],
            "better_performer": (
                trend1.metric_name
                if trend1.current_value > trend2.current_value
                else trend2.metric_name
            ),
            "better_trend": (
                trend1.metric_name
                if trend1.change_rate > trend2.change_rate
                else trend2.metric_name
            ),
        }
