"""
Rich-based Live Dashboard

Interactive dashboard for displaying analytics in real-time:
- Live metrics display
- Progress bars and indicators
- Trend visualizations
- Color-coded status
"""

from typing import Optional, List
from pathlib import Path
from datetime import datetime
import time

from rich.console import Console
from rich.live import Live
from rich.table import Table
from rich.panel import Panel
from rich.layout import Layout
from rich.progress import Progress, BarColumn, TextColumn, TaskProgressColumn
from rich.text import Text

from agoy.analytics.engine import AnalyticsEngine
from agoy.analytics.models import TrendDirection, ProgressData
from agoy.quality.metrics import MetricsDashboard
from agoy.quality.monitoring import ComplianceLevel


class AnalyticsDashboard:
    """Interactive analytics dashboard using Rich"""
    
    def __init__(
        self, 
        project_path: Path, 
        project_name: str = "Unknown Project",
        console: Optional[Console] = None
    ):
        """
        Initialize dashboard
        
        Args:
            project_path: Path to project root
            project_name: Project name
            console: Rich console (creates new if None)
        """
        self.project_path = project_path
        self.project_name = project_name
        self.console = console or Console()
        
        # Initialize engines
        self.analytics_engine = AnalyticsEngine(project_path, project_name)
        self.metrics_dashboard = MetricsDashboard(project_path, project_name)
    
    def _get_status_icon(self, value: float, threshold: float = 70.0) -> str:
        """Get status icon based on value"""
        if value >= 90:
            return "✅"
        elif value >= threshold:
            return "⚠️"
        else:
            return "❌"
    
    def _get_trend_icon(self, direction: TrendDirection) -> str:
        """Get trend direction icon"""
        if direction == TrendDirection.IMPROVING:
            return "📈"
        elif direction == TrendDirection.DECLINING:
            return "📉"
        elif direction == TrendDirection.STABLE:
            return "➡️"
        else:
            return "❓"
    
    def _create_progress_bar(
        self, 
        percentage: float, 
        width: int = 30,
        filled_char: str = "█",
        empty_char: str = "░"
    ) -> str:
        """Create ASCII progress bar"""
        filled = int((percentage / 100) * width)
        empty = width - filled
        return f"{filled_char * filled}{empty_char * empty}"
    
    def _create_sparkline(self, values: List[float], width: int = 20) -> str:
        """Create sparkline from values"""
        if not values or len(values) < 2:
            return "─" * width
        
        # Normalize values to 0-7 range for unicode block characters
        min_val = min(values)
        max_val = max(values)
        
        if max_val == min_val:
            return "─" * width
        
        # Unicode block characters for sparkline
        blocks = " ▁▂▃▄▅▆▇█"
        
        # Sample values to fit width
        if len(values) > width:
            step = len(values) / width
            sampled = [values[int(i * step)] for i in range(width)]
        else:
            sampled = values
        
        # Create sparkline
        sparkline = ""
        for value in sampled:
            normalized = (value - min_val) / (max_val - min_val)
            block_index = int(normalized * (len(blocks) - 1))
            sparkline += blocks[block_index]
        
        return sparkline
    
    def create_overview_panel(self) -> Panel:
        """Create overview panel with key metrics"""
        score = self.metrics_dashboard.calculate_project_score()
        
        # Create table
        table = Table.grid(padding=(0, 2))
        table.add_column(style="cyan", justify="right")
        table.add_column(style="bold")
        
        # Add rows
        icon = self._get_status_icon(score.total_score)
        table.add_row("Overall Score:", f"{icon} {score.total_score:.1f}/100 ({score.grade})")
        
        table.add_row("Quality:", f"{self._get_status_icon(score.quality_score)} {score.quality_score:.1f}%")
        table.add_row("Coverage:", f"{self._get_status_icon(score.coverage_score)} {score.coverage_score:.1f}%")
        table.add_row("Compliance:", f"{self._get_status_icon(score.compliance_score)} {score.compliance_score:.1f}%")
        
        # Status indicator
        status_color = "green" if score.is_passing else "red"
        status_text = "PASSING" if score.is_passing else "NEEDS IMPROVEMENT"
        table.add_row("Status:", f"[{status_color}]{status_text}[/{status_color}]")
        
        return Panel(
            table,
            title="📊 Project Overview",
            border_style="cyan"
        )
    
    def create_trends_panel(self) -> Panel:
        """Create trends panel"""
        analytics_data = self.analytics_engine.collect_analytics_data()
        
        if not analytics_data.trends:
            return Panel("No trend data available", title="📈 Trends", border_style="yellow")
        
        # Create table
        table = Table(show_header=True, header_style="bold magenta")
        table.add_column("Metric", style="cyan")
        table.add_column("Current", justify="right")
        table.add_column("Change", justify="right")
        table.add_column("Trend", justify="center")
        table.add_column("Chart", style="dim")
        
        # Add top trends (limit to 5)
        for trend in analytics_data.trends[:5]:
            # Format change rate
            change_color = "green" if trend.change_rate > 0 else "red" if trend.change_rate < 0 else "yellow"
            change_text = f"[{change_color}]{trend.change_rate:+.1f}%[/{change_color}]"
            
            # Get sparkline from historical data
            values = [dp.value for dp in trend.data_points[-10:]]
            sparkline = self._create_sparkline(values, width=15)
            
            table.add_row(
                trend.metric_name,
                f"{trend.current_value:.1f}%",
                change_text,
                self._get_trend_icon(trend.direction),
                sparkline
            )
        
        return Panel(
            table,
            title="📈 Metric Trends",
            border_style="magenta"
        )
    
    def create_progress_panel(self) -> Panel:
        """Create progress panel"""
        analytics_data = self.analytics_engine.collect_analytics_data()
        
        if not analytics_data.progress:
            return Panel("No active tasks", title="🔄 Progress", border_style="green")
        
        # Create table
        table = Table(show_header=True, header_style="bold green")
        table.add_column("Task", style="cyan")
        table.add_column("Progress", justify="right")
        table.add_column("Status", justify="center")
        table.add_column("Velocity", justify="right")
        
        for progress_item in analytics_data.progress:
            # Progress bar
            bar = self._create_progress_bar(progress_item.completion_percentage, width=20)
            progress_text = f"{bar} {progress_item.completion_percentage:.0f}%"
            
            # Status
            if progress_item.is_complete:
                status = "✅"
            elif progress_item.has_blockers:
                status = "🚫"
            else:
                status = "⏳"
            
            # Velocity
            velocity_text = f"{progress_item.velocity:.1f}/day" if progress_item.velocity > 0 else "N/A"
            
            table.add_row(
                progress_item.task_name,
                progress_text,
                status,
                velocity_text
            )
        
        return Panel(
            table,
            title="🔄 Active Progress",
            border_style="green"
        )
    
    def create_metrics_table(self) -> Table:
        """Create detailed metrics table"""
        metrics = self.analytics_engine.collect_current_metrics()
        
        table = Table(show_header=True, header_style="bold yellow")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", justify="right")
        table.add_column("Progress", style="dim")
        
        for metric_name, value in metrics.items():
            icon = self._get_status_icon(value)
            bar = self._create_progress_bar(value, width=15)
            
            table.add_row(
                metric_name,
                f"{icon} {value:.1f}%",
                bar
            )
        
        return table
    
    def create_layout(self) -> Layout:
        """Create dashboard layout"""
        layout = Layout()
        
        # Split into header and body
        layout.split_column(
            Layout(name="header", size=3),
            Layout(name="body")
        )
        
        # Split body into two columns
        layout["body"].split_row(
            Layout(name="left"),
            Layout(name="right")
        )
        
        # Split left column
        layout["left"].split_column(
            Layout(name="overview", size=10),
            Layout(name="trends")
        )
        
        # Split right column
        layout["right"].split_column(
            Layout(name="progress", size=15),
            Layout(name="metrics")
        )
        
        return layout
    
    def render_static(self) -> None:
        """Render static dashboard (one-time display)"""
        # Create header
        header_text = Text(
            f"AGOY Analytics Dashboard - {self.project_name}",
            style="bold white on blue",
            justify="center"
        )
        header = Panel(header_text, border_style="blue")
        
        # Create panels
        overview = self.create_overview_panel()
        trends = self.create_trends_panel()
        progress = self.create_progress_panel()
        
        # Create layout
        layout = self.create_layout()
        layout["header"].update(header)
        layout["overview"].update(overview)
        layout["trends"].update(trends)
        layout["progress"].update(progress)
        layout["metrics"].update(Panel(self.create_metrics_table(), title="📊 All Metrics", border_style="yellow"))
        
        # Render
        self.console.print(layout)
    
    def render_live(self, refresh_rate: int = 4, duration: int = 30) -> None:
        """
        Render live updating dashboard
        
        Args:
            refresh_rate: Refresh per second
            duration: Duration in seconds (0 for infinite)
        """
        start_time = time.time()
        
        with Live(
            self.create_layout(),
            console=self.console,
            refresh_per_second=refresh_rate,
            screen=False
        ) as live:
            while True:
                # Create header with timestamp
                header_text = Text(
                    f"AGOY Analytics Dashboard - {self.project_name} | "
                    f"{datetime.now().strftime('%H:%M:%S')}",
                    style="bold white on blue",
                    justify="center"
                )
                header = Panel(header_text, border_style="blue")
                
                # Create panels
                overview = self.create_overview_panel()
                trends = self.create_trends_panel()
                progress = self.create_progress_panel()
                metrics_table = self.create_metrics_table()
                
                # Update layout
                layout = self.create_layout()
                layout["header"].update(header)
                layout["overview"].update(overview)
                layout["trends"].update(trends)
                layout["progress"].update(progress)
                layout["metrics"].update(
                    Panel(metrics_table, title="📊 All Metrics", border_style="yellow")
                )
                
                # Update live display
                live.update(layout)
                
                # Check duration
                if duration > 0 and (time.time() - start_time) >= duration:
                    break
                
                time.sleep(1 / refresh_rate)
    
    def render_summary(self) -> None:
        """Render quick summary (minimal output)"""
        score = self.metrics_dashboard.calculate_project_score()
        analytics_data = self.analytics_engine.collect_analytics_data()
        
        # Summary panel
        summary = []
        summary.append(f"[bold cyan]Project:[/] {self.project_name}")
        summary.append(f"[bold cyan]Score:[/] {score.total_score:.1f}/100 ({score.grade})")
        summary.append(f"[bold cyan]Trends:[/] {len(analytics_data.trends)} tracked")
        summary.append(f"[bold cyan]Progress:[/] {len(analytics_data.progress)} active")
        
        improving = sum(1 for t in analytics_data.trends if t.is_improving)
        declining = sum(1 for t in analytics_data.trends if t.is_declining)
        
        if improving > 0:
            summary.append(f"[bold green]↑[/] {improving} metrics improving")
        if declining > 0:
            summary.append(f"[bold red]↓[/] {declining} metrics declining")
        
        self.console.print(Panel("\n".join(summary), title="📊 Quick Summary", border_style="cyan"))
