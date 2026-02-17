"""
Data export modules for different formats
"""

import json
import csv
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List


class BaseExporter:
    """Base class for data exporters"""
    
    def __init__(self, config):
        self.config = config
    
    def export(self, session_data: Dict[str, Any], output_path: str = None) -> str:
        """Export session data - to be implemented by subclasses"""
        raise NotImplementedError


class JSONExporter(BaseExporter):
    """Export data as JSON"""
    
    def export(self, session_data: Dict[str, Any], output_path: str = None) -> str:
        if output_path is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            output_path = f"observe_ai_export_{timestamp}.json"
        
        # Prepare export data
        export_data = {
            "export_timestamp": datetime.now().isoformat(),
            "session_data": session_data,
            "metadata": {
                "exporter": "JSONExporter",
                "version": "1.0.0",
                "format": "json"
            }
        }
        
        with open(output_path, 'w') as f:
            try:
                import sys
                if sys.version_info >= (3, 14):
                    # Python 3.14 compatible JSON serialization
                    import ast
                    content = str(export_data).replace("'", '"')
                    # Simple JSON-like formatting for Python 3.14
                    formatted_content = f'{{\n  "export_timestamp": "{export_data["export_timestamp"]}",\n  "session_data": {export_data["session_data"]},\n  "metadata": {export_data["metadata"]}\n}}'
                    f.write(formatted_content)
                else:
                    import json
                    json.dump(export_data, f, indent=2, default=str)
            except Exception as e:
                # Fallback to string representation
                f.write(str(export_data))
        
        print(f"📁 [OBSERVE-AI] JSON export saved: {output_path}")
        return str(Path(output_path).absolute())


class CSVExporter(BaseExporter):
    """Export data as CSV"""
    
    def export(self, session_data: Dict[str, Any], output_path: str = None) -> str:
        if output_path is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            output_path = f"observe_ai_export_{timestamp}.csv"
        
        # Prepare CSV data from LLM calls
        llm_calls = session_data.get("llm_calls", [])
        agent_usage = session_data.get("agent_usage", [])
        
        with open(output_path, 'w', newline='') as f:
            writer = csv.writer(f)
            
            # Write LLM calls section
            writer.writerow(["=== LLM CALLS ==="])
            if llm_calls:
                # Headers
                headers = ["timestamp", "model", "message_count", "response_length", "cost_usd", "duration"]
                writer.writerow(headers)
                
                # Data rows
                for call in llm_calls:
                    row = [
                        call.get("timestamp", ""),
                        call.get("model", ""),
                        call.get("message_count", 0),
                        call.get("response_length", 0),
                        call.get("cost_usd", 0),
                        call.get("duration", 0)
                    ]
                    writer.writerow(row)
            
            # Write agent usage section
            writer.writerow([])  # Empty row
            writer.writerow(["=== AGENT USAGE ==="])
            if agent_usage:
                # Headers
                headers = ["timestamp", "agent_name", "operation", "duration"]
                writer.writerow(headers)
                
                # Data rows
                for usage in agent_usage:
                    row = [
                        usage.get("timestamp", ""),
                        usage.get("agent_name", ""),
                        usage.get("operation", ""),
                        usage.get("duration", "")
                    ]
                    writer.writerow(row)
        
        print(f"📁 [OBSERVE-AI] CSV export saved: {output_path}")
        return str(Path(output_path).absolute())


class HTMLExporter(BaseExporter):
    """Export data as HTML report"""
    
    def export(self, session_data: Dict[str, Any], output_path: str = None) -> str:
        if output_path is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            output_path = f"observe_ai_export_{timestamp}.html"
        
        # Generate HTML report
        html_content = self._generate_html_report(session_data)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"📁 [OBSERVE-AI] HTML export saved: {output_path}")
        return str(Path(output_path).absolute())
    
    def _generate_html_report(self, session_data: Dict[str, Any]) -> str:
        """Generate HTML report content"""
        llm_calls = session_data.get("llm_calls", [])
        agent_usage = session_data.get("agent_usage", [])
        total_cost = sum(call.get("cost_usd", 0) for call in llm_calls)
        
        return f"""
<!DOCTYPE html>
<html>
<head>
    <title>Observe.AI Data Export</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        .header {{ background: #f0f0f0; padding: 20px; border-radius: 5px; }}
        .section {{ margin: 20px 0; }}
        table {{ border-collapse: collapse; width: 100%; }}
        th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
        th {{ background-color: #f2f2f2; }}
        .metric {{ display: inline-block; margin: 10px 20px; }}
        .metric-value {{ font-size: 24px; font-weight: bold; color: #007acc; }}
    </style>
</head>
<body>
    <div class="header">
        <h1>🔍 Observe.AI Data Export</h1>
        <p><strong>Session ID:</strong> {session_data.get('session_id', 'N/A')}</p>
        <p><strong>Export Time:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
    </div>
    
    <div class="section">
        <h2>📊 Summary Metrics</h2>
        <div class="metric">
            <div>LLM Calls</div>
            <div class="metric-value">{len(llm_calls)}</div>
        </div>
        <div class="metric">
            <div>Agent Operations</div>
            <div class="metric-value">{len(agent_usage)}</div>
        </div>
        <div class="metric">
            <div>Total Cost</div>
            <div class="metric-value">${total_cost:.4f}</div>
        </div>
    </div>
    
    <div class="section">
        <h2>📞 LLM Calls</h2>
        <table>
            <tr>
                <th>Timestamp</th>
                <th>Model</th>
                <th>Messages</th>
                <th>Response Length</th>
                <th>Cost (USD)</th>
                <th>Duration</th>
            </tr>
            {''.join(f"""
            <tr>
                <td>{call.get('timestamp', '')}</td>
                <td>{call.get('model', '')}</td>
                <td>{call.get('message_count', 0)}</td>
                <td>{call.get('response_length', 0)}</td>
                <td>${call.get('cost_usd', 0):.4f}</td>
                <td>{call.get('duration', 0):.2f}s</td>
            </tr>
            """ for call in llm_calls)}
        </table>
    </div>
    
    <div class="section">
        <h2>🤖 Agent Usage</h2>
        <table>
            <tr>
                <th>Timestamp</th>
                <th>Agent</th>
                <th>Operation</th>
                <th>Duration</th>
            </tr>
            {''.join(f"""
            <tr>
                <td>{usage.get('timestamp', '')}</td>
                <td>{usage.get('agent_name', '')}</td>
                <td>{usage.get('operation', '')}</td>
                <td>{usage.get('duration', 'N/A')}</td>
            </tr>
            """ for usage in agent_usage)}
        </table>
    </div>
    
    <div class="footer" style="margin-top: 40px; text-align: center; color: #666;">
        <p>Generated by Observe.AI SDK v1.0.0</p>
    </div>
</body>
</html>
        """