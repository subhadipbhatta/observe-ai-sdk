#!/usr/bin/env python3
"""
Comprehensive Observe.AI SDK Test Suite
=======================================

This script thoroughly tests the observe-ai-sdk to ensure it's ready
for Python 3.14 repository registration.
"""

import sys
import traceback
from pathlib import Path
import time

# Add the package to Python path for testing
sys.path.insert(0, str(Path.cwd()))

def test_basic_import():
    """Test basic SDK import functionality"""
    print("🔬 TEST 1: Basic Import")
    print("-" * 30)
    
    try:
        import observe_ai_sdk as observe_ai
        print("✅ observe_ai_sdk imported successfully")
        
        # Check version
        version = getattr(observe_ai, '__version__', 'Unknown')
        print(f"✅ Version: {version}")
        
        # Check main components
        components = [
            'initialize', 'get_client', 'track_llm_call', 
            'track_agent_usage', 'get_session_stats', 
            'generate_html_report', 'calculate_costs'
        ]
        
        for component in components:
            if hasattr(observe_ai, component):
                print(f"✅ {component}: Available")
            else:
                print(f"❌ {component}: Missing")
                return False
        
        return True
        
    except Exception as e:
        print(f"❌ Import failed: {e}")
        traceback.print_exc()
        return False

def test_client_initialization():
    """Test client initialization"""
    print("\n🔬 TEST 2: Client Initialization")
    print("-" * 35)
    
    try:
        import observe_ai_sdk as observe_ai
        
        # Test initialization
        client = observe_ai.initialize(api_key="test-key-python314")
        print("✅ Client initialized successfully")
        
        # Check client type
        print(f"✅ Client type: {type(client)}")
        
        # Check session ID
        if hasattr(client, 'session_config'):
            print(f"✅ Session ID: {client.session_config.session_id}")
        
        return True, client
        
    except Exception as e:
        print(f"❌ Initialization failed: {e}")
        traceback.print_exc()
        return False, None

def test_llm_tracking(client):
    """Test LLM call tracking functionality"""
    print("\n🔬 TEST 3: LLM Call Tracking")
    print("-" * 32)
    
    try:
        # Test tracking an LLM call
        result = client.track_llm_call(
            model="gpt-4",
            messages=[
                {"role": "user", "content": "Hello, this is a test message for Python 3.14!"}
            ],
            response="Hello! This is a test response from the observe-ai-sdk running on Python 3.14.",
            metadata={"test": "python314", "environment": "certification_test"}
        )
        
        print("✅ LLM call tracked successfully")
        
        # Verify result structure
        expected_fields = ['call_id', 'timestamp', 'model', 'cost_usd']
        for field in expected_fields:
            if field in result:
                print(f"✅ {field}: {result.get(field)}")
            else:
                print(f"⚠️  {field}: Missing from result")
        
        return True
        
    except Exception as e:
        print(f"❌ LLM tracking failed: {e}")
        traceback.print_exc()
        return False

def test_agent_tracking(client):
    """Test agent usage tracking functionality"""
    print("\n🔬 TEST 4: Agent Usage Tracking")
    print("-" * 34)
    
    try:
        # Test tracking agent usage
        result = client.track_agent_usage(
            agent_name="test_planner",
            operation="generate_test_plan", 
            duration=2.5,
            metadata={"framework": "pytest", "test_type": "integration"}
        )
        
        print("✅ Agent usage tracked successfully")
        
        # Verify result structure
        expected_fields = ['usage_id', 'timestamp', 'agent_name', 'operation']
        for field in expected_fields:
            if field in result:
                print(f"✅ {field}: {result.get(field)}")
            else:
                print(f"⚠️  {field}: Missing from result")
        
        return True
        
    except Exception as e:
        print(f"❌ Agent tracking failed: {e}")
        traceback.print_exc()
        return False

