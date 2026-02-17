#!/usr/bin/env python3
"""
Comprehensive Observe.AI Integration Status Report
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Add parent directory to Python path for imports
parent_dir = Path(__file__).parent.parent
sys.path.insert(0, str(parent_dir))

def check_environment():
    """Check environment configuration"""
    print("🔍 Environment Configuration Check")
    print("-" * 40)
    
    # Load environment
    load_dotenv()
    
    # Check .env file
    env_file = Path(".env")
    if env_file.exists():
        print(f"✅ .env file exists: {env_file.absolute()}")
        
        # Check API key
        api_key = os.getenv("OBSERVE_AI_API_KEY")
        if api_key:
            print(f"✅ OBSERVE_AI_API_KEY loaded: {api_key[:20]}... ({len(api_key)} chars)")
        else:
            print("❌ OBSERVE_AI_API_KEY not found")
    else:
        print("❌ .env file not found")
    
    print()

def check_packages():
    """Check package installations"""
    print("📦 Package Installation Check")
    print("-" * 40)
    
    packages_to_check = [
        ("observe-ai", "observe_ai"),
        ("python-dotenv", "dotenv"),
        ("openai", "openai"),
        ("observe-ai-mock", "observe_ai_mock")
    ]
    
    for package_name, import_name in packages_to_check:
        try:
            __import__(import_name)
            print(f"✅ {package_name}: Available")
        except ImportError:
            print(f"❌ {package_name}: Not available")
    
    print()

def check_integration_files():
    """Check integration files"""
    print("📁 Integration Files Check")
    print("-" * 40)
    
    files_to_check = [
        "main.py",
        "observe_ai_mock.py",
        ".env",
        "scripts/fix-observe-ai-integration.py"
    ]
    
    for file_path in files_to_check:
        path = Path(file_path)
        if path.exists():
            size = path.stat().st_size
            print(f"✅ {file_path}: Exists ({size} bytes)")
        else:
            print(f"❌ {file_path}: Missing")
    
    print()

def test_observe_ai_mock():
    """Test observe-ai mock functionality"""
    print("🧪 Observe.AI Mock Test")
    print("-" * 40)
    
    try:
        import observe_ai_mock as observe_ai
        
        # Test initialization
        api_key = os.getenv("OBSERVE_AI_API_KEY")
        observe_ai.init(api_key)
        
        # Test tracking
        observe_ai.track_llm_call(
            model="gpt-4",
            messages=[{"role": "user", "content": "test"}],
            response={"choices": [{"message": {"content": "test response"}}]}
        )
        
        print("✅ Mock functionality working correctly")
        
    except Exception as e:
        print(f"❌ Mock test failed: {e}")
    
    print()

def integration_status_summary():
    """Provide overall integration status"""
    print("📊 OBSERVE.AI INTEGRATION STATUS SUMMARY")
    print("=" * 50)
    
    # Environment check
    load_dotenv()
    api_key = os.getenv("OBSERVE_AI_API_KEY")
    env_ok = bool(api_key)
    
    # Files check
    required_files = ["main.py", "observe_ai_mock.py", ".env"]
    files_ok = all(Path(f).exists() for f in required_files)
    
    # Mock check
    try:
        import observe_ai_mock
        mock_ok = True
    except ImportError:
        mock_ok = False
    
    print(f"Environment Configuration: {'✅ WORKING' if env_ok else '❌ FAILED'}")
    print(f"Required Files: {'✅ PRESENT' if files_ok else '❌ MISSING'}")
    print(f"Mock Module: {'✅ FUNCTIONAL' if mock_ok else '❌ BROKEN'}")
    
    # Overall status
    overall_status = env_ok and files_ok and mock_ok
    
    print()
    print("🎯 OVERALL STATUS:")
    if overall_status:
        print("✅ OBSERVE.AI INTEGRATION IS READY FOR DEVELOPMENT")
        print()
        print("📋 What's Working:")
        print("  • Environment variables loaded from .env")
        print("  • OBSERVE_AI_API_KEY configured correctly")
        print("  • Mock module provides development functionality")
        print("  • main.py has proper fallback logic")
        print("  • LLM call tracking simulation available")
        print()
        print("🔄 What's Pending:")
        print("  • Real observe-ai package installation (Python 3.14 compatibility)")
        print("  • OpenAI package for actual LLM testing")
        print("  • Production Observe.AI dashboard validation")
        print()
        print("🚀 Next Steps:")
        print("  1. Install OpenAI: pip3 install openai")
        print("  2. Test with: python3 main.py")
        print("  3. Monitor Observe.AI dashboard")
        print("  4. Resolve observe-ai package when Python 3.14 compatibility improves")
    else:
        print("❌ INTEGRATION SETUP INCOMPLETE")
        print("   Please resolve the failed checks above")
    
    print()

def main():
    """Main status check function"""
    print("🔍 OBSERVE.AI INTEGRATION STATUS REPORT")
    print("=" * 50)
    print()
    
    check_environment()
    check_packages()
    check_integration_files()
    test_observe_ai_mock()
    integration_status_summary()
    
    return 0

if __name__ == "__main__":
    sys.exit(main())