"""
Tracking modules for LLM calls and agent usage
"""

import time
from datetime import datetime
from typing import Dict, List, Any, Optional
from uuid import uuid4
from dataclasses import dataclass


@dataclass
class LLMCall:
    """Data class for LLM call tracking"""
    call_id: str
    timestamp: str
    model: str
    messages: List[Dict]
    response: str
    response_length: int
    duration: float
    metadata: Dict[str, Any]


@dataclass 
class AgentUsage:
    """Data class for agent usage tracking"""
    usage_id: str
    timestamp: str
    agent_name: str
    operation: str
    duration: Optional[float]
    metadata: Dict[str, Any]


class LLMTracker:
    """Tracks LLM API calls and usage patterns"""
    
    def __init__(self, config):
        self.config = config
        self.calls = []
        self.models_used = set()
        
    def track_call(self, model: str, messages: List[Dict], response: str, metadata: Dict = None) -> Dict[str, Any]:
        """Track an LLM API call"""
        start_time = time.time()
        call_id = str(uuid4())
        timestamp = datetime.now().isoformat()
        
        call_data = {
            "call_id": call_id,
            "timestamp": timestamp,
            "model": model,
            "message_count": len(messages),
            "messages": messages if len(str(messages)) < 1000 else messages[:2],  # Truncate large messages
            "response": response,
            "response_length": len(response),
            "duration": time.time() - start_time,
            "metadata": metadata or {},
            "session_id": self.config.session_id
        }
        
        self.calls.append(call_data)
        self.models_used.add(model)
        
        return call_data
    
    def get_session_stats(self) -> Dict[str, Any]:
        """Get LLM usage statistics for current session"""
        if not self.calls:
            return {
                "total_calls": 0,
                "models_used": [],
                "total_tokens": 0,
                "average_response_length": 0,
                "total_duration": 0
            }
        
        total_tokens = sum(call.get("response_length", 0) for call in self.calls)
        total_duration = sum(call.get("duration", 0) for call in self.calls)
        
        return {
            "total_calls": len(self.calls),
            "models_used": list(self.models_used),
            "total_tokens": total_tokens,
            "average_response_length": total_tokens / len(self.calls),
            "total_duration": total_duration,
            "average_duration": total_duration / len(self.calls),
            "calls_by_model": self._get_calls_by_model()
        }
    
    def _get_calls_by_model(self) -> Dict[str, int]:
        """Get call count by model"""
        model_counts = {}
        for call in self.calls:
            model = call.get("model", "unknown")
            model_counts[model] = model_counts.get(model, 0) + 1
        return model_counts


class AgentTracker:
    """Tracks agent usage and performance"""
    
    def __init__(self, config):
        self.config = config
        self.usage_records = []
        self.agents_used = set()
        
    def track_usage(self, agent_name: str, operation: str, duration: float = None, metadata: Dict = None) -> Dict[str, Any]:
        """Track agent usage"""
        usage_id = str(uuid4())
        timestamp = datetime.now().isoformat()
        
        usage_data = {
            "usage_id": usage_id,
            "timestamp": timestamp,
            "agent_name": agent_name,
            "operation": operation,
            "duration": duration,
            "metadata": metadata or {},
            "session_id": self.config.session_id
        }
        
        self.usage_records.append(usage_data)
        self.agents_used.add(agent_name)
        
        return usage_data
    
    def get_session_stats(self) -> Dict[str, Any]:
        """Get agent usage statistics for current session"""
        if not self.usage_records:
            return {
                "total_operations": 0,
                "agents_used": [],
                "total_duration": 0,
                "operations_by_agent": {}
            }
        
        total_duration = sum(
            record.get("duration", 0) for record in self.usage_records 
            if record.get("duration") is not None
        )
        
        return {
            "total_operations": len(self.usage_records),
            "agents_used": list(self.agents_used),
            "total_duration": total_duration,
            "average_duration": total_duration / len(self.usage_records) if self.usage_records else 0,
            "operations_by_agent": self._get_operations_by_agent(),
            "operations_by_type": self._get_operations_by_type()
        }
    
    def _get_operations_by_agent(self) -> Dict[str, int]:
        """Get operation count by agent"""
        agent_counts = {}
        for record in self.usage_records:
            agent = record.get("agent_name", "unknown")
            agent_counts[agent] = agent_counts.get(agent, 0) + 1
        return agent_counts
    
    def _get_operations_by_type(self) -> Dict[str, int]:
        """Get operation count by type"""
        operation_counts = {}
        for record in self.usage_records:
            operation = record.get("operation", "unknown")
            operation_counts[operation] = operation_counts.get(operation, 0) + 1
        return operation_counts