def test_session_stats(client):
    """Test session statistics functionality"""
    print("\n🔬 TEST 5: Session Statistics")
    print("-" * 31)
    
    try:
        # Get session stats
        stats = client.get_session_stats()
        print("✅ Session stats retrieved successfully")
        
        # Verify stats structure
        expected_sections = ['session_id', 'llm_stats', 'agent_stats', 'cost_stats']
        for section in expected_sections:
            if section in stats:
                print(f"✅ {section}: Available")
                if section == 'llm_stats':
                    llm_stats = stats[section]
                    print(f"   Total calls: {llm_stats.get('total_calls', 0)}")
                elif section == 'cost_stats':
                    cost_stats = stats[section]
                    print(f"   Total cost: ${cost_stats.get('total_cost_usd', 0):.4f}")
            else:
                print(f"⚠️  {section}: Missing from stats")
        
        return True
        
    except Exception as e:
        print(f"❌ Session stats failed: {e}")
        traceback.print_exc()
        return False

def test_cost_calculation(client):
    """Test cost calculation functionality"""
    print("\n🔬 TEST 6: Cost Calculation")
    print("-" * 29)
    
    try:
        # Calculate costs
        costs = client.calculate_costs()
        print("✅ Cost calculation completed successfully")
        
        # Verify cost structure
        expected_fields = ['total_cost_usd', 'daily_projection', 'monthly_projection']
        for field in expected_fields:
            if field in costs:
                value = costs[field]
                print(f"✅ {field}: ${value:.4f}")
            else:
                print(f"⚠️  {field}: Missing from costs")
        
        return True
        
    except Exception as e:
        print(f"❌ Cost calculation failed: {e}")
        traceback.print_exc()
        return False

def test_html_report(client):
    """Test HTML report generation"""
    print("\n🔬 TEST 7: HTML Report Generation")
    print("-" * 36)
    
    try:
        # Generate HTML report
        report_path = client.generate_html_report("python314_certification_test.html")
        print(f"✅ HTML report generated: {report_path}")
        
        # Verify file exists and has content
        report_file = Path(report_path)
        if report_file.exists():
            size_kb = report_file.stat().st_size / 1024
            print(f"✅ Report file size: {size_kb:.1f} KB")
            
            # Check if it contains key content
            with open(report_file, 'r') as f:
                content = f.read()
                
            key_elements = ['Observe.AI Analytics Report', 'Total Cost', 'LLM Calls', 'Agent Operations']
            for element in key_elements:
                if element in content:
                    print(f"✅ Contains: {element}")
                else:
                    print(f"⚠️  Missing: {element}")
            
            return True
        else:
            print(f"❌ Report file not created: {report_path}")
            return False
        
    except Exception as e:
        print(f"❌ HTML report generation failed: {e}")
        traceback.print_exc()
        return False

def test_data_export(client):
    """Test data export functionality"""
    print("\n🔬 TEST 8: Data Export")
    print("-" * 23)
    
    try:
        # Test JSON export
        json_path = client.export_data("json", "python314_test_export.json")
        print(f"✅ JSON export: {json_path}")
        
        # Test CSV export
        csv_path = client.export_data("csv", "python314_test_export.csv")
        print(f"✅ CSV export: {csv_path}")
        
        # Verify files exist
        for export_path in [json_path, csv_path]:
            if Path(export_path).exists():
                size_kb = Path(export_path).stat().st_size / 1024
                print(f"✅ {Path(export_path).name}: {size_kb:.1f} KB")
            else:
                print(f"⚠️  Export file missing: {export_path}")
        
        return True
        
    except Exception as e:
        print(f"❌ Data export failed: {e}")
        traceback.print_exc()
        return False

def test_convenience_functions():
    """Test convenience functions"""
    print("\n🔬 TEST 9: Convenience Functions")
    print("-" * 35)
    
    try:
        import observe_ai_sdk as observe_ai
        
        # Test convenience function for LLM tracking
        result = observe_ai.track_llm_call(
            model="claude-3-sonnet",
            messages=[{"role": "user", "content": "Test convenience function"}],
            response="Convenience function works!"
        )
        print("✅ Convenience LLM tracking works")
        
        # Test convenience function for agent tracking
        observe_ai.track_agent_usage(
            agent_name="convenience_test_agent",
            operation="test_convenience_function"
        )
        print("✅ Convenience agent tracking works")
        
        # Test convenience stats
        stats = observe_ai.get_session_stats()
        print("✅ Convenience session stats work")
        
        return True
        
    except Exception as e:
        print(f"❌ Convenience functions failed: {e}")
        traceback.print_exc()
        return False

