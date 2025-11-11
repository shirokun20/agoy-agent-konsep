# 📊 Analytics & Reporting Commands

## Overview

Analytics & Reporting commands provide comprehensive project insights, metrics tracking, and visual dashboards. They help teams understand project health, development velocity, and quality trends over time.

---

## Commands

### `/agoy.analytics.dashboard`

**Purpose:** Display comprehensive project analytics dashboard

**Parameters:**
- `--view <type>` - Dashboard view (overview|development|quality|team|custom)
- `--period <days>` - Time period to analyze (default: 30)
- `--refresh` - Refresh rate in seconds (for live mode)
- `--export <format>` - Export dashboard (png|pdf|html)

**Usage Examples:**

```bash
# Show overview dashboard
/agoy.analytics.dashboard

# Development metrics for last 7 days
/agoy.analytics.dashboard --view=development --period=7

# Live quality dashboard
/agoy.analytics.dashboard --view=quality --refresh=5

# Export as HTML
/agoy.analytics.dashboard --export=html
```

**Output:**
```
┌─────────────────────────────────────────────────────────────────┐
│  📊 AGOY Analytics Dashboard - Last 30 Days                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Project Health: ████████░░  85/100  ✅                         │
│                                                                 │
│  📈 Development Velocity                                        │
│    Commits:      247 (↗️  +12% vs prev)                         │
│    Changes:      1,245 files                                   │
│    Avg/Day:      8.2 commits                                   │
│    Peak Day:     Mon (45 commits)                              │
│                                                                 │
│  ✅ Quality Metrics                                             │
│    Code Quality:    87/100 (↗️  +2)                            │
│    Test Coverage:   78% (↗️  +5%)                              │
│    Documentation:   85% (→)                                    │
│    Tech Debt:       Low (↘️  -3 issues)                        │
│                                                                 │
│  🎯 Workflow Status                                            │
│    Active Phase:    Implementation                             │
│    Phase Progress:  67%                                        │
│    Gates Passed:    4/5                                        │
│    Next Phase:      Testing (Est. 2 days)                     │
│                                                                 │
│  👥 Team Activity                                              │
│    Active Contributors: 5                                      │
│    Total Changes:       342                                    │
│    Code Reviews:        28                                     │
│    Avg Response Time:   2.3 hours                             │
│                                                                 │
│  🔥 Hot Spots                                                  │
│    1. src/agoy/compatibility/    (47 changes)                 │
│    2. tests/integration/         (32 changes)                 │
│    3. docs/guides/               (28 changes)                 │
│                                                                 │
│  ⚠️  Risk Indicators                                           │
│    High Complexity:  2 modules                                 │
│    Low Coverage:     3 modules                                 │
│    Outdated Deps:    1 package                                 │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘

Trend: ↗️  Improving (Overall health +8% this period)
```

---

### `/agoy.analytics.metrics`

**Purpose:** Display detailed metrics and trends

**Parameters:**
- `--category <name>` - Metric category (commits|quality|performance|team|all)
- `--view <type>` - View type (current|trends|comparison|predictions)
- `--format <format>` - Output format (table|chart|json|csv)
- `--breakdown <level>` - Detail level (summary|detailed|granular)

**Usage Examples:**

```bash
# All metrics summary
/agoy.analytics.metrics

# Quality trends
/agoy.analytics.metrics --category=quality --view=trends

# Detailed commit breakdown
/agoy.analytics.metrics --category=commits --breakdown=detailed

# Export as CSV
/agoy.analytics.metrics --format=csv --output=metrics.csv
```

**Output:**
```
Metrics Report: Last 30 Days
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 Commit Activity
┌────────────────┬──────────┬──────────┬──────────┐
│ Metric         │ Current  │ Previous │ Change   │
├────────────────┼──────────┼──────────┼──────────┤
│ Total Commits  │ 247      │ 220      │ +12%     │
│ Avg/Day        │ 8.2      │ 7.3      │ +12%     │
│ Files Changed  │ 1,245    │ 1,098    │ +13%     │
│ Lines Added    │ 15,420   │ 13,250   │ +16%     │
│ Lines Removed  │ 8,340    │ 7,120    │ +17%     │
└────────────────┴──────────┴──────────┴──────────┘

✅ Quality Metrics
┌────────────────┬──────────┬──────────┬──────────┐
│ Metric         │ Current  │ Previous │ Change   │
├────────────────┼──────────┼──────────┼──────────┤
│ Quality Score  │ 87/100   │ 85/100   │ +2       │
│ Test Coverage  │ 78%      │ 73%      │ +5%      │
│ Code Smells    │ 12       │ 18       │ -33%     │
│ Tech Debt      │ 2.4 days │ 3.1 days │ -23%     │
│ Duplication    │ 3.2%     │ 4.1%     │ -22%     │
└────────────────┴──────────┴──────────┴──────────┘

📈 Trend Analysis
  Commits:       ▁▂▃▅▇█▇▅▄▃ (Stable)
  Quality:       ▂▃▄▅▆▆▇▇▇█ (Improving ↗️ )
  Coverage:      ▃▄▄▅▅▆▆▇▇▇ (Improving ↗️ )
  Tech Debt:     ▇▇▆▆▅▅▄▃▃▂ (Decreasing ↘️ )
```

