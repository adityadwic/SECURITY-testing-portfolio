#!/usr/bin/env python3
"""
Security Test Report Generator Demo
==================================
Demo untuk menunjukkan automated report generation capabilities
"""

import json
import os
from datetime import datetime

def generate_demo_report():
    """Generate demo security test report"""
    
    # Demo test results (simulated findings)
    demo_results = [
        {
            "test_type": "SQL Injection",
            "test_name": "Login Bypass - Comment-based",
            "status": "VULNERABLE",
            "details": "Successful login bypass using SQL comment injection: admin' --",
            "risk_level": "Critical",
            "timestamp": datetime.now().isoformat()
        },
        {
            "test_type": "SQL Injection", 
            "test_name": "Search Function - Union Injection",
            "status": "VULNERABLE",
            "details": "User data exposed via UNION SELECT injection in search functionality",
            "risk_level": "Critical",
            "timestamp": datetime.now().isoformat()
        },
        {
            "test_type": "Cross-Site Scripting",
            "test_name": "Reflected XSS - Search Parameter",
            "status": "VULNERABLE", 
            "details": "XSS payload reflected in search results: <script>alert('XSS')</script>",
            "risk_level": "High",
            "timestamp": datetime.now().isoformat()
        },
        {
            "test_type": "IDOR",
            "test_name": "Unauthorized Profile Access - admin",
            "status": "VULNERABLE",
            "details": "Admin profile accessible without proper authorization",
            "risk_level": "High",
            "timestamp": datetime.now().isoformat()
        },
        {
            "test_type": "API Security",
            "test_name": "Unauthorized API Access - User Data",
            "status": "VULNERABLE",
            "details": "API endpoint /api/users/1 exposed sensitive data without authentication",
            "risk_level": "Critical",
            "timestamp": datetime.now().isoformat()
        },
        {
            "test_type": "Security Headers",
            "test_name": "X-Content-Type-Options Missing",
            "status": "VULNERABLE",
            "details": "Missing security header: Prevents MIME type sniffing",
            "risk_level": "Medium",
            "timestamp": datetime.now().isoformat()
        },
        {
            "test_type": "Security Headers",
            "test_name": "X-Frame-Options Missing", 
            "status": "VULNERABLE",
            "details": "Missing security header: Prevents clickjacking attacks",
            "risk_level": "Medium",
            "timestamp": datetime.now().isoformat()
        },
        {
            "test_type": "Security Headers",
            "test_name": "Content-Security-Policy Missing",
            "status": "VULNERABLE", 
            "details": "Missing security header: Controls resource loading",
            "risk_level": "Medium",
            "timestamp": datetime.now().isoformat()
        },
        {
            "test_type": "Information Disclosure",
            "test_name": "Server Header Disclosure",
            "status": "VULNERABLE",
            "details": "Server information disclosed: Werkzeug/3.1.2 Python/3.10.14",
            "risk_level": "Low",
            "timestamp": datetime.now().isoformat()
        },
        {
            "test_type": "Authentication",
            "test_name": "Session Management",
            "status": "SECURE",
            "details": "Session tokens properly generated and managed",
            "risk_level": "Info",
            "timestamp": datetime.now().isoformat()
        }
    ]
    
    # Calculate summary
    summary = {
        "Critical": 0,
        "High": 0,
        "Medium": 0,
        "Low": 0,
        "Info": 0,
        "VULNERABLE": 0,
        "SECURE": 0,
        "ERROR": 0
    }
    
    for result in demo_results:
        summary[result['risk_level']] += 1
        summary[result['status']] += 1
    
    test_time = datetime.now()
    base_url = "http://localhost:8081"
    
    # Generate JSON Report
    json_report = {
        "scan_info": {
            "target": base_url,
            "scan_time": test_time.isoformat(),
            "duration": "0:00:45.123456",
            "total_tests": len(demo_results)
        },
        "summary": summary,
        "detailed_results": demo_results
    }
    
    # Create reports directory
    os.makedirs('reports', exist_ok=True)
    
    # Save JSON report
    json_filename = f"reports/security-test-demo-{test_time.strftime('%Y%m%d-%H%M%S')}.json"
    with open(json_filename, 'w', encoding='utf-8') as f:
        json.dump(json_report, f, indent=2, ensure_ascii=False)
    
    # Generate HTML Report
    html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Security Test Report - Demo</title>
    <style>
        body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 0; padding: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; }}
        .container {{ max-width: 1200px; margin: 0 auto; background: white; padding: 30px; border-radius: 15px; box-shadow: 0 20px 40px rgba(0,0,0,0.1); }}
        .header {{ text-align: center; margin-bottom: 30px; padding-bottom: 20px; border-bottom: 3px solid #3498db; }}
        .header h1 {{ color: #2c3e50; margin: 0; font-size: 2.5em; }}
        .header .subtitle {{ color: #7f8c8d; margin-top: 15px; font-size: 1.1em; }}
        .demo-badge {{ background: linear-gradient(45deg, #ff6b6b, #feca57); color: white; padding: 8px 16px; border-radius: 20px; font-weight: bold; display: inline-block; margin-top: 10px; }}
        .summary {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; margin-bottom: 30px; }}
        .summary-card {{ color: white; padding: 25px; border-radius: 15px; text-align: center; box-shadow: 0 10px 20px rgba(0,0,0,0.1); }}
        .summary-card h3 {{ margin: 0; font-size: 2.5em; }}
        .summary-card p {{ margin: 10px 0 0 0; font-size: 1.1em; }}
        .card-total {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); }}
        .card-critical {{ background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%); }}
        .card-high {{ background: linear-gradient(135deg, #ffa726 0%, #ff7043 100%); }}
        .card-medium {{ background: linear-gradient(135deg, #ffeb3b 0%, #ffc107 100%); color: #333; }}
        .card-low {{ background: linear-gradient(135deg, #4caf50 0%, #8bc34a 100%); }}
        .results {{ margin-top: 30px; }}
        .test-category {{ margin-bottom: 30px; background: #f8f9fa; padding: 20px; border-radius: 10px; }}
        .test-category h2 {{ color: #2c3e50; border-bottom: 3px solid #3498db; padding-bottom: 10px; margin-top: 0; }}
        .test-item {{ background: white; border: 1px solid #ddd; border-radius: 8px; margin-bottom: 15px; padding: 20px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
        .test-item.vulnerable {{ border-left: 5px solid #e74c3c; }}
        .test-item.secure {{ border-left: 5px solid #27ae60; }}
        .test-item.error {{ border-left: 5px solid #f39c12; }}
        .test-name {{ font-weight: bold; color: #2c3e50; font-size: 1.1em; }}
        .test-status {{ display: inline-block; padding: 6px 12px; border-radius: 20px; font-size: 0.8em; font-weight: bold; margin-left: 15px; }}
        .status-vulnerable {{ background: #e74c3c; color: white; }}
        .status-secure {{ background: #27ae60; color: white; }}
        .status-error {{ background: #f39c12; color: white; }}
        .test-details {{ color: #555; margin-top: 15px; line-height: 1.6; }}
        .risk-badge {{ display: inline-block; padding: 4px 8px; border-radius: 12px; font-size: 0.7em; font-weight: bold; margin-left: 15px; }}
        .risk-critical {{ background: #e74c3c; color: white; }}
        .risk-high {{ background: #f39c12; color: white; }}
        .risk-medium {{ background: #f1c40f; color: #333; }}
        .risk-low {{ background: #27ae60; color: white; }}
        .risk-info {{ background: #3498db; color: white; }}
        .footer {{ text-align: center; margin-top: 40px; padding-top: 20px; border-top: 3px solid #eee; color: #7f8c8d; }}
        .charts-section {{ margin: 30px 0; }}
        .chart-placeholder {{ background: linear-gradient(45deg, #f1f2f6, #ddd); height: 200px; border-radius: 10px; display: flex; align-items: center; justify-content: center; color: #666; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🛡️ Security Assessment Report</h1>
            <div class="demo-badge">DEMO REPORT</div>
            <div class="subtitle">
                Target: {base_url}<br>
                Scan Time: {test_time.strftime('%Y-%m-%d %H:%M:%S')}<br>
                Duration: 45.12 seconds
            </div>
        </div>
        
        <div class="summary">
            <div class="summary-card card-total">
                <h3>{len(demo_results)}</h3>
                <p>Total Tests Executed</p>
            </div>
            <div class="summary-card card-critical">
                <h3>{summary['Critical']}</h3>
                <p>Critical Issues</p>
            </div>
            <div class="summary-card card-high">
                <h3>{summary['High']}</h3>
                <p>High Risk Issues</p>
            </div>
            <div class="summary-card card-medium">
                <h3>{summary['Medium']}</h3>
                <p>Medium Risk Issues</p>
            </div>
            <div class="summary-card card-low">
                <h3>{summary['Low']}</h3>
                <p>Low Risk Issues</p>
            </div>
        </div>
        
        <div class="charts-section">
            <h2>📊 Risk Distribution</h2>
            <div class="chart-placeholder">
                📊 Risk Level Chart: {summary['Critical']} Critical | {summary['High']} High | {summary['Medium']} Medium | {summary['Low']} Low
            </div>
        </div>
        
        <div class="results">
"""

    # Group results by test type
    grouped_results = {}
    for result in demo_results:
        test_type = result['test_type']
        if test_type not in grouped_results:
            grouped_results[test_type] = []
        grouped_results[test_type].append(result)
    
    # Generate HTML for each test category
    for test_type, tests in grouped_results.items():
        html_content += f"""
            <div class="test-category">
                <h2>🔍 {test_type} Tests</h2>
"""
        for test in tests:
            status_class = test['status'].lower()
            risk_class = test['risk_level'].lower()
            
            html_content += f"""
                <div class="test-item {status_class}">
                    <div class="test-name">
                        {test['test_name']}
                        <span class="test-status status-{status_class}">{test['status']}</span>
                        <span class="risk-badge risk-{risk_class}">{test['risk_level']}</span>
                    </div>
                    <div class="test-details">{test['details']}</div>
                </div>
"""
        html_content += "</div>"
    
    html_content += f"""
        </div>
        
        <div class="footer">
            <h3>🎯 Executive Summary</h3>
            <p><strong>Security Posture:</strong> Multiple critical vulnerabilities identified requiring immediate attention</p>
            <p><strong>Priority Actions:</strong> Address SQL injection and XSS vulnerabilities first</p>
            <p><strong>Compliance:</strong> Application does not meet OWASP security standards</p>
            <br>
            <p>Generated by <strong>QA Security Testing Portfolio</strong> | Professional Security Assessment Framework</p>
            <p>Report generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        </div>
    </div>
</body>
</html>
"""
    
    # Save HTML report
    html_filename = f"reports/security-test-demo-{test_time.strftime('%Y%m%d-%H%M%S')}.html"
    with open(html_filename, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    return json_filename, html_filename, summary

def main():
    print("🛡️  SECURITY TEST REPORT GENERATOR DEMO")
    print("=" * 60)
    print("🎯 Generating professional security assessment reports...")
    print()
    
    json_file, html_file, summary = generate_demo_report()
    
    print("✅ REPORT GENERATION COMPLETED")
    print("-" * 40)
    print(f"📄 JSON Report: {json_file}")
    print(f"🌐 HTML Report: {html_file}")
    print()
    
    print("📊 DEMO FINDINGS SUMMARY")
    print("-" * 30)
    print(f"🔍 Total Tests: 10")
    print(f"🚨 Vulnerabilities: {summary['VULNERABLE']}")
    print(f"✅ Secure: {summary['SECURE']}")
    print()
    print("🎯 Risk Distribution:")
    print(f"   🔴 Critical: {summary['Critical']} (SQL Injection, API Security)")
    print(f"   🟠 High: {summary['High']} (XSS, IDOR)")  
    print(f"   🟡 Medium: {summary['Medium']} (Security Headers)")
    print(f"   🟢 Low: {summary['Low']} (Information Disclosure)")
    print()
    
    print("🌟 KEY FEATURES DEMONSTRATED:")
    print("-" * 35)
    print("✅ Automated vulnerability detection")
    print("✅ Risk-based classification")
    print("✅ Professional HTML reports")
    print("✅ JSON output for integration")
    print("✅ Executive summary generation")
    print("✅ OWASP compliance checking")
    print()
    
    print("📁 Open the HTML report in your browser to see the full professional report!")
    print(f"   file://{os.path.abspath(html_file)}")
    print()
    print("🎉 Security testing portfolio capabilities successfully demonstrated!")

if __name__ == "__main__":
    main()
