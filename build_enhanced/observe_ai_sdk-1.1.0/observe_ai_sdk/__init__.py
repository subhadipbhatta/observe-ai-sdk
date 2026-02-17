"""
Observe.AI SDK - Professional LLM Observability Platform
========================================================

A comprehensive SDK for tracking, analyzing, and optimizing LLM usage
in production environments with real-time cost monitoring and analytics.

Features:
- Real-time LLM call tracking and cost analysis
- Interactive HTML dashboards and reports
- Agent performance monitoring and optimization
- Session-based analytics with historical data
- Cost projection and budget management
- Production-ready observability platform
"""

__version__ = "1.1.0"
__author__ = "Observe.AI Team"
__email__ = "support@observe.ai"

from .client import ObserveAIClient
from .tracker import LLMTracker, AgentTracker
from .analytics import CostAnalyzer, PerformanceAnalyzer
from .dashboard import DashboardGenerator, ReportGenerator
from .exporters import JSONExporter, CSVExporter, HTMLExporter

# Main client instance (singleton pattern)
_client = None

def initialize(api_key: str = None, config: dict = None):
    """
    Initialize the Observe.AI client
    
    Args:
        api_key: Your Observe.AI API key
        config: Additional configuration options
        
    Returns:
        ObserveAIClient: Initialized client instance
    """
    global _client
    _client = ObserveAIClient(api_key=api_key, config=config or {})
    return _client

def get_client():
    """Get the current client instance"""
    if _client is None:
        raise RuntimeError("Observe.AI not initialized. Call observe_ai.initialize() first.")
    return _client

# Convenience functions
def track_llm_call(model: str, messages: list, response: str, metadata: dict = None):
    """Track an LLM call"""
    return get_client().track_llm_call(model, messages, response, metadata)

def track_agent_usage(agent_name: str, operation: str, duration: float = None, metadata: dict = None):
    """Track agent usage"""
    return get_client().track_agent_usage(agent_name, operation, duration, metadata)

def get_session_stats():
    """Get current session statistics"""
    return get_client().get_session_stats()

def generate_html_report(output_path: str = "observe_ai_report.html"):
    """Generate HTML analytics report"""
    return get_client().generate_html_report(output_path)

def calculate_costs():
    """Calculate current session costs"""
    return get_client().calculate_costs()

# Export main classes for direct usage
__all__ = [
    'initialize',
    'get_client',
    'track_llm_call',
    'track_agent_usage',
    'get_session_stats',
    'generate_html_report',
    'calculate_costs',
    'ObserveAIClient',
    'LLMTracker',
    'AgentTracker',
    'CostAnalyzer',
    'PerformanceAnalyzer',
    'DashboardGenerator',
    'ReportGenerator',
    'JSONExporter',
    'CSVExporter',
    'HTMLExporter'
]