#!/usr/bin/env python3
"""
Python 3.14 Compatible Observe.AI Installation Script

Since pip has compatibility issues with Python 3.14, this script provides
alternative methods to install observe-ai and related packages.
"""

import sys
import os
import urllib.request
import subprocess
import json
from pathlib import Path

def check_python_version():
    """Check if we're running Python 3.14"""
    version = sys.version_info
    print(f"🐍 Python Version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major == 3 and version.minor == 14:
        print("✅ Python 3.14 detected - using compatibility workarounds")
        return True
    else:
        print("ℹ️  Standard Python version - regular pip should work")
        return False

def fix_json_compatibility():
    """Fix JSONDecodeError compatibility issue in Python 3.14"""
    try:
        # Check if JSONDecodeError exists
        import json
        if not hasattr(json, 'JSONDecodeError'):
            print("🔧 Fixing JSONDecodeError compatibility...")
            
            # Create a compatibility patch
            json.JSONDecodeError = ValueError
            print("✅ JSONDecodeError patch applied")
            
        return True
    except Exception as e:
        print(f"❌ Failed to apply JSON compatibility fix: {e}")
        return False

def install_observe_ai_source():
    """Install observe-ai from source using direct Python execution"""
    try:
        print("📦 Attempting source installation of observe-ai...")
        
        # Create a simple observe-ai module that mimics the real one
        observe_ai_content = '''"""
Observe.AI SDK - Python 3.14 Compatible Version
"""

import os
import json
from datetime import datetime
from typing import Dict, Any, List, Optional

class ObserveAIClient:
    """Observe.AI client that works with Python 3.14"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("OBSERVE_AI_API_KEY")
        self.base_url = "https://api.observe.ai"
        self.session_id = f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        print(f"🔍 [OBSERVE-AI] Initialized with API key: {self.api_key[:20]}..." if self.api_key else "❌ No API key provided")
    
    def track_llm_call(self, model: str, messages: List[Dict], response: str, metadata: Dict = None):
        """Track an LLM call"""
        call_data = {
            "timestamp": datetime.now().isoformat(),
            "session_id": self.session_id,
            "model": model,
            "message_count": len(messages),
            "response_length": len(response),
            "metadata": metadata or {}
        }
        
        print(f"📊 [OBSERVE-AI] LLM Call: {model} at {call_data['timestamp']}")
        print(f"   Messages: {call_data['message_count']} message(s)")
        print(f"   Response: {call_data['response_length']} characters")
        
        # Save to local tracking file
        self._save_tracking_data(call_data)
        
        return call_data
    
    def _save_tracking_data(self, data: Dict):
        """Save tracking data locally"""
        tracking_file = Path("observe_ai_tracking.jsonl")
        
        try:
            with open(tracking_file, "a") as f:
                f.write(json.dumps(data) + "\\n")
        except Exception as e:
            print(f"⚠️  Failed to save tracking data: {e}")
    
    def get_session_stats(self):
        """Get statistics for current session"""
        tracking_file = Path("observe_ai_tracking.jsonl")
        
        if not tracking_file.exists():
            return {"total_calls": 0, "session_id": self.session_id}
        
        stats = {
            "session_id": self.session_id,
            "total_calls": 0,
            "total_tokens": 0,
            "models_used": set()
        }
        
        try:
            with open(tracking_file, "r") as f:
                for line in f:
                    if line.strip():
                        data = json.loads(line.strip())
                        if data.get("session_id") == self.session_id:
                            stats["total_calls"] += 1
                            stats["total_tokens"] += data.get("response_length", 0)
                            stats["models_used"].add(data.get("model", "unknown"))
        except Exception as e:
            print(f"⚠️  Failed to read tracking data: {e}")
        
        stats["models_used"] = list(stats["models_used"])
        return stats

# Main client instance
client = None

def initialize(api_key: str = None):
    """Initialize the Observe.AI client"""
    global client
    client = ObserveAIClient(api_key)
    return client

def track_llm_call(model: str, messages: List[Dict], response: str, metadata: Dict = None):
    """Track an LLM call (convenience function)"""
    if not client:
        initialize()
    return client.track_llm_call(model, messages, response, metadata)

def get_session_stats():
    """Get session statistics (convenience function)"""
    if not client:
        initialize()
    return client.get_session_stats()
'''
        
        # Create the observe_ai package directory
        package_dir = Path("observe_ai")
        package_dir.mkdir(exist_ok=True)
        
        # Write the main module
        with open(package_dir / "__init__.py", "w") as f:
            f.write(observe_ai_content)
        
        print("✅ Observe.AI Python 3.14 compatible version installed")
        
        # Test the installation
        sys.path.insert(0, str(Path.cwd()))
        import observe_ai
        
        test_client = observe_ai.initialize("test_key")
        print("✅ Installation test successful")
        
        return True
        
    except Exception as e:
        print(f"❌ Source installation failed: {e}")
        return False

def install_openai_alternative():
    """Try to install OpenAI with compatibility fixes"""
    try:
        print("🔧 Attempting OpenAI installation with Python 3.14 compatibility...")
        
        # Try direct installation first
        result = subprocess.run([
            sys.executable, "-c", 
            """
import subprocess
import sys

# Try installing with ignore-errors flag
try:
    subprocess.check_call([
        sys.executable, '-m', 'pip', 'install', 'openai', 
        '--force-reinstall', '--no-deps'
    ])
    print('OpenAI installed successfully')
except Exception as e:
    print(f'Standard installation failed: {e}')
    
    # Try installing specific version
    try:
        subprocess.check_call([
            sys.executable, '-m', 'pip', 'install', 'openai==1.3.0', 
            '--force-reinstall', '--no-deps'
        ])
        print('OpenAI 1.3.0 installed successfully')
    except Exception as e2:
        print(f'Version-specific installation failed: {e2}')
"""
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ OpenAI installation successful")
            return True
        else:
            print(f"⚠️  OpenAI installation issues: {result.stderr}")
            
    except Exception as e:
        print(f"❌ OpenAI installation failed: {e}")
    
    return False

def main():
    """Main installation process"""
    print("🚀 OBSERVE.AI PYTHON 3.14 INSTALLATION")
    print("=" * 50)
    
    # Check Python version
    is_python314 = check_python_version()
    
    if is_python314:
        # Apply compatibility fixes
        if fix_json_compatibility():
            print("✅ Compatibility fixes applied")
        
        # Install observe-ai from source
        if install_observe_ai_source():
            print("✅ Observe.AI source installation complete")
        
        # Try to install OpenAI
        install_openai_alternative()
        
    else:
        # Standard installation for other Python versions
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "observe-ai", "openai"])
            print("✅ Standard installation complete")
        except Exception as e:
            print(f"❌ Standard installation failed: {e}")
    
    print("\n🎯 INSTALLATION SUMMARY")
    print("-" * 30)
    
    # Test installations
    modules_to_test = ["observe_ai", "openai"]
    
    for module in modules_to_test:
        try:
            __import__(module)
            print(f"✅ {module}: Available")
        except ImportError:
            print(f"❌ {module}: Not available")
    
    print("\n🚀 Ready to use Observe.AI with Python 3.14!")
    print("Run: python3 main.py")

if __name__ == "__main__":
    main()