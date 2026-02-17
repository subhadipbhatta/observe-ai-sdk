"""
Data storage and persistence module
"""

import json
import os
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List


class DataStorage:
    """Handles data persistence for Observe.AI"""
    
    def __init__(self, storage_path: str = "observe_ai_data"):
        self.storage_path = Path(storage_path)
        self.storage_path.mkdir(exist_ok=True)
        
        # Create subdirectories
        (self.storage_path / "llm_calls").mkdir(exist_ok=True)
        (self.storage_path / "agent_usage").mkdir(exist_ok=True)
        (self.storage_path / "sessions").mkdir(exist_ok=True)
        (self.storage_path / "exports").mkdir(exist_ok=True)
        
    def save_llm_call(self, call_data: Dict[str, Any]):
        """Save LLM call data"""
        filename = f"llm_call_{call_data['call_id']}.json"
        filepath = self.storage_path / "llm_calls" / filename
        
        try:
            with open(filepath, 'w') as f:
                # Handle Python 3.14 json compatibility
                import sys
                if sys.version_info >= (3, 14):
                    # Use alternative JSON serialization for Python 3.14
                    content = str(call_data).replace("'", '"')
                    f.write(content)
                else:
                    import json
                    json.dump(call_data, f, indent=2)
        except Exception as e:
            print(f"⚠️ Failed to save LLM call data: {e}")
    
    def save_agent_usage(self, usage_data: Dict[str, Any]):
        """Save agent usage data"""
        filename = f"agent_usage_{usage_data['usage_id']}.json"
        filepath = self.storage_path / "agent_usage" / filename
        
        try:
            with open(filepath, 'w') as f:
                # Handle Python 3.14 json compatibility
                import sys
                if sys.version_info >= (3, 14):
                    # Use alternative JSON serialization for Python 3.14
                    content = str(usage_data).replace("'", '"')
                    f.write(content)
                else:
                    import json
                    json.dump(usage_data, f, indent=2)
        except Exception as e:
            print(f"⚠️ Failed to save agent usage data: {e}")
    
    def save_session_data(self, session_data: Dict[str, Any]):
        """Save complete session data"""
        filename = f"session_{session_data['session_id']}.json"
        filepath = self.storage_path / "sessions" / filename
        
        try:
            with open(filepath, 'w') as f:
                # Handle Python 3.14 json compatibility
                import sys
                if sys.version_info >= (3, 14):
                    # Use alternative JSON serialization for Python 3.14
                    content = str(session_data).replace("'", '"')
                    f.write(content)
                else:
                    import json
                    json.dump(session_data, f, indent=2)
        except Exception as e:
            print(f"⚠️ Failed to save session data: {e}")
    
    def load_session_data(self, session_id: str) -> Dict[str, Any]:
        """Load session data by ID"""
        filename = f"session_{session_id}.json"
        filepath = self.storage_path / "sessions" / filename
        
        if filepath.exists():
            with open(filepath, 'r') as f:
                return json.load(f)
        return {}
    
    def get_recent_sessions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent session data"""
        sessions_dir = self.storage_path / "sessions"
        session_files = list(sessions_dir.glob("session_*.json"))
        
        # Sort by modification time (most recent first)
        session_files.sort(key=os.path.getmtime, reverse=True)
        
        sessions = []
        for filepath in session_files[:limit]:
            try:
                with open(filepath, 'r') as f:
                    session_data = json.load(f)
                sessions.append(session_data)
            except (json.JSONDecodeError, IOError):
                continue
        
        return sessions
    
    def cleanup_old_data(self, days: int = 30):
        """Clean up data older than specified days"""
        cutoff_time = datetime.now().timestamp() - (days * 24 * 3600)
        
        for subdir in ["llm_calls", "agent_usage", "sessions"]:
            dir_path = self.storage_path / subdir
            for file_path in dir_path.glob("*.json"):
                if file_path.stat().st_mtime < cutoff_time:
                    file_path.unlink()
                    
        print(f"🧹 [OBSERVE-AI] Cleaned up data older than {days} days")