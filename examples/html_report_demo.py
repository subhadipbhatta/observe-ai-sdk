#!/usr/bin/env python3
"""
Observe.AI SDK - HTML Report Generation Example
==============================================

This script demonstrates how to generate comprehensive HTML reports
using the enhanced observe-ai-sdk v1.1.0
"""

import sys
import time
from pathlib import Path

# Add the package to Python path for testing
sys.path.insert(0, str(Path.cwd().parent))

try:
    import observe_ai_sdk as observe_ai
except ImportError:
    print("❌ observe-ai-sdk not found. Please install: pip install observe-ai-sdk")
    sys.exit(1)

def demo_html_report_generation():
    """Demonstrate advanced HTML report generation capabilities"""
    
    print("🚀 OBSERVE.AI SDK v1.1.0 - HTML REPORT DEMO")
    print("=" * 50)
    print(f"📅 Demo Date: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"🐍 Python Version: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")
    print()
    
    # Step 1: Initialize the SDK
    print("🔧 STEP 1: Initializing Observe.AI SDK")
    print("-" * 40)
    
    client = observe_ai.initialize(api_key="demo-html-report-key")
    print("✅ SDK initialized successfully")
    print(f"📋 Session ID: {client.session_config.session_id}")
    print()
    
    # Step 2: Simulate diverse agent activities
    print("🎭 STEP 2: Simulating Agent Activities")
    print("-" * 40)
    
    # Simulate different types of agents and operations
    demo_activities = [
        {
            "agent": "web_testing_agent",
            "operation": "run_playwright_tests", 
            "model": "gpt-4-turbo",
            "duration": 25.5,
            "messages": [
                {"role": "system", "content": "You are a web testing specialist using Playwright for automated testing"},
                {"role": "user", "content": "Generate comprehensive test scenarios for an e-commerce checkout flow"}
            ],
            "response": "I'll create a comprehensive test suite covering user registration, product selection, cart management, payment processing, and order confirmation with edge cases for each step."
        },
        {
            "agent": "api_testing_agent", 
            "operation": "validate_api_responses",
            "model": "claude-3-sonnet",
            "duration": 12.3,
            "messages": [
                {"role": "system", "content": "You are an API testing expert focused on REST API validation"},
                {"role": "user", "content": "Analyze the following API endpoint responses for data integrity"}
            ],
            "response": "API response validation completed. All endpoints return proper status codes, consistent data structures, and appropriate error handling."
        },
        {
            "agent": "performance_analyzer",
            "operation": "analyze_load_test_results", 
            "model": "gpt-4",
            "duration": 18.7,
            "messages": [
                {"role": "system", "content": "You are a performance testing analyst"},
                {"role": "user", "content": "Review load test results and provide optimization recommendations"}
            ],
            "response": "Load test analysis shows 95th percentile response time of 250ms. Recommend database query optimization and caching implementation for 40% performance improvement."
        },
        {
            "agent": "security_auditor",
            "operation": "security_scan_analysis",
            "model": "claude-3-opus", 
            "duration": 32.1,
            "messages": [
                {"role": "system", "content": "You are a cybersecurity expert conducting security audits"},
                {"role": "user", "content": "Analyze security scan results and prioritize vulnerabilities"}
            ],
            "response": "Security audit complete. Identified 3 high-priority vulnerabilities: SQL injection risk, XSS vulnerability, and insecure direct object reference. Detailed remediation plan provided."
        },
        {
            "agent": "data_quality_checker",
            "operation": "validate_data_pipeline",
            "model": "gpt-3.5-turbo",
            "duration": 8.9,
            "messages": [
                {"role": "system", "content": "You are a data quality specialist"},
                {"role": "user", "content": "Validate data pipeline integrity and identify anomalies"}
            ],
            "response": "Data pipeline validation successful. No anomalies detected. All data transformations executing correctly with 99.8% data quality score."
        }
    ]
    
    # Track each activity
    for i, activity in enumerate(demo_activities, 1):
        print(f"   📊 Activity {i}/5: {activity['agent']} - {activity['operation']}")
        
        # Track LLM call
        observe_ai.track_llm_call(
            model=activity["model"],
            messages=activity["messages"],
            response=activity["response"],
            metadata={
                "agent_name": activity["agent"],
                "operation": activity["operation"],
                "demo_step": i
            }
        )
        
        # Track agent operation
        observe_ai.track_agent_usage(
            agent_name=activity["agent"],
            operation=activity["operation"],
            duration=activity["duration"],
            metadata={
                "model_used": activity["model"],
                "demo_step": i,
                "complexity": "high" if activity["duration"] > 20 else "medium"
            }
        )
        
        # Small delay for realistic timing
        time.sleep(0.1)
    
    print("✅ All demo activities tracked successfully")
    print()
    
    # Step 3: Generate session statistics
    print("📊 STEP 3: Generating Session Statistics")
    print("-" * 40)
    
    stats = client.get_session_stats()
    costs = client.calculate_costs()
    
    print(f"📈 Session Overview:")
    print(f"   • Total LLM Calls: {stats['llm_stats']['total_calls']}")
    print(f"   • Total Agent Operations: {stats['agent_stats']['total_operations']}")
    print(f"   • Total Session Cost: ${costs['total_cost_usd']:.4f}")
    print(f"   • Average Operation Duration: {stats['agent_stats'].get('average_duration', 0):.1f}s")
    print()
    
    # Step 4: Generate comprehensive HTML report
    print("🎨 STEP 4: Generating Interactive HTML Report")
    print("-" * 45)
    
    report_filename = f"observe_ai_enhanced_report_{time.strftime('%Y%m%d_%H%M%S')}.html"
    report_path = client.generate_html_report(report_filename)
    
    print(f"✅ Enhanced HTML report generated successfully!")
    print(f"📁 Report Location: {report_path}")
    print()
    
    # Step 5: Additional data exports
    print("📤 STEP 5: Generating Additional Export Formats")
    print("-" * 50)
    
    timestamp = time.strftime('%Y%m%d_%H%M%S')
    
    # JSON export for API integration
    json_path = client.export_data("json", f"observe_ai_data_{timestamp}.json")
    print(f"📄 JSON export: {json_path}")
    
    # CSV export for spreadsheet analysis
    csv_path = client.export_data("csv", f"observe_ai_data_{timestamp}.csv")
    print(f"📊 CSV export: {csv_path}")
    print()
    
    # Step 6: Report summary and next steps
    print("🏆 STEP 6: Report Summary & Next Steps")
    print("-" * 40)
    
    file_sizes = []
    for file_path in [report_path, json_path, csv_path]:
        if Path(file_path).exists():
            size_kb = Path(file_path).stat().st_size / 1024
            file_sizes.append(f"{Path(file_path).name}: {size_kb:.1f} KB")
    
    print("📋 Generated Files:")
    for file_info in file_sizes:
        print(f"   • {file_info}")
    
    print(f"\n🔗 How to View Your HTML Report:")
    print(f"   1. Open your web browser")
    print(f"   2. Navigate to: file://{report_path}")
    print(f"   3. Or double-click: {Path(report_path).name}")
    
    print(f"\n🎯 Report Features:")
    print(f"   • Interactive charts and visualizations")
    print(f"   • Real-time cost analysis and projections")
    print(f"   • Model and agent performance breakdowns")
    print(f"   • Professional styling with Chart.js integration")
    print(f"   • Mobile-responsive design")
    print(f"   • Executive-ready insights and recommendations")
    
    print(f"\n💡 Next Steps:")
    print(f"   • Review the interactive HTML dashboard")
    print(f"   • Import CSV data into your analytics tools")
    print(f"   • Set up automated report generation")
    print(f"   • Integrate with your existing monitoring systems")
    
    # Cleanup
    if hasattr(client, 'shutdown'):
        client.shutdown()
    
    return report_path

def main():
    """Main demonstration function"""
    try:
        report_path = demo_html_report_generation()
        
        print("\n" + "=" * 50)
        print("🎉 HTML REPORT GENERATION DEMO COMPLETE!")
        print("=" * 50)
        
        print(f"\n✅ Successfully generated enhanced HTML report")
        print(f"📊 Report includes interactive charts, cost analysis, and insights")
        print(f"🚀 Ready for production use with observe-ai-sdk v1.1.0")
        
        print(f"\n📋 Quick Commands:")
        print(f"   View report: open {report_path}")
        print(f"   Install SDK: pip install observe-ai-sdk")
        print(f"   Documentation: https://github.com/observe-ai/observe-ai-sdk")
        
        return True
        
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)