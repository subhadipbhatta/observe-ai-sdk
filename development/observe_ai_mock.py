"""
Mock Observe.AI module for development/testing
Replace with actual observe-ai when package installation is resolved
"""

import os
import logging
from datetime import datetime

class ObserveAI:
    def __init__(self):
        self.api_key = None
        self.initialized = False
        self.logger = logging.getLogger("observe_ai_mock")
        
    def init(self, api_key):
        """Initialize Observe.AI with API key"""
        self.api_key = api_key
        self.initialized = True
        
        if api_key:
            self.logger.info(f"Observe.AI Mock initialized with API key: {api_key[:20]}...")
            print(f"🔍 [OBSERVE-AI MOCK] Initialized with API key: {api_key[:20]}...")
        else:
            self.logger.warning("Observe.AI Mock initialized without API key")
            print("⚠️  [OBSERVE-AI MOCK] No API key provided")
    
    def track_llm_call(self, model, messages, response):
        """Mock LLM call tracking"""
        timestamp = datetime.now().isoformat()
        
        self.logger.info(f"LLM Call tracked: {model} at {timestamp}")
        print(f"📊 [OBSERVE-AI MOCK] LLM Call: {model} at {timestamp}")
        print(f"   Messages: {len(messages)} message(s)")
        print(f"   Response: {len(str(response))} characters")

# Create singleton instance
_observe_ai_instance = ObserveAI()

def init(api_key):
    """Initialize Observe.AI"""
    _observe_ai_instance.init(api_key)

def track_llm_call(model, messages, response):
    """Track LLM call"""
    if _observe_ai_instance.initialized:
        _observe_ai_instance.track_llm_call(model, messages, response)
    else:
        print("⚠️  [OBSERVE-AI MOCK] Not initialized - call init() first")

# Auto-track OpenAI calls (monkey patch)
def setup_openai_tracking():
    """Setup automatic OpenAI call tracking"""
    try:
        import openai
        original_create = openai.OpenAI.chat.completions.create
        
        def tracked_create(self, **kwargs):
            result = original_create(**kwargs)
            
            # Track the call
            model = kwargs.get('model', 'unknown')
            messages = kwargs.get('messages', [])
            track_llm_call(model, messages, result)
            
            return result
        
        # Apply monkey patch
        openai.OpenAI.chat.completions.create = tracked_create
        print("✅ [OBSERVE-AI MOCK] OpenAI tracking enabled")
        
    except ImportError:
        print("⚠️  [OBSERVE-AI MOCK] OpenAI not available for tracking")

# Setup tracking when module is imported
setup_openai_tracking()
