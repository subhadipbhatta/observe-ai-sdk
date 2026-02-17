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
        """Generate comprehensive HTML report with interactive features"""
        
        # Calculate additional metrics
        total_llm_calls = stats.get('llm_stats', {}).get('total_calls', 0)
        total_agent_ops = stats.get('agent_stats', {}).get('total_operations', 0)
        total_cost = costs.get('total_cost_usd', 0)
        daily_projection = costs.get('daily_projection', 0)
        monthly_projection = costs.get('monthly_projection', 0)
        
        # Generate model breakdown chart data
        model_breakdown = stats.get('llm_stats', {}).get('model_breakdown', {})
        model_chart_data = [f"['{model}', {count}]" for model, count in model_breakdown.items()]
        model_chart_str = ','.join(model_chart_data) if model_chart_data else "['No Data', 1]"
        
        # Generate agent breakdown chart data
        agent_breakdown = stats.get('agent_stats', {}).get('agent_breakdown', {})
        agent_chart_data = [f"['{agent}', {count}]" for agent, count in agent_breakdown.items()]
        agent_chart_str = ','.join(agent_chart_data) if agent_chart_data else "['No Data', 1]"
        
        # Generate comprehensive HTML report with enhanced styling and interactivity
        html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Observe.AI Analytics Report - {datetime.now().strftime('%Y-%m-%d')}</title>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
            overflow: hidden;
        }}
        
        .header {{
            background: linear-gradient(135deg, #4a5568 0%, #2d3748 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }}
        
        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
            font-weight: 300;
        }}
        
        .header .subtitle {{
            font-size: 1.1em;
            opacity: 0.9;
        }}
        
        .metrics-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            padding: 30px;
        }}
        
        .metric-card {{
            background: white;
            padding: 25px;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
            border-left: 4px solid #4299e1;
            transition: transform 0.2s ease;
        }}
        
        .metric-card:hover {{
            transform: translateY(-2px);
            box-shadow: 0 8px 15px rgba(0,0,0,0.1);
        }}
        
        .metric-card h3 {{
            color: #4a5568;
            font-size: 0.9em;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 10px;
        }}
        
        .metric-value {{
            font-size: 2.2em;
            font-weight: bold;
            color: #2d3748;
        }}
        
        .metric-change {{
            font-size: 0.9em;
            color: #68d391;
            margin-top: 5px;
        }}
        
        .chart-section {{
            padding: 30px;
            background: #f7fafc;
        }}
        
        .chart-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
            gap: 30px;
        }}
        
        .chart-container {{
            background: white;
            padding: 25px;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        }}
        
        .chart-title {{
            font-size: 1.3em;
            font-weight: 600;
            margin-bottom: 20px;
            color: #4a5568;
            text-align: center;
        }}
        
        .insights {{
            background: #edf2f7;
            padding: 30px;
        }}
        
        .insight-card {{
            background: white;
            padding: 20px;
            margin: 15px 0;
            border-radius: 8px;
            border-left: 4px solid #38b2ac;
        }}
        
        .cost-breakdown {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }}
        
        .cost-item {{
            display: inline-block;
            margin: 10px 20px;
            text-align: center;
        }}
        
        .cost-item .label {{
            display: block;
            font-size: 0.9em;
            opacity: 0.8;
            margin-bottom: 5px;
        }}
        
        .cost-item .value {{
            display: block;
            font-size: 1.8em;
            font-weight: bold;
        }}
        
        .footer {{
            background: #2d3748;
            color: white;
            padding: 20px;
            text-align: center;
        }}
        
        @media (max-width: 768px) {{
            .metrics-grid {{
                grid-template-columns: 1fr;
            }}
            .chart-grid {{
                grid-template-columns: 1fr;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <!-- Header -->
        <div class="header">
            <h1>🔍 Observe.AI Analytics Report</h1>
            <div class="subtitle">Generated on {datetime.now().strftime('%B %d, %Y at %H:%M:%S')}</div>
        </div>
        
        <!-- Key Metrics -->
        <div class="metrics-grid">
            <div class="metric-card">
                <h3>📊 Total LLM Calls</h3>
                <div class="metric-value">{total_llm_calls:,}</div>
                <div class="metric-change">✅ All calls tracked</div>
            </div>
            
            <div class="metric-card">
                <h3>🤖 Agent Operations</h3>
                <div class="metric-value">{total_agent_ops:,}</div>
                <div class="metric-change">🚀 Active monitoring</div>
            </div>
            
            <div class="metric-card">
                <h3>💰 Total Cost</h3>
                <div class="metric-value">${total_cost:.4f}</div>
                <div class="metric-change">📈 Real-time tracking</div>
            </div>
            
            <div class="metric-card">
                <h3>⚡ Avg Cost/Operation</h3>
                <div class="metric-value">${(total_cost/(total_llm_calls + total_agent_ops) if (total_llm_calls + total_agent_ops) > 0 else 0):.4f}</div>
                <div class="metric-change">💡 Efficiency metric</div>
            </div>
        </div>
        
        <!-- Charts -->
        <div class="chart-section">
            <div class="chart-grid">
                <div class="chart-container">
                    <div class="chart-title">🎯 Model Usage Distribution</div>
                    <canvas id="modelChart" width="400" height="300"></canvas>
                </div>
                
                <div class="chart-container">
                    <div class="chart-title">🤖 Agent Activity Breakdown</div>
                    <canvas id="agentChart" width="400" height="300"></canvas>
                </div>
            </div>
        </div>
        
        <!-- Cost Projections -->
        <div class="cost-breakdown">
            <h2 style="margin-bottom: 30px;">💰 Cost Analysis & Projections</h2>
            <div class="cost-item">
                <span class="label">Session Total</span>
                <span class="value">${total_cost:.4f}</span>
            </div>
            <div class="cost-item">
                <span class="label">Daily Projection</span>
                <span class="value">${daily_projection:.2f}</span>
            </div>
            <div class="cost-item">
                <span class="label">Monthly Projection</span>
                <span class="value">${monthly_projection:.2f}</span>
            </div>
        </div>
        
        <!-- Insights -->
        <div class="insights">
            <h2 style="margin-bottom: 20px; color: #4a5568;">📈 Key Insights</h2>
            
            <div class="insight-card">
                <h3 style="color: #38b2ac; margin-bottom: 10px;">🎯 Performance Summary</h3>
                <p>Tracked {total_llm_calls + total_agent_ops} total operations with {total_llm_calls} LLM calls and {total_agent_ops} agent operations. Average cost per operation is ${(total_cost/(total_llm_calls + total_agent_ops) if (total_llm_calls + total_agent_ops) > 0 else 0):.4f}.</p>
            </div>
            
            <div class="insight-card">
                <h3 style="color: #38b2ac; margin-bottom: 10px;">💡 Cost Efficiency</h3>
                <p>Current session cost of ${total_cost:.4f} projects to ${daily_projection:.2f} daily and ${monthly_projection:.2f} monthly spend based on usage patterns.</p>
            </div>
            
            <div class="insight-card">
                <h3 style="color: #38b2ac; margin-bottom: 10px;">🚀 Recommendations</h3>
                <p>Monitor usage patterns for optimization opportunities. Consider implementing cost thresholds and automated alerts for budget management.</p>
            </div>
        </div>
        
        <!-- Footer -->
        <div class="footer">
            <p>Generated by Observe.AI SDK v1.0.0 • Session ID: {stats.get('session_id', 'N/A')} • Python 3.14 Compatible</p>
        </div>
    </div>
    
    <script>
        // Model Usage Chart
        const modelCtx = document.getElementById('modelChart').getContext('2d');
        new Chart(modelCtx, {{
            type: 'doughnut',
            data: {{
                labels: [{','.join([f"'{model}'" for model in model_breakdown.keys()]) if model_breakdown else "'No Data'"}],
                datasets: [{{
                    data: [{','.join([str(count) for count in model_breakdown.values()]) if model_breakdown else "1"}],
                    backgroundColor: [
                        '#4299e1', '#38b2ac', '#ed8936', '#9f7aea', '#48bb78', '#ed64a6'
                    ],
                    borderWidth: 0
                }}]
            }},
            options: {{
                responsive: true,
                maintainAspectRatio: false,
                plugins: {{
                    legend: {{
                        position: 'bottom',
                        labels: {{
                            padding: 20,
                            usePointStyle: true
                        }}
                    }}
                }}
            }}
        }});
        
        // Agent Activity Chart
        const agentCtx = document.getElementById('agentChart').getContext('2d');
        new Chart(agentCtx, {{
            type: 'bar',
            data: {{
                labels: [{','.join([f"'{agent}'" for agent in agent_breakdown.keys()]) if agent_breakdown else "'No Data'"}],
                datasets: [{{
                    label: 'Operations',
                    data: [{','.join([str(count) for count in agent_breakdown.values()]) if agent_breakdown else "1"}],
                    backgroundColor: '#4299e1',
                    borderRadius: 5,
                    borderSkipped: false,
                }}]
            }},
            options: {{
                responsive: true,
                maintainAspectRatio: false,
                scales: {{
                    y: {{
                        beginAtZero: true,
                        grid: {{
                            color: '#e2e8f0'
                        }}
                    }},
                    x: {{
                        grid: {{
                            display: false
                        }}
                    }}
                }},
                plugins: {{
                    legend: {{
                        display: false
                    }}
                }}
            }}
        }});
    </script>
</body>
</html>
        """
        
        # Write to file
        output_file = Path(output_path)
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"📊 [OBSERVE-AI] HTML report generated: {output_file.absolute()}")
        return str(output_file.absolute())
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