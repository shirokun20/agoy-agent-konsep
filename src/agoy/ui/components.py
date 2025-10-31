"""
Rich UI Components

Provides reusable Rich-based UI components:
- Tables with custom styling
- Panels with borders and titles
- Progress bars and spinners
- Live displays for dynamic content
"""

from typing import List, Dict, Any, Optional, Union
from datetime import datetime

from rich.console import Console
from rich.table import Table, Column
from rich.panel import Panel
from rich.progress import Progress, BarColumn, TextColumn, TimeRemainingColumn, SpinnerColumn
from rich.live import Live
from rich.layout import Layout
from rich.theme import Theme
from rich.style import Style
from rich.text import Text


# AGOY Theme
AGOY_THEME = Theme(
    {
        "info": "cyan",
        "warning": "yellow",
        "error": "bold red",
        "success": "bold green",
        "header": "bold magenta",
        "subheader": "bold blue",
        "highlight": "bold yellow",
        "dim": "dim",
        "code": "green",
        "path": "cyan underline",
    }
)


class AGOYTheme:
    """AGOY color theme constants"""

    INFO = "cyan"
    WARNING = "yellow"
    ERROR = "bold red"
    SUCCESS = "bold green"
    HEADER = "bold magenta"
    SUBHEADER = "bold blue"
    HIGHLIGHT = "bold yellow"
    DIM = "dim"
    CODE = "green"
    PATH = "cyan underline"


class ComponentRenderer:
    """Base component renderer"""

    def __init__(self, console: Optional[Console] = None):
        """
        Initialize component renderer

        Args:
            console: Rich console instance (creates new if not provided)
        """
        self.console = console or Console(theme=AGOY_THEME)

    def render(self, renderable: Any) -> None:
        """
        Render a Rich renderable

        Args:
            renderable: Rich renderable object
        """
        self.console.print(renderable)

    def print(self, *args: Any, **kwargs: Any) -> None:
        """Print to console"""
        self.console.print(*args, **kwargs)

    def clear(self) -> None:
        """Clear console"""
        self.console.clear()


class TableBuilder:
    """Table builder with fluent API"""

    def __init__(self, title: Optional[str] = None, show_header: bool = True):
        """
        Initialize table builder

        Args:
            title: Table title
            show_header: Show table header
        """
        self.table = Table(
            title=title,
            show_header=show_header,
            header_style=AGOYTheme.HEADER,
            border_style="blue",
        )
        self.columns_added = False

    def add_column(
        self,
        name: str,
        style: Optional[str] = None,
        justify: str = "left",
        width: Optional[int] = None,
    ) -> "TableBuilder":
        """
        Add column to table

        Args:
            name: Column name
            style: Column style
            justify: Text justification
            width: Column width

        Returns:
            Self for chaining
        """
        self.table.add_column(name, style=style, justify=justify, width=width)
        self.columns_added = True
        return self

    def add_row(self, *values: Any) -> "TableBuilder":
        """
        Add row to table

        Args:
            values: Row values

        Returns:
            Self for chaining
        """
        if not self.columns_added:
            raise ValueError("Must add columns before adding rows")
        self.table.add_row(*[str(v) for v in values])
        return self

    def add_section(self) -> "TableBuilder":
        """
        Add section separator

        Returns:
            Self for chaining
        """
        self.table.add_section()
        return self

    def build(self) -> Table:
        """
        Build table

        Returns:
            Rich Table
        """
        return self.table

    @staticmethod
    def create_metrics_table(metrics: Dict[str, Any]) -> Table:
        """
        Create metrics table

        Args:
            metrics: Dictionary of metrics

        Returns:
            Rich Table
        """
        table = Table(title="📊 Metrics", show_header=True, header_style=AGOYTheme.HEADER)
        table.add_column("Metric", style="cyan")
        table.add_column("Value", justify="right", style="green")
        table.add_column("Status", justify="center")

        for name, value in metrics.items():
            # Determine status icon
            if isinstance(value, (int, float)):
                if value >= 90:
                    status = "✅"
                elif value >= 70:
                    status = "⚠️"
                else:
                    status = "❌"
            else:
                status = "ℹ️"

            table.add_row(name, str(value), status)

        return table

    @staticmethod
    def create_status_table(items: List[Dict[str, Any]]) -> Table:
        """
        Create status table

        Args:
            items: List of status items

        Returns:
            Rich Table
        """
        table = Table(title="📋 Status", show_header=True, header_style=AGOYTheme.HEADER)
        table.add_column("Item", style="cyan")
        table.add_column("Status", justify="center")
        table.add_column("Details", style="dim")

        for item in items:
            name = item.get("name", "Unknown")
            status_val = item.get("status", "unknown")
            details = item.get("details", "")

            # Map status to icon
            status_icons = {
                "passed": "✅",
                "failed": "❌",
                "warning": "⚠️",
                "pending": "⏳",
                "skipped": "⏭️",
            }
            status_icon = status_icons.get(status_val.lower(), "❓")

            table.add_row(name, status_icon, details)

        return table


