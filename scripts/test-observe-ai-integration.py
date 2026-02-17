#!/usr/bin/env python3
"""
Observe.AI Integration Test
Test if observe-ai is properly integrated and working
"""

import sys
import os
from pathlib import Path

# Add framework to path
framework_root = Path(__file__).parent.parent
sys.path.insert(0, str(framework_root))

def test_observe_ai_import():
    """Test if observe-ai can be imported"""
    print("📦 Testing observe-ai import...")
    try:
        import observe_ai
        print("   ✅ observe-ai imported successfully")
        return True
    except ImportError as e:
        print(f"   ❌ Failed to import observe-ai: {e}")
        return False

def test_dotenv_import():
    """Test if python-dotenv can be imported"""
    print("📦 Testing python-dotenv import...")
    try:
        from dotenv import load_dotenv
        print("   ✅ python-dotenv imported successfully")
        return True
    except ImportError as e:
        print(f"   ❌ Failed to import python-dotenv: {e}")
        return False

def test_env_loading():
    """Test if .env file loads correctly"""
    print("🔧 Testing .env file loading...")
    try:
        from dotenv import load_dotenv
        load_dotenv()
        
        # Check if OBSERVE_AI_API_KEY is loaded
        api_key = os.getenv("OBSERVE_AI_API_KEY")
        if api_key:
            print(f"   ✅ OBSERVE_AI_API_KEY loaded (length: {len(api_key)})")
            print(f"   🔑 API Key preview: {api_key[:20]}...")
            return True
        else:
            print("   ❌ OBSERVE_AI_API_KEY not found in environment")
            return False
    except Exception as e:
        print(f"   ❌ Error loading .env file: {e}")
        return False

def test_observe_ai_initialization():
    """Test if observe-ai initializes properly"""
    print("🚀 Testing observe-ai initialization...")
    try:
        import observe_ai
        from dotenv import load_dotenv
        
        # Load environment variables
        load_dotenv()
        api_key = os.getenv("OBSERVE_AI_API_KEY")
        
        if not api_key:
            print("   ❌ No API key available for initialization")
            return False
        
        # Try to initialize observe-ai
        observe_ai.init(api_key)
        print("   ✅ observe-ai initialized successfully")
        return True
        
    except Exception as e:
        print(f"   ❌ Error initializing observe-ai: {e}")
        return False

def test_integration_in_main():
    """Test if main.py integration works"""
    print("📄 Testing main.py integration...")
    
    main_file = framework_root / "main.py"
    if not main_file.exists():
        print("   ❌ main.py not found")
        return False
    
    try:
        with open(main_file, 'r') as f:
            content = f.read()
        
        # Check for required imports and initialization
        checks = [
            ("import observe_ai", "observe-ai import"),
            ("from dotenv import load_dotenv", "dotenv import"),
            ("load_dotenv()", "environment loading"),
            ("observe_ai.init", "observe-ai initialization"),
            ("OBSERVE_AI_API_KEY", "API key reference")
        ]
        
        all_passed = True
        for check_text, description in checks:
            if check_text in content:
                print(f"   ✅ Found {description}")
            else:
                print(f"   ❌ Missing {description}")
                all_passed = False
        
        return all_passed
        
    except Exception as e:
        print(f"   ❌ Error reading main.py: {e}")
        return False

def main():
    """Main test function"""
    print("🧪 Observe.AI Integration Validation")
    print("=" * 50)
    
    tests = [
        test_observe_ai_import,
        test_dotenv_import,
        test_env_loading,
        test_observe_ai_initialization,
        test_integration_in_main
    ]
    
    results = []
    for test in tests:
        result = test()
        results.append(result)
        print()
    
    # Summary
    passed = sum(results)
    total = len(results)
    
    print("=" * 50)
    print(f"📊 Test Results: {passed}/{total} passed")
    
    if passed == total:
        print("🎉 SUCCESS! Observe.AI is fully integrated!")
        print()
        print("✅ Integration Status:")
        print("   • observe-ai package installed and importable")
        print("   • python-dotenv configured for environment management")
        print("   • OBSERVE_AI_API_KEY loaded from .env file")
        print("   • observe-ai properly initialized in main.py")
        print("   • Ready to track LLM calls automatically")
        print()
        print("🔍 Next: Run your application and check the Observe.AI dashboard")
        print("   • LLM calls will be automatically logged")
        print("   • Visit your Observe.AI dashboard to see tracked operations")
        return 0
    else:
        print("❌ Some integration issues found")
        print("💡 Review the failed tests above and fix the issues")
        return 1

if __name__ == "__main__":
    sys.exit(main())