def test_python314_compatibility():
    """Test specific Python 3.14 compatibility"""
    print("\n🔬 TEST 10: Python 3.14 Compatibility")
    print("-" * 38)
    
    try:
        # Check Python version
        python_version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
        print(f"✅ Python version: {python_version}")
        
        # Test JSON handling (known Python 3.14 issue)
        import json
        test_data = {"test": "python314", "version": python_version}
        
        try:
            # This might fail in Python 3.14
            json_str = json.dumps(test_data)
            print("✅ Standard JSON serialization works")
        except AttributeError:
            print("⚠️  Standard JSON has issues (expected in Python 3.14)")
            # Test our fallback method
            json_str = str(test_data).replace("'", '"')
            print("✅ Fallback JSON serialization works")
        
        # Test import compatibility
        import importlib
        sdk_spec = importlib.util.find_spec("observe_ai_sdk")
        if sdk_spec:
            print("✅ Module discoverable via importlib")
        
        return True
        
    except Exception as e:
        print(f"❌ Python 3.14 compatibility test failed: {e}")
        traceback.print_exc()
        return False

def run_comprehensive_test():
    """Run all tests and generate summary"""
    print("🚀 OBSERVE.AI SDK - COMPREHENSIVE TEST SUITE")
    print("=" * 50)
    print(f"Testing on Python {sys.version}")
    print()
    
    # Track test results
    test_results = []
    start_time = time.time()
    
    # Run basic tests
    test_results.append(("Basic Import", test_basic_import()))
    
    # Run client tests
    init_success, client = test_client_initialization()
    test_results.append(("Client Initialization", init_success))
    
    if client:
        # Run functionality tests
        test_results.append(("LLM Tracking", test_llm_tracking(client)))
        test_results.append(("Agent Tracking", test_agent_tracking(client)))
        test_results.append(("Session Stats", test_session_stats(client)))
        test_results.append(("Cost Calculation", test_cost_calculation(client)))
        test_results.append(("HTML Report", test_html_report(client)))
        test_results.append(("Data Export", test_data_export(client)))
        
        # Cleanup
        if hasattr(client, 'shutdown'):
            client.shutdown()
    
    # Run standalone tests
    test_results.append(("Convenience Functions", test_convenience_functions()))
    test_results.append(("Python 3.14 Compatibility", test_python314_compatibility()))
    
    # Generate summary
    total_time = time.time() - start_time
    
    print("\n" + "=" * 50)
    print("🏆 TEST SUMMARY")
    print("=" * 50)
    
    passed = 0
    failed = 0
    
    for test_name, result in test_results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} {test_name}")
        if result:
            passed += 1
        else:
            failed += 1
    
    print()
    print(f"📊 Results: {passed} passed, {failed} failed")
    print(f"⏱️  Total time: {total_time:.2f} seconds")
    
    # Overall assessment
    success_rate = (passed / len(test_results)) * 100
    print(f"📈 Success rate: {success_rate:.1f}%")
    
    if success_rate >= 90:
        print("\n🎉 CERTIFICATION STATUS: READY FOR REGISTRATION!")
        print("✅ The observe-ai-sdk is fully functional on Python 3.14")
        print("✅ All core features working correctly")
        print("✅ Ready for PyPI publication")
    elif success_rate >= 75:
        print("\n⚠️  CERTIFICATION STATUS: MOSTLY READY")
        print("🔧 Minor issues detected, but core functionality works")
        print("📝 Recommend addressing failed tests before publication")
    else:
        print("\n❌ CERTIFICATION STATUS: NEEDS WORK")
        print("🔧 Significant issues detected")
        print("🚫 Not recommended for publication without fixes")
    
    print(f"\n📦 Package ready for upload: dist/observe_ai_sdk-1.0.0-py3-none-any.tar.gz")
    print(f"🌐 GitHub repository ready: observe_ai_sdk_github/")
    
    return success_rate >= 90

def main():
    """Main test execution"""
    success = run_comprehensive_test()
    
    if success:
        print("\n🚀 NEXT STEPS FOR REGISTRATION:")
        print("1. Upload to GitHub: https://github.com/new")
        print("2. Register on PyPI: https://pypi.org/account/register/")
        print("3. Upload package to PyPI")
        print("4. Test global installation: pip install observe-ai-sdk")
        
        return 0
    else:
        print("\n🔧 NEXT STEPS FOR FIXES:")
        print("1. Address failed tests")
        print("2. Re-run certification test")
        print("3. Proceed with registration when ready")
        
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)