"""
Observe.AI Client - Core observability client for LLM tracking
"""

import os
import json
import time
import threading
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Any, Optional
from dataclasses import dataclass, asdict
from uuid import uuid4

from .tracker import LLMTracker, AgentTracker
from .analytics import CostAnalyzer, PerformanceAnalyzer
from .dashboard import DashboardGenerator, ReportGenerator
from .storage import DataStorage


@dataclass
class SessionConfig:
    """Configuration for Observe.AI session"""
    session_id: str
    api_key: str
    project_name: str
    environment: str
    cost_tracking: bool
    real_time_analytics: bool
    auto_export: bool
    storage_path: str


class ObserveAIClient:
    """
    Main Observe.AI client for comprehensive LLM observability
    
    Features:
    - Real-time LLM call tracking
    - Cost analysis and projections
    - Agent performance monitoring
    - Interactive dashboard generation
    - Multi-format data export
    """
    
    def __init__(self, api_key: str = None, config: Dict[str, Any] = None):
        """
        Initialize Observe.AI client
        
        Args:
            api_key: Your Observe.AI API key (or use OBSERVE_AI_API_KEY env var)
            config: Additional configuration options
        """
        self.api_key = api_key or os.getenv("OBSERVE_AI_API_KEY")
        self.config = config or {}
        
        # Session configuration
        self.session_config = SessionConfig(
            session_id=f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{str(uuid4())[:8]}",
            api_key=self.api_key,
            project_name=self.config.get("project_name", "observe-ai-project"),
            environment=self.config.get("environment", "development"),
            cost_tracking=self.config.get("cost_tracking", True),
            real_time_analytics=self.config.get("real_time_analytics", True),
            auto_export=self.config.get("auto_export", False),
            storage_path=self.config.get("storage_path", "observe_ai_data")
        )
        
        # Initialize components
        self.storage = DataStorage(self.session_config.storage_path)
        self.llm_tracker = LLMTracker(self.session_config)
        self.agent_tracker = AgentTracker(self.session_config)
        self.cost_analyzer = CostAnalyzer(self.session_config)
        self.performance_analyzer = PerformanceAnalyzer(self.session_config)
        self.dashboard_generator = DashboardGenerator(self.session_config)
        self.report_generator = ReportGenerator(self.session_config)
        
        # Session tracking
        self.session_start = datetime.now()
        self.session_data = {
            "session_id": self.session_config.session_id,
            "start_time": self.session_start.isoformat(),
            "project_name": self.session_config.project_name,
            "environment": self.session_config.environment,
            "llm_calls": [],
            "agent_usage": [],
            "costs": {},
            "performance_metrics": {}
        }
        
        # Real-time processing thread
        self._stop_processing = threading.Event()
        if self.session_config.real_time_analytics:
            self._processing_thread = threading.Thread(target=self._real_time_processor, daemon=True)
            self._processing_thread.start()
        
        print(f"🔍 [OBSERVE-AI] Initialized session: {self.session_config.session_id}")
        if self.api_key:
            print(f"🔑 [OBSERVE-AI] API Key: {self.api_key[:20]}...")
        else:
            print("⚠️  [OBSERVE-AI] No API key provided - using local tracking only")
    
    def track_llm_call(self, model: str, messages: List[Dict], response: str, metadata: Dict = None) -> Dict[str, Any]:
        """
        Track an LLM API call with comprehensive metrics
        
        Args:
            model: LLM model name (e.g., 'gpt-4', 'claude-3')
            messages: List of message dictionaries
            response: LLM response text
            metadata: Additional metadata
            
        Returns:
            Dict containing call tracking data
        """
        call_data = self.llm_tracker.track_call(model, messages, response, metadata)
        
        # Add to session data
        self.session_data["llm_calls"].append(call_data)
        
        # Real-time cost calculation
        if self.session_config.cost_tracking:
            cost_data = self.cost_analyzer.calculate_call_cost(call_data)
            call_data.update(cost_data)
        
        # Store data
        self.storage.save_llm_call(call_data)
        
        print(f"📊 [OBSERVE-AI] LLM Call: {model} at {call_data['timestamp']}")
        print(f"   Messages: {len(messages)} | Response: {len(response)} chars")
        if self.session_config.cost_tracking and 'cost_usd' in call_data:
            print(f"   Cost: ${call_data['cost_usd']:.4f}")
        
        return call_data
    
    def track_agent_usage(self, agent_name: str, operation: str, duration: float = None, metadata: Dict = None) -> Dict[str, Any]:
        """
        Track agent usage and performance
        
        Args:
            agent_name: Name of the agent
            operation: Operation being performed
            duration: Operation duration in seconds
            metadata: Additional metadata
            
        Returns:
            Dict containing agent tracking data
        """
        usage_data = self.agent_tracker.track_usage(agent_name, operation, duration, metadata)
        
        # Add to session data
        self.session_data["agent_usage"].append(usage_data)
        
        # Performance analysis
        perf_data = self.performance_analyzer.analyze_agent_performance(usage_data)
        usage_data.update(perf_data)
        
        # Store data
        self.storage.save_agent_usage(usage_data)
        
        print(f"🤖 [OBSERVE-AI] Agent: {agent_name} | Operation: {operation}")
        if duration:
            print(f"   Duration: {duration:.2f}s")
        
        return usage_data
    
    def get_session_stats(self) -> Dict[str, Any]:
        """
        Get comprehensive session statistics
        
        Returns:
            Dict containing session statistics
        """
        current_time = datetime.now()
        session_duration = (current_time - self.session_start).total_seconds()
        
        # LLM statistics
        llm_stats = self.llm_tracker.get_session_stats()
        
        # Agent statistics
        agent_stats = self.agent_tracker.get_session_stats()
        
        # Cost analysis
        cost_stats = self.cost_analyzer.get_session_costs()
        
        # Performance metrics
        performance_stats = self.performance_analyzer.get_session_performance()
        
        stats = {
            "session_id": self.session_config.session_id,
            "session_duration": session_duration,
            "session_duration_formatted": str(timedelta(seconds=int(session_duration))),
            "timestamp": current_time.isoformat(),
            "llm_stats": llm_stats,
            "agent_stats": agent_stats,
            "cost_stats": cost_stats,
            "performance_stats": performance_stats,
            "total_calls": len(self.session_data["llm_calls"]),
            "total_agent_operations": len(self.session_data["agent_usage"])
        }
        
        return stats
    
    def calculate_costs(self) -> Dict[str, Any]:
        """
        Calculate detailed cost analysis for the session
        
        Returns:
            Dict containing cost breakdown and projections
        """
        return self.cost_analyzer.calculate_detailed_costs(
            self.session_data["llm_calls"],
            self.session_data["agent_usage"]
        )
    
    def generate_html_report(self, output_path: str = "observe_ai_report.html") -> str:
        """
        Generate comprehensive HTML analytics report
        
        Args:
            output_path: Path to save the HTML report
            
        Returns:
            Path to generated report
        """
        stats = self.get_session_stats()
        costs = self.calculate_costs()
        
        report_path = self.report_generator.generate_html_report(
            stats, costs, output_path
        )
        
        print(f"📊 [OBSERVE-AI] HTML report generated: {report_path}")
        return report_path
    
    def generate_dashboard(self, port: int = 8080) -> str:
        """
        Start real-time analytics dashboard
        
        Args:
            port: Port to run dashboard on
            
        Returns:
            Dashboard URL
        """
        return self.dashboard_generator.start_dashboard(
            self.session_data, port
        )
    
    def export_data(self, format: str = "json", output_path: str = None) -> str:
        """
        Export session data in various formats
        
        Args:
            format: Export format ('json', 'csv', 'html')
            output_path: Output file path
            
        Returns:
            Path to exported file
        """
        if format == "json":
            from .exporters import JSONExporter
            exporter = JSONExporter(self.session_config)
        elif format == "csv":
            from .exporters import CSVExporter
            exporter = CSVExporter(self.session_config)
        elif format == "html":
            from .exporters import HTMLExporter
            exporter = HTMLExporter(self.session_config)
        else:
            raise ValueError(f"Unsupported export format: {format}")
        
        return exporter.export(self.session_data, output_path)
    
    def _real_time_processor(self):
        """Real-time data processing thread"""
        while not self._stop_processing.wait(5.0):  # Process every 5 seconds
            try:
                # Update performance metrics
                self.performance_analyzer.update_real_time_metrics(self.session_data)
                
                # Auto-export if enabled
                if self.session_config.auto_export:
                    self.export_data("json", "observe_ai_auto_export.json")
                
            except Exception as e:
                print(f"⚠️  [OBSERVE-AI] Real-time processing error: {e}")
    
    def shutdown(self):
        """Gracefully shutdown the client"""
        print("🛑 [OBSERVE-AI] Shutting down...")
        
        # Stop real-time processing
        if hasattr(self, '_stop_processing'):
            self._stop_processing.set()
        
        # Final export
        if self.session_config.auto_export:
            final_export = self.export_data("json", f"observe_ai_final_{self.session_config.session_id}.json")
            print(f"📁 [OBSERVE-AI] Final export: {final_export}")
        
        # Session summary
        stats = self.get_session_stats()
        print(f"📊 [OBSERVE-AI] Session Summary:")
        print(f"   Duration: {stats['session_duration_formatted']}")
        print(f"   LLM Calls: {stats['total_calls']}")
        print(f"   Agent Operations: {stats['total_agent_operations']}")
        
        if self.session_config.cost_tracking:
            costs = self.calculate_costs()
            print(f"   Total Cost: ${costs.get('total_cost_usd', 0):.4f}")
    
    def __enter__(self):
        """Context manager entry"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.shutdown()