# 📊 HTML Report Generation - Quick Reference Guide

## 🚀 Basic Usage

```python
import observe_ai_sdk as observe_ai

# Initialize
client = observe_ai.initialize(api_key="your-key")

# Track activities
observe_ai.track_llm_call(
    model="gpt-4-turbo",
    messages=[{"role": "user", "content": "Analyze data"}],
    response="Data analysis complete with insights..."
)

# Generate HTML report
report_path = client.generate_html_report("analytics_dashboard.html")
print(f"Report generated: {report_path}")
```

## 🎯 HTML Report Features

### **Interactive Charts**
- Model usage distribution (pie charts)
- Agent performance metrics (bar charts)  
- Cost trends over time (line charts)
- Session activity timeline

### **Professional Design**
- Mobile-responsive layout
- Executive-ready styling
- Chart.js integration
- Gradient backgrounds

### **Comprehensive Analytics**
- Real-time cost tracking
- Agent efficiency metrics
- Usage pattern analysis
- Budget projections

## 📋 Report Sections

1. **Executive Summary**: High-level insights and cost overview
2. **Model Analytics**: Usage distribution and performance metrics
3. **Agent Operations**: Detailed operation tracking and efficiency
4. **Cost Analysis**: Breakdown by model with projections
5. **Recommendations**: AI-powered optimization suggestions

## 💡 Advanced Configuration

```python
# Custom report with specific timeframe
report = client.generate_html_report(
    filename="custom_report.html",
    include_charts=True,
    theme="executive",
    time_range="last_7_days"
)

# Export additional formats
client.export_data("json", "data.json")
client.export_data("csv", "data.csv")
```

## 🔧 Sample Output

**Generated Report Size**: ~7.1 KB
**Load Time**: < 1 second
**Interactive Elements**: Hover charts, sortable tables
**Mobile Compatible**: Yes
**Print Friendly**: Yes

Perfect for executive presentations and production monitoring!