---

### `/agoy.analytics.trends`

**Purpose:** Analyze trends and patterns

**Parameters:**
- `--metric <name>` - Metric to analyze (quality|velocity|coverage|complexity)
- `--period <days>` - Analysis period (default: 90)
- `--forecast <days>` - Forecast future values
- `--compare <baseline>` - Compare with baseline (date or tag)

**Usage Examples:**

```bash
# Quality trend analysis
/agoy.analytics.trends --metric=quality --period=90

# Velocity with forecast
/agoy.analytics.trends --metric=velocity --forecast=14

# Compare with v2.0.0 baseline
/agoy.analytics.trends --metric=quality --compare=v2.0.0
```

**Output:**
```
Trend Analysis: Quality Score (Last 90 Days)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Current Score: 87/100
Starting Score: 73/100
Change: +14 points (+19%)

📈 Trend Chart (Daily Average)
100 │
 95 │                              ╭────
 90 │                          ╭───╯
 85 │                      ╭───╯
 80 │                  ╭───╯
 75 │              ╭───╯
 70 │          ╭───╯
 65 │      ╭───╯
 60 │  ╭───╯
    └─────────────────────────────────────
     Jan   Feb   Mar   Apr   May   Jun

📊 Statistical Analysis
  Mean:              82.3/100
  Median:            84.0/100
  Std Deviation:     7.2
  Min:               68/100 (Jan 15)
  Max:               89/100 (Jun 8)
  
🎯 Trend Direction:    ↗️  Strong Upward
  Slope:              +0.23/day
  R² (fit):           0.87 (strong correlation)
  Volatility:         Low (±3 points)

🔮 14-Day Forecast
  Expected Score:     89/100 (±2)
  Confidence:         82%
  Required Action:    Maintain current practices

💡 Insights
  ✓ Steady improvement over 90 days
  ✓ Reduced volatility in last 30 days
  ⚠️  Minor dip in coverage last week
  ✓ On track to reach 90+ target
```

---

### `/agoy.analytics.report`

**Purpose:** Generate comprehensive analytics reports

**Parameters:**
- `--type <report>` - Report type (weekly|monthly|quarterly|custom)
- `--format <format>` - Output format (pdf|html|markdown|pptx)
- `--output <path>` - Output file path
- `--include <sections>` - Sections to include (comma-separated)
- `--recipients <emails>` - Email recipients (auto-send)

**Usage Examples:**

```bash
# Weekly report
/agoy.analytics.report --type=weekly --format=pdf

# Monthly report with specific sections
/agoy.analytics.report --type=monthly --include="summary,quality,team"

# Custom report and email
/agoy.analytics.report --format=html --recipients="team@example.com"
```

**Report Sections:**
1. **Executive Summary** - High-level overview and key metrics
2. **Project Health** - Overall health score and status
3. **Development Velocity** - Commit activity and productivity
4. **Quality Analysis** - Code quality, coverage, and technical debt
5. **Workflow Progress** - Phase completion and gate status
6. **Team Performance** - Contributor activity and collaboration
7. **Risk Assessment** - Identified risks and mitigation strategies
8. **Trend Analysis** - Historical trends and predictions
9. **Achievements** - Milestones and improvements
10. **Recommendations** - Data-driven action items

---

### `/agoy.analytics.compare`

**Purpose:** Compare metrics across branches, tags, or time periods

**Parameters:**
- `--baseline <ref>` - Baseline reference (branch, tag, or date)
- `--target <ref>` - Target reference (default: current)
- `--metrics <list>` - Metrics to compare (comma-separated)
- `--view <type>` - Comparison view (summary|detailed|diff)

**Usage Examples:**

```bash
# Compare with main branch
/agoy.analytics.compare --baseline=main

# Compare v2.0.0 with v3.0.0
/agoy.analytics.compare --baseline=v2.0.0 --target=v3.0.0

# Detailed quality comparison
/agoy.analytics.compare --baseline=v2.0.0 --metrics=quality --view=detailed
```

**Output:**
```
Comparison Report: v3.0.0 vs v2.0.0
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 Overall Comparison

┌─────────────────┬──────────┬──────────┬──────────┐
│ Metric          │ v2.0.0   │ v3.0.0   │ Change   │
├─────────────────┼──────────┼──────────┼──────────┤
│ Quality Score   │ 75/100   │ 87/100   │ +16%  ✅ │
│ Test Coverage   │ 68%      │ 78%      │ +15%  ✅ │
│ Code Complexity │ 9.2      │ 7.8      │ -15%  ✅ │
│ Tech Debt       │ 5.2 days │ 2.4 days │ -54%  ✅ │
│ Documentation   │ 72%      │ 85%      │ +18%  ✅ │
│ Performance     │ 245ms    │ 187ms    │ -24%  ✅ │
└─────────────────┴──────────┴──────────┴──────────┘

📈 Improvements
  ✅ All metrics improved
  ✅ Quality score +12 points
  ✅ Coverage above 75% target
  ✅ Technical debt reduced by half
  ✅ Performance gains across board

⚠️  Areas to Watch
  • 3 new modules need coverage
  • Documentation gaps in API
  • Monitor complexity in new features

🎯 Verdict: Significant Improvement
  Overall Change: +23% (excellent)
  Risk Level:     Low
  Recommendation: Ready for release
```

