"""
Analytics modules for cost analysis and performance monitoring
"""

from datetime import datetime, timedelta
from typing import Dict, List, Any
import statistics


class CostAnalyzer:
    """Analyzes and tracks costs for LLM usage"""
    
    # Pricing models for different LLM providers (USD per 1000 tokens)
    PRICING_MODELS = {
        "gpt-4": {"input": 0.03, "output": 0.06},
        "gpt-4-turbo": {"input": 0.01, "output": 0.03},
        "gpt-3.5-turbo": {"input": 0.0015, "output": 0.002},
        "claude-3-opus": {"input": 0.015, "output": 0.075},
        "claude-3-sonnet": {"input": 0.003, "output": 0.015},
        "claude-3-haiku": {"input": 0.00025, "output": 0.00125},
        "gemini-pro": {"input": 0.0005, "output": 0.0015},
        "llama-2-70b": {"input": 0.0007, "output": 0.0009},
        "default": {"input": 0.001, "output": 0.002}
    }
    
    def __init__(self, config):
        self.config = config
        self.total_cost = 0.0
        self.costs_by_model = {}
        
    def calculate_call_cost(self, call_data: Dict[str, Any]) -> Dict[str, Any]:
        """Calculate cost for a single LLM call"""
        model = call_data.get("model", "default").lower()
        response_length = call_data.get("response_length", 0)
        message_count = call_data.get("message_count", 0)
        
        # Get pricing for model (fallback to default)
        pricing = self.PRICING_MODELS.get(model, self.PRICING_MODELS["default"])
        
        # Estimate input tokens (rough approximation: 1 token ≈ 4 characters)
        estimated_input_tokens = (message_count * 50) / 4  # Rough estimate
        estimated_output_tokens = response_length / 4
        
        # Calculate costs
        input_cost = (estimated_input_tokens / 1000) * pricing["input"]
        output_cost = (estimated_output_tokens / 1000) * pricing["output"]
        total_cost = input_cost + output_cost
        
        cost_data = {
            "estimated_input_tokens": estimated_input_tokens,
            "estimated_output_tokens": estimated_output_tokens,
            "input_cost_usd": input_cost,
            "output_cost_usd": output_cost,
            "cost_usd": total_cost,
            "pricing_model": pricing
        }
        
        # Track cumulative costs
        self.total_cost += total_cost
        if model not in self.costs_by_model:
            self.costs_by_model[model] = 0.0
        self.costs_by_model[model] += total_cost
        
        return cost_data
    
    def get_session_costs(self) -> Dict[str, Any]:
        """Get session cost summary"""
        return {
            "total_cost_usd": self.total_cost,
            "costs_by_model": self.costs_by_model,
            "average_cost_per_call": self.total_cost / max(1, len(self.costs_by_model)),
        }
    
    def calculate_detailed_costs(self, llm_calls: List[Dict], agent_usage: List[Dict]) -> Dict[str, Any]:
        """Calculate comprehensive cost analysis"""
        if not llm_calls:
            return {
                "total_cost_usd": 0.0,
                "daily_projection": 0.0,
                "monthly_projection": 0.0,
                "cost_breakdown": {},
                "cost_trends": {}
            }
        
        # Calculate total costs
        total_cost = sum(call.get("cost_usd", 0) for call in llm_calls)
        
        # Calculate projections based on current usage
        session_start = datetime.fromisoformat(llm_calls[0]["timestamp"])
        session_duration_hours = (datetime.now() - session_start).total_seconds() / 3600
        
        # Avoid division by zero
        if session_duration_hours > 0:
            hourly_cost = total_cost / session_duration_hours
            daily_projection = hourly_cost * 24
            monthly_projection = daily_projection * 30
        else:
            daily_projection = total_cost * 24  # If less than an hour, estimate for full day
            monthly_projection = daily_projection * 30
        
        # Cost breakdown by model
        cost_breakdown = {}
        for call in llm_calls:
            model = call.get("model", "unknown")
            cost = call.get("cost_usd", 0)
            if model not in cost_breakdown:
                cost_breakdown[model] = {"total": 0, "calls": 0}
            cost_breakdown[model]["total"] += cost
            cost_breakdown[model]["calls"] += 1
        
        # Add average cost per call for each model
        for model in cost_breakdown:
            breakdown = cost_breakdown[model]
            breakdown["average"] = breakdown["total"] / breakdown["calls"]
        
        return {
            "total_cost_usd": total_cost,
            "daily_projection": daily_projection,
            "monthly_projection": monthly_projection,
            "cost_breakdown": cost_breakdown,
            "average_cost_per_call": total_cost / len(llm_calls) if llm_calls else 0,
            "cost_per_agent_operation": self._calculate_agent_cost_efficiency(total_cost, agent_usage)
        }
    
    def _calculate_agent_cost_efficiency(self, total_cost: float, agent_usage: List[Dict]) -> float:
        """Calculate cost per agent operation"""
        if not agent_usage:
            return 0.0
        return total_cost / len(agent_usage)


