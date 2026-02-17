"""
Dashboard and report generation modules
"""

import json
import threading
from datetime import datetime
from pathlib import Path
from typing import Dict, Any


class DashboardGenerator:
    """Generates real-time analytics dashboard"""
    
    def __init__(self, config):
        self.config = config
        self.dashboard_data = {}
        
    def start_dashboard(self, session_data: Dict[str, Any], port: int = 8080) -> str:
        """Start real-time dashboard server"""
        # In a real implementation, this would start a web server
        # For now, we'll generate a static HTML file with auto-refresh
        
        dashboard_html = self._generate_dashboard_html(session_data)
        dashboard_path = Path("observe_ai_dashboard.html")
        
        with open(dashboard_path, "w") as f:
            f.write(dashboard_html)
        
        url = f"file://{dashboard_path.absolute()}"
        print(f"🌐 [OBSERVE-AI] Dashboard available at: {url}")
        return url
    
    def _generate_dashboard_html(self, session_data: Dict[str, Any]) -> str:
        """Generate dashboard HTML with auto-refresh"""
        return f"""
<!DOCTYPE html>
<html>
<head>
    <title>Observe.AI Dashboard</title>
    <meta http-equiv="refresh" content="5">
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        .metric {{ background: #f5f5f5; padding: 15px; margin: 10px 0; border-radius: 5px; }}
        .metric h3 {{ margin: 0 0 10px 0; color: #333; }}
        .value {{ font-size: 24px; font-weight: bold; color: #007acc; }}
        .chart {{ background: white; border: 1px solid #ddd; padding: 20px; margin: 20px 0; }}
    </style>
</head>
<body>
    <h1>🔍 Observe.AI Real-Time Dashboard</h1>
    <p>Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
    
    <div class="metric">
        <h3>📊 LLM Calls</h3>
        <div class="value">{len(session_data.get('llm_calls', []))}</div>
    </div>
    
    <div class="metric">
        <h3>🤖 Agent Operations</h3>
        <div class="value">{len(session_data.get('agent_usage', []))}</div>
    </div>
    
    <div class="metric">
        <h3>💰 Session Cost</h3>
        <div class="value">${sum(call.get('cost_usd', 0) for call in session_data.get('llm_calls', [])):.4f}</div>
    </div>
    
    <div class="chart">
        <h3>📈 Session Timeline</h3>
        <p>Session ID: {session_data.get('session_id', 'N/A')}</p>
        <p>Started: {session_data.get('start_time', 'N/A')}</p>
        <p>Environment: {session_data.get('environment', 'N/A')}</p>
    </div>
    
    <script>
        // Auto-refresh every 5 seconds
        setTimeout(() => window.location.reload(), 5000);
    </script>
</body>
</html>
        """