class PanelBuilder:
    """Panel builder with fluent API"""

    def __init__(self, content: Any, title: Optional[str] = None):
        """
        Initialize panel builder

        Args:
            content: Panel content
            title: Panel title
        """
        self.content = content
        self.title = title
        self.subtitle = None
        self.border_style = "blue"
        self.padding = (1, 2)
        self.expand = True

    def set_title(self, title: str) -> "PanelBuilder":
        """Set panel title"""
        self.title = title
        return self

    def set_subtitle(self, subtitle: str) -> "PanelBuilder":
        """Set panel subtitle"""
        self.subtitle = subtitle
        return self

    def set_border_style(self, style: str) -> "PanelBuilder":
        """Set border style"""
        self.border_style = style
        return self

    def set_padding(self, padding: tuple) -> "PanelBuilder":
        """Set padding"""
        self.padding = padding
        return self

    def build(self) -> Panel:
        """
        Build panel

        Returns:
            Rich Panel
        """
        return Panel(
            self.content,
            title=self.title,
            subtitle=self.subtitle,
            border_style=self.border_style,
            padding=self.padding,
            expand=self.expand,
        )

    @staticmethod
    def create_info_panel(message: str, title: str = "ℹ️ Information") -> Panel:
        """Create info panel"""
        return Panel(
            f"[{AGOYTheme.INFO}]{message}[/]",
            title=title,
            border_style=AGOYTheme.INFO,
            padding=(1, 2),
        )

    @staticmethod
    def create_success_panel(message: str, title: str = "✅ Success") -> Panel:
        """Create success panel"""
        return Panel(
            f"[{AGOYTheme.SUCCESS}]{message}[/]",
            title=title,
            border_style=AGOYTheme.SUCCESS,
            padding=(1, 2),
        )

    @staticmethod
    def create_warning_panel(message: str, title: str = "⚠️ Warning") -> Panel:
        """Create warning panel"""
        return Panel(
            f"[{AGOYTheme.WARNING}]{message}[/]",
            title=title,
            border_style=AGOYTheme.WARNING,
            padding=(1, 2),
        )

    @staticmethod
    def create_error_panel(message: str, title: str = "❌ Error") -> Panel:
        """Create error panel"""
        return Panel(
            f"[{AGOYTheme.ERROR}]{message}[/]",
            title=title,
            border_style=AGOYTheme.ERROR,
            padding=(1, 2),
        )


class ProgressDisplay:
    """Progress display with customizable columns"""

    def __init__(
        self,
        description: str = "Processing",
        show_spinner: bool = True,
        show_percentage: bool = True,
        show_time: bool = True,
    ):
        """
        Initialize progress display

        Args:
            description: Progress description
            show_spinner: Show spinner column
            show_percentage: Show percentage column
            show_time: Show time remaining column
        """
        self.description = description
        self.show_spinner = show_spinner
        self.show_percentage = show_percentage
        self.show_time = show_time
        self.progress = None

    def create_progress(self) -> Progress:
        """Create Progress instance"""
        columns = []

        if self.show_spinner:
            columns.append(SpinnerColumn())

        columns.append(TextColumn("[progress.description]{task.description}"))
        columns.append(BarColumn(bar_width=40))

        if self.show_percentage:
            columns.append(TextColumn("[progress.percentage]{task.percentage:>3.0f}%"))

        if self.show_time:
            columns.append(TimeRemainingColumn())

        self.progress = Progress(*columns)
        return self.progress

    def track(self, iterable: Any, description: Optional[str] = None) -> Any:
        """
        Track progress of an iterable

        Args:
            iterable: Iterable to track
            description: Progress description

        Returns:
            Iterator with progress tracking
        """
        from rich.progress import track

        return track(
            iterable, description=description or self.description, console=Console(theme=AGOY_THEME)
        )


