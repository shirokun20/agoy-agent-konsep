"""
HTML Report Exporter

Generates HTML reports from analytics data:
- Template-based rendering
- Responsive design
- Interactive charts
- Styled with CSS
"""

from typing import Optional
from pathlib import Path
from datetime import datetime
from jinja2 import Template

from agoy.analytics.models import AnalyticsReport


class HTMLExporter:
    """HTML report exporter"""
    
    # HTML template with embedded CSS
    TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ report.project_name }} - Analytics Report</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            line-height: 1.6;
            color: #333;
            background: #f5f5f5;
            padding: 20px;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            overflow: hidden;
        }
        
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .header .subtitle {
            font-size: 1.1em;
            opacity: 0.9;
        }
        
        .content {
            padding: 30px;
        }
        
        .section {
            margin-bottom: 40px;
        }
        
        .section-title {
            font-size: 1.8em;
            color: #667eea;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 2px solid #e0e0e0;
        }
        
        .metrics-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }
        
        .metric-card {
            background: #f9f9f9;
            padding: 20px;
            border-radius: 8px;
            border-left: 4px solid #667eea;
        }
        
        .metric-label {
            font-size: 0.9em;
            color: #666;
            margin-bottom: 5px;
        }
        
        .metric-value {
            font-size: 2em;
            font-weight: bold;
            color: #333;
        }
        
        .progress-bar {
            height: 8px;
            background: #e0e0e0;
            border-radius: 4px;
            margin-top: 10px;
            overflow: hidden;
        }
        
        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
            transition: width 0.3s ease;
        }
        
        .trends-table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }
        
        .trends-table th,
        .trends-table td {
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #e0e0e0;
        }
        
        .trends-table th {
            background: #f9f9f9;
            font-weight: 600;
            color: #667eea;
        }
        
        .trends-table tr:hover {
            background: #f9f9f9;
        }
        
        .trend-improving {
            color: #10b981;
            font-weight: bold;
        }
        
        .trend-declining {
            color: #ef4444;
            font-weight: bold;
        }
        
        .trend-stable {
            color: #f59e0b;
            font-weight: bold;
        }
        
        .insights-list {
            list-style: none;
            padding: 0;
        }
        
        .insights-list li {
            padding: 12px;
            margin-bottom: 10px;
            background: #f0f9ff;
            border-left: 3px solid #0284c7;
            border-radius: 4px;
        }
        
        .recommendations-list {
            list-style: none;
            padding: 0;
        }
        
        .recommendations-list li {
            padding: 12px;
            margin-bottom: 10px;
            background: #fef3c7;
            border-left: 3px solid #f59e0b;
            border-radius: 4px;
        }
        
        .footer {
            text-align: center;
            padding: 20px;
            background: #f9f9f9;
            color: #666;
            font-size: 0.9em;
        }
        
        @media print {
            body {
                background: white;
                padding: 0;
            }
            
            .container {
                box-shadow: none;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📊 {{ report.project_name }}</h1>
            <div class="subtitle">Analytics Report - {{ report.report_type|capitalize }}</div>
            <div class="subtitle">Generated: {{ report.generation_time.strftime('%Y-%m-%d %H:%M:%S') }}</div>
        </div>
        
        <div class="content">
            <!-- Summary Section -->
            <div class="section">
                <h2 class="section-title">📈 Summary</h2>
                <div class="metrics-grid">
                    {% for key, value in report.summary.items() %}
                    <div class="metric-card">
                        <div class="metric-label">{{ key|replace('_', ' ')|title }}</div>
                        <div class="metric-value">{{ value }}</div>
                    </div>
                    {% endfor %}
                </div>
            </div>
            
            <!-- Current Metrics Section -->
            <div class="section">
                <h2 class="section-title">📊 Current Metrics</h2>
                <div class="metrics-grid">
                    {% for name, value in report.data.metrics.items() %}
                    <div class="metric-card">
                        <div class="metric-label">{{ name }}</div>
                        <div class="metric-value">{{ "%.1f"|format(value) }}%</div>
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: {{ value }}%"></div>
                        </div>
                    </div>
                    {% endfor %}
                </div>
            </div>
            
            <!-- Trends Section -->
            {% if report.data.trends %}
            <div class="section">
                <h2 class="section-title">📈 Metric Trends</h2>
                <table class="trends-table">
                    <thead>
                        <tr>
                            <th>Metric</th>
                            <th>Current Value</th>
                            <th>Change Rate</th>
                            <th>Direction</th>
                            <th>Moving Average</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% for trend in report.data.trends %}
                        <tr>
                            <td>{{ trend.metric_name }}</td>
                            <td>{{ "%.1f"|format(trend.current_value) }}%</td>
                            <td class="{% if trend.change_rate > 0 %}trend-improving{% elif trend.change_rate < 0 %}trend-declining{% else %}trend-stable{% endif %}">
                                {{ "%+.1f"|format(trend.change_rate) }}%
                            </td>
                            <td>
                                {% if trend.direction == 'improving' %}📈 Improving
                                {% elif trend.direction == 'declining' %}📉 Declining
                                {% elif trend.direction == 'stable' %}➡️ Stable
                                {% else %}❓ Unknown{% endif %}
                            </td>
                            <td>{{ "%.1f"|format(trend.moving_average) }}%</td>
                        </tr>
                        {% endfor %}
                    </tbody>
                </table>
            </div>
            {% endif %}
            
            <!-- Progress Section -->
            {% if report.data.progress %}
            <div class="section">
                <h2 class="section-title">🔄 Active Progress</h2>
                <table class="trends-table">
                    <thead>
                        <tr>
                            <th>Task</th>
                            <th>Completion</th>
                            <th>Velocity</th>
                            <th>Status</th>
                        </tr>
                    </thead>
                    <tbody>
                        {% for progress in report.data.progress %}
                        <tr>
                            <td>{{ progress.task_name }}</td>
                            <td>
                                {{ "%.0f"|format(progress.completion_percentage) }}%
                                <div class="progress-bar">
                                    <div class="progress-fill" style="width: {{ progress.completion_percentage }}%"></div>
                                </div>
                            </td>
                            <td>{{ "%.1f"|format(progress.velocity) }} tasks/day</td>
                            <td>
                                {% if progress.is_complete %}✅ Complete
                                {% elif progress.has_blockers %}🚫 Blocked
                                {% else %}⏳ In Progress{% endif %}
                            </td>
                        </tr>
                        {% endfor %}
                    </tbody>
                </table>
            </div>
            {% endif %}
            
            <!-- Insights Section -->
            {% if report.insights %}
            <div class="section">
                <h2 class="section-title">💡 Insights</h2>
                <ul class="insights-list">
                    {% for insight in report.insights %}
                    <li>{{ insight }}</li>
                    {% endfor %}
                </ul>
            </div>
            {% endif %}
            
            <!-- Recommendations Section -->
            {% if report.recommendations %}
            <div class="section">
                <h2 class="section-title">🎯 Recommendations</h2>
                <ul class="recommendations-list">
                    {% for recommendation in report.recommendations %}
                    <li>{{ recommendation }}</li>
                    {% endfor %}
                </ul>
            </div>
            {% endif %}
        </div>
        
        <div class="footer">
            <p>Generated by AGOY Agent Analytics System</p>
            <p>Report ID: {{ report.report_id }}</p>
        </div>
    </div>
</body>
</html>
"""
    
    def __init__(self):
        """Initialize HTML exporter"""
        self.template = Template(self.TEMPLATE)
    
    def export(
        self, 
        report: AnalyticsReport, 
        output_path: Path,
        custom_template: Optional[str] = None
    ) -> None:
        """
        Export report as HTML
        
        Args:
            report: Analytics report to export
            output_path: Output file path
            custom_template: Custom Jinja2 template (optional)
        """
        # Use custom template if provided
        if custom_template:
            template = Template(custom_template)
        else:
            template = self.template
        
        # Render template
        html_content = template.render(report=report)
        
        # Ensure output directory exists
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Write to file
        output_path.write_text(html_content, encoding='utf-8')
    
    def export_string(
        self, 
        report: AnalyticsReport,
        custom_template: Optional[str] = None
    ) -> str:
        """
        Export report as HTML string
        
        Args:
            report: Analytics report to export
            custom_template: Custom Jinja2 template (optional)
            
        Returns:
            HTML string
        """
        # Use custom template if provided
        if custom_template:
            template = Template(custom_template)
        else:
            template = self.template
        
        # Render and return
        return template.render(report=report)