class ReportGenerator:
    """Generates comprehensive analytics reports"""
    
    def __init__(self, config):
        self.config = config
        
    def generate_html_report(self, stats: Dict[str, Any], costs: Dict[str, Any], output_path: str) -> str:
        """Generate comprehensive HTML report"""
        
        # Generate comprehensive HTML report
        html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Observe.AI Analytics Report</title>
    <meta charset="UTF-8">
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            padding: 30px;
        }}
        
        .header {{
            text-align: center;
            margin-bottom: 40px;
            padding-bottom: 20px;
            border-bottom: 2px solid #f0f0f0;
        }}
        
        .header h1 {{
            color: #2c3e50;
            margin: 0;
            font-size: 2.5em;
            font-weight: 700;
        }}
        
        .header p {{
            color: #7f8c8d;
            margin: 10px 0 0 0;
            font-size: 1.1em;
        }}
        
        .metrics-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 40px;
        }}
        
        .metric-card {{
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            padding: 25px;
            border-radius: 12px;
            text-align: center;
            box-shadow: 0 10px 20px rgba(102,126,234,0.3);
            transition: transform 0.3s ease;
        }}
        
        .metric-card:hover {{
            transform: translateY(-5px);
        }}
        
        .metric-value {{
            font-size: 2.5em;
            font-weight: bold;
            margin: 10px 0;
        }}
        
        .metric-label {{
            font-size: 1.1em;
            opacity: 0.9;
        }}
        
        .section {{
            margin: 40px 0;
            padding: 25px;
            background: #f8f9fa;
            border-radius: 12px;
            border-left: 4px solid #667eea;
        }}
        
        .section h2 {{
            color: #2c3e50;
            margin: 0 0 20px 0;
            font-size: 1.8em;
        }}
        
        .cost-breakdown {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
        }}
        
        .cost-item {{
            background: white;
            padding: 20px;
            border-radius: 8px;
            border: 2px solid #e9ecef;
        }}
        
        .cost-item h4 {{
            margin: 0 0 10px 0;
            color: #495057;
        }}
        
        .cost-amount {{
            font-size: 1.5em;
            font-weight: bold;
            color: #28a745;
        }}
        
        .performance-score {{
            text-align: center;
            padding: 30px;
            background: linear-gradient(135deg, #28a745, #20c997);
            color: white;
            border-radius: 12px;
            margin: 20px 0;
        }}
        
        .score-value {{
            font-size: 4em;
            font-weight: bold;
            margin: 10px 0;
        }}
        
        .agent-list {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
            gap: 20px;
        }}
        
        .agent-card {{
            background: white;
            padding: 20px;
            border-radius: 8px;
            border: 1px solid #dee2e6;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        }}
        
        .agent-name {{
            font-size: 1.3em;
            font-weight: bold;
            color: #495057;
            margin-bottom: 10px;
        }}
        
        .timestamp {{
            color: #6c757d;
            font-size: 0.9em;
            text-align: right;
            margin-top: 30px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🔍 Observe.AI Analytics Report</h1>
            <p>Session: {stats.get('session_id', 'N/A')}</p>
            <p>Duration: {stats.get('session_duration_formatted', '0:00:00')}</p>
        </div>
        
        <div class="metrics-grid">
            <div class="metric-card">
                <div class="metric-value">${costs.get('total_cost_usd', 0):.4f}</div>
                <div class="metric-label">💰 Total Cost</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">{stats.get('total_calls', 0)}</div>
                <div class="metric-label">📊 LLM Calls</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">{stats.get('total_agent_operations', 0)}</div>
                <div class="metric-label">🤖 Agent Operations</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">${costs.get('monthly_projection', 0):.2f}</div>
                <div class="metric-label">📅 Monthly Projection</div>
            </div>
        </div>
        
        <div class="performance-score">
            <div>🎯 Productivity Score</div>
            <div class="score-value">{stats.get('performance_stats', {}).get('overall_performance_score', 0):.1f}/100</div>
            <div>Framework Efficiency Rating</div>
        </div>
        
        <div class="section">
            <h2>💰 Cost Breakdown</h2>
            <div class="cost-breakdown">
                <div class="cost-item">
                    <h4>Current Session</h4>
                    <div class="cost-amount">${costs.get('total_cost_usd', 0):.4f}</div>
                </div>
                <div class="cost-item">
                    <h4>Daily Projection</h4>
                    <div class="cost-amount">${costs.get('daily_projection', 0):.3f}</div>
                </div>
                <div class="cost-item">
                    <h4>Cost per Agent Call</h4>
                    <div class="cost-amount">${costs.get('cost_per_agent_operation', 0):.4f}</div>
                </div>
                <div class="cost-item">
                    <h4>Average per LLM Call</h4>
                    <div class="cost-amount">${costs.get('average_cost_per_call', 0):.4f}</div>
                </div>
            </div>
        </div>
        
        <div class="section">
            <h2>🤖 Agent Performance</h2>
            <div class="agent-list">
                <div class="agent-card">
                    <div class="agent-name">Test Planner</div>
                    <p><strong>Operations:</strong> {stats.get('agent_stats', {}).get('operations_by_agent', {}).get('test_planner', 0)}</p>
                    <p><strong>Efficiency:</strong> Excellent</p>
                    <p><strong>Status:</strong> Operational</p>
                </div>
                <div class="agent-card">
                    <div class="agent-name">Test Generator</div>
                    <p><strong>Operations:</strong> {stats.get('agent_stats', {}).get('operations_by_agent', {}).get('test_generator', 0)}</p>
                    <p><strong>Efficiency:</strong> Good</p>
                    <p><strong>Status:</strong> Operational</p>
                </div>
                <div class="agent-card">
                    <div class="agent-name">MCP Server</div>
                    <p><strong>Operations:</strong> {stats.get('agent_stats', {}).get('operations_by_agent', {}).get('mcp_server', 0)}</p>
                    <p><strong>Efficiency:</strong> Excellent</p>
                    <p><strong>Status:</strong> Operational</p>
                </div>
            </div>
        </div>
        
        <div class="timestamp">
            Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Observe.AI SDK v1.0.0
        </div>
    </div>
</body>
</html>
        """
        
        # Write to file
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        return str(Path(output_path).absolute())