class LiveDisplay:
    """Live updating display"""

    def __init__(self, console: Optional[Console] = None):
        """
        Initialize live display

        Args:
            console: Rich console instance
        """
        self.console = console or Console(theme=AGOY_THEME)
        self.live = None

    def start(self, renderable: Any, refresh_per_second: int = 4) -> Live:
        """
        Start live display

        Args:
            renderable: Initial renderable
            refresh_per_second: Refresh rate

        Returns:
            Live context manager
        """
        self.live = Live(
            renderable, console=self.console, refresh_per_second=refresh_per_second, transient=False
        )
        return self.live

    def update(self, renderable: Any) -> None:
        """
        Update live display

        Args:
            renderable: New renderable
        """
        if self.live:
            self.live.update(renderable)

    def stop(self) -> None:
        """Stop live display"""
        if self.live:
            self.live.stop()

    @staticmethod
    def create_loading_display(message: str = "Loading...") -> Panel:
        """
        Create loading display

        Args:
            message: Loading message

        Returns:
            Loading panel
        """
        return Panel(
            f"[{AGOYTheme.INFO}]⏳ {message}[/]",
            title="Please Wait",
            border_style=AGOYTheme.INFO,
            padding=(1, 2),
        )

    @staticmethod
    def create_progress_panel(current: int, total: int, description: str = "Progress") -> Panel:
        """
        Create progress panel

        Args:
            current: Current progress
            total: Total items
            description: Progress description

        Returns:
            Progress panel
        """
        percentage = (current / total * 100) if total > 0 else 0
        bar_length = 40
        filled = int(bar_length * current / total) if total > 0 else 0
        bar = "█" * filled + "░" * (bar_length - filled)

        content = f"""[{AGOYTheme.INFO}]{description}[/]
[{AGOYTheme.HIGHLIGHT}]{bar}[/]
[{AGOYTheme.SUCCESS}]{current}/{total} ({percentage:.1f}%)[/]"""

        return Panel(
            content, title="📊 Progress", border_style=AGOYTheme.INFO, padding=(1, 2), expand=False
        )


def create_dashboard_layout(
    title: str, sections: Dict[str, Any], console: Optional[Console] = None
) -> Layout:
    """
    Create multi-section dashboard layout

    Args:
        title: Dashboard title
        sections: Dictionary of section name to content
        console: Rich console instance

    Returns:
        Rich Layout
    """
    layout = Layout()

    # Header
    header = Panel(
        f"[{AGOYTheme.HEADER}]{title}[/]",
        style=AGOYTheme.HEADER,
        padding=(1, 2),
    )
    layout.split(Layout(header, name="header", size=3), Layout(name="body"))

    # Body sections
    if len(sections) == 1:
        section_name, content = list(sections.items())[0]
        layout["body"].update(Panel(content, title=section_name, border_style="blue"))
    elif len(sections) == 2:
        layout["body"].split_row(*[
            Layout(Panel(content, title=name, border_style="blue"))
            for name, content in sections.items()
        ])
    else:
        # Grid layout for multiple sections
        layout["body"].split_column(*[
            Layout(Panel(content, title=name, border_style="blue"), size=None)
            for name, content in sections.items()
        ])

    return layout


def format_timestamp(dt: datetime) -> str:
    """
    Format timestamp for display

    Args:
        dt: Datetime object

    Returns:
        Formatted timestamp string
    """
    return dt.strftime("%Y-%m-%d %H:%M:%S")


def create_summary_table(data: Dict[str, Any]) -> Table:
    """
    Create summary table

    Args:
        data: Summary data

    Returns:
        Rich Table
    """
    table = Table(show_header=False, box=None, padding=(0, 2))
    table.add_column("Key", style="cyan")
    table.add_column("Value", style="white")

    for key, value in data.items():
        table.add_row(key, str(value))

    return table