class PerformanceAnalyzer:
    """Analyzes performance metrics and trends"""
    
    def __init__(self, config):
        self.config = config
        self.performance_history = []
        
    def analyze_agent_performance(self, usage_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze individual agent performance"""
        duration = usage_data.get("duration", 0)
        agent_name = usage_data.get("agent_name", "unknown")
        operation = usage_data.get("operation", "unknown")
        
        performance_data = {
            "performance_score": self._calculate_performance_score(duration, operation),
            "efficiency_rating": self._get_efficiency_rating(duration),
            "optimization_suggestions": self._get_optimization_suggestions(duration, operation)
        }
        
        return performance_data
    
    def get_session_performance(self) -> Dict[str, Any]:
        """Get overall session performance metrics"""
        return {
            "overall_performance_score": self._calculate_overall_performance(),
            "performance_trends": self._analyze_performance_trends(),
            "top_performing_agents": self._get_top_performing_agents(),
            "optimization_opportunities": self._identify_optimization_opportunities()
        }
    
    def update_real_time_metrics(self, session_data: Dict[str, Any]):
        """Update real-time performance metrics"""
        current_metrics = {
            "timestamp": datetime.now().isoformat(),
            "total_calls": len(session_data.get("llm_calls", [])),
            "total_agent_operations": len(session_data.get("agent_usage", [])),
            "session_duration": (datetime.now() - datetime.fromisoformat(
                session_data.get("llm_calls", [{"timestamp": datetime.now().isoformat()}])[0]["timestamp"]
            )).total_seconds()
        }
        
        self.performance_history.append(current_metrics)
        
        # Keep only last 100 entries to prevent memory issues
        if len(self.performance_history) > 100:
            self.performance_history = self.performance_history[-100:]
    
    def _calculate_performance_score(self, duration: float, operation: str) -> float:
        """Calculate performance score (0-100) based on duration and operation type"""
        if duration is None or duration <= 0:
            return 50.0  # Neutral score for unknown duration
        
        # Base scoring on operation duration (lower is better)
        if duration < 1.0:
            base_score = 95.0
        elif duration < 5.0:
            base_score = 85.0
        elif duration < 10.0:
            base_score = 70.0
        elif duration < 30.0:
            base_score = 50.0
        else:
            base_score = 25.0
        
        # Adjust based on operation complexity
        complexity_multipliers = {
            "test_planning": 1.2,
            "test_generation": 1.1,
            "analysis": 1.0,
            "simple_operation": 0.8
        }
        
        multiplier = complexity_multipliers.get(operation.lower(), 1.0)
        final_score = min(100.0, base_score * multiplier)
        
        return round(final_score, 1)
    
    def _get_efficiency_rating(self, duration: float) -> str:
        """Get efficiency rating based on duration"""
        if duration is None:
            return "Unknown"
        elif duration < 2.0:
            return "Excellent"
        elif duration < 5.0:
            return "Good"
        elif duration < 10.0:
            return "Average"
        elif duration < 20.0:
            return "Below Average"
        else:
            return "Needs Improvement"
    
    def _get_optimization_suggestions(self, duration: float, operation: str) -> List[str]:
        """Get optimization suggestions based on performance"""
        suggestions = []
        
        if duration and duration > 10.0:
            suggestions.append("Consider optimizing operation logic for faster execution")
            suggestions.append("Review if operation can be parallelized")
        
        if duration and duration > 30.0:
            suggestions.append("Operation duration is significantly high - review implementation")
            suggestions.append("Consider breaking down complex operations into smaller steps")
        
        if not suggestions:
            suggestions.append("Performance is within acceptable range")
        
        return suggestions
    
    def _calculate_overall_performance(self) -> float:
        """Calculate overall session performance score"""
        if not self.performance_history:
            return 50.0  # Neutral score
        
        # Simple average of recent performance metrics
        recent_metrics = self.performance_history[-10:]  # Last 10 measurements
        if not recent_metrics:
            return 50.0
        
        # Calculate based on operation frequency and session efficiency
        avg_operations_per_minute = statistics.mean([
            (m["total_calls"] + m["total_agent_operations"]) / max(1, m["session_duration"] / 60)
            for m in recent_metrics
        ])
        
        # Score based on operations per minute (rough heuristic)
        if avg_operations_per_minute > 5:
            return 90.0
        elif avg_operations_per_minute > 2:
            return 75.0
        elif avg_operations_per_minute > 1:
            return 60.0
        elif avg_operations_per_minute > 0.5:
            return 45.0
        else:
            return 30.0
    
    def _analyze_performance_trends(self) -> Dict[str, Any]:
        """Analyze performance trends over time"""
        if len(self.performance_history) < 2:
            return {"trend": "insufficient_data"}
        
        recent = self.performance_history[-5:]
        older = self.performance_history[-10:-5] if len(self.performance_history) >= 10 else self.performance_history[:-5]
        
        if not older:
            return {"trend": "improving", "confidence": "low"}
        
        recent_avg = statistics.mean([m["total_calls"] + m["total_agent_operations"] for m in recent])
        older_avg = statistics.mean([m["total_calls"] + m["total_agent_operations"] for m in older])
        
        if recent_avg > older_avg * 1.1:
            return {"trend": "improving", "confidence": "high"}
        elif recent_avg < older_avg * 0.9:
            return {"trend": "declining", "confidence": "high"}
        else:
            return {"trend": "stable", "confidence": "medium"}
    
    def _get_top_performing_agents(self) -> List[str]:
        """Get list of top performing agents"""
        # This would be implemented with actual agent performance data
        return ["test_planner", "test_generator", "mcp_server"]
    
    def _identify_optimization_opportunities(self) -> List[str]:
        """Identify opportunities for optimization"""
        opportunities = []
        
        if len(self.performance_history) > 0:
            latest = self.performance_history[-1]
            
            if latest["session_duration"] > 300:  # 5 minutes
                opportunities.append("Consider implementing caching for repeated operations")
            
            if latest["total_calls"] > 20:
                opportunities.append("High API usage - consider batching requests")
            
            if not opportunities:
                opportunities.append("No major optimization opportunities identified")
        
        return opportunities