---

## Dashboard Views

### 1. Overview Dashboard
**Displays:** Project health, key metrics, status summary

```bash
/agoy.analytics.dashboard --view=overview
```

**Best For:** Daily check-ins, stakeholder updates

---

### 2. Development Dashboard
**Displays:** Commit activity, file changes, contributor stats

```bash
/agoy.analytics.dashboard --view=development
```

**Best For:** Team leads, velocity tracking

---

### 3. Quality Dashboard
**Displays:** Code quality, test coverage, technical debt

```bash
/agoy.analytics.dashboard --view=quality
```

**Best For:** Quality assurance, sprint reviews

---

### 4. Team Dashboard
**Displays:** Contributor activity, collaboration metrics

```bash
/agoy.analytics.dashboard --view=team
```

**Best For:** Team management, performance reviews

---

### 5. Custom Dashboard
**Displays:** User-defined metrics and widgets

```bash
/agoy.analytics.dashboard --view=custom --config=.agoy/dashboard.yml
```

**Configuration Example:**
```yaml
# .agoy/dashboard.yml
widgets:
  - type: metric
    title: "Sprint Velocity"
    metric: commits
    period: 14
    
  - type: chart
    title: "Quality Trend"
    metric: quality
    period: 30
    
  - type: status
    title: "Current Phase"
    source: workflow
    
  - type: table
    title: "Top Contributors"
    source: team
    limit: 5
```

---

## Integration Examples

### Automated Weekly Reports
```yaml
# .github/workflows/weekly-report.yml
name: Weekly Analytics Report
on:
  schedule:
    - cron: '0 9 * * 1'  # Every Monday at 9 AM

jobs:
  report:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Generate Report
        run: |
          /agoy.analytics.report \
            --type=weekly \
            --format=html \
            --output=reports/weekly-$(date +%Y-%m-%d).html
      
      - name: Send to Team
        run: |
          /agoy.analytics.report \
            --type=weekly \
            --format=pdf \
            --recipients="team@example.com"
```

### Real-time Dashboard
```bash
#!/bin/bash
# scripts/live-dashboard.sh

# Display live dashboard with auto-refresh
watch -n 5 /agoy.analytics.dashboard --view=overview
```

### Slack Integration
```bash
#!/bin/bash
# scripts/daily-metrics-slack.sh

# Generate metrics and post to Slack
METRICS=$(/agoy.analytics.metrics --format=json)

curl -X POST -H 'Content-type: application/json' \
  --data "{\"text\":\"Daily Metrics\", \"attachments\": [{\"text\":\"$METRICS\"}]}" \
  $SLACK_WEBHOOK_URL
```

### Prometheus Export
```bash
#!/bin/bash
# scripts/export-prometheus.sh

# Export metrics in Prometheus format
/agoy.analytics.metrics --format=prometheus > /var/metrics/agoy.prom
```

---

## Best Practices

### 1. Regular Monitoring
```bash
# Daily health check
/agoy.analytics.dashboard --view=overview

# Weekly deep dive
/agoy.analytics.dashboard --view=quality --period=7
```

### 2. Trend Analysis
```bash
# Monthly trends
/agoy.analytics.trends --metric=quality --period=30

# Forecast planning
/agoy.analytics.trends --metric=velocity --forecast=14
```

### 3. Comparative Analysis
```bash
# Compare branches before merge
/agoy.analytics.compare --baseline=main --target=feature/new

# Version comparison
/agoy.analytics.compare --baseline=v2.0.0 --target=v3.0.0
```

### 4. Automated Reporting
```bash
# Weekly team reports
/agoy.analytics.report --type=weekly --recipients="team@example.com"

# Monthly stakeholder reports
/agoy.analytics.report --type=monthly --format=pdf
```

### 5. Custom Dashboards
```bash
# Create project-specific dashboard
/agoy.analytics.dashboard --view=custom --config=.agoy/dashboard.yml
```

---

## Troubleshooting

### Missing data
```bash
# Regenerate analytics cache
/agoy.analytics.metrics --refresh

# Check data sources
/agoy.analytics.dashboard --debug
```

### Slow dashboard loading
```bash
# Reduce time period
/agoy.analytics.dashboard --period=7

# Use summary view
/agoy.analytics.metrics --breakdown=summary
```

### Inaccurate trends
```bash
# Clear and rebuild cache
rm -rf .agoy/cache/analytics
/agoy.analytics.trends --metric=quality --rebuild
```

---

## Related Commands

- `/agoy.quality.metrics` - Quality-specific metrics
- `/agoy.workflow.status` - Workflow phase status
- `/agoy.change.history` - Change history and audit
- `/agoy.project.status` - Project overview

---

**Version:** 3.0.0-beta  
**Last Updated:** 2025-11-11  
**Category:** Analytics & Reporting
