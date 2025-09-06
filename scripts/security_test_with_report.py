#!/usr/bin/env python3
"""
Security Testing with Report Generation
======================================
Comprehensive security testing dengan automated report generation
"""

import requests
import json
import time
from datetime import datetime
import os

class SecurityTestReporter:
    def __init__(self):
        self.base_url = "http://localhost:8081"
        self.results = []
        self.session = requests.Session()
        self.test_time = datetime.now()
        
    def add_result(self, test_type, test_name, status, details, risk_level="Medium"):
        """Menambahkan hasil test ke report"""
        result = {
            "test_type": test_type,
            "test_name": test_name,
            "status": status,  # "VULNERABLE", "SECURE", "ERROR"
            "details": details,
            "risk_level": risk_level,  # "Critical", "High", "Medium", "Low", "Info"
            "timestamp": datetime.now().isoformat()
        }
        self.results.append(result)
        
        # Print hasil real-time
        status_emoji = "🚨" if status == "VULNERABLE" else "✅" if status == "SECURE" else "❌"
        print(f"{status_emoji} {test_name}: {status}")
        if details:
            print(f"   └─ {details}")
        print()
    
    def test_connectivity(self):
        """Test konektivitas dasar"""
        print("🔍 Testing Basic Connectivity")
        print("-" * 40)
        
        try:
            response = self.session.get(self.base_url, timeout=10)
            if response.status_code == 200:
                self.add_result(
                    "Connectivity", 
                    "Basic Connection Test", 
                    "SECURE",
                    f"Application accessible (Status: {response.status_code})",
                    "Info"
                )
                return True
            else:
                self.add_result(
                    "Connectivity", 
                    "Basic Connection Test", 
                    "ERROR",
                    f"Unexpected status code: {response.status_code}",
                    "Info"
                )
                return False
        except Exception as e:
            self.add_result(
                "Connectivity", 
                "Basic Connection Test", 
                "ERROR",
                f"Connection failed: {str(e)}",
                "Critical"
            )
            return False
    
    def test_sql_injection(self):
        """Test SQL Injection vulnerabilities"""
        print("💉 Testing SQL Injection")
        print("-" * 30)
        
        # Test 1: Login bypass
        sql_payloads = [
            {"username": "admin' --", "password": "anything", "desc": "Comment-based bypass"},
            {"username": "' OR '1'='1' --", "password": "anything", "desc": "Boolean-based bypass"},
            {"username": "admin' OR '1'='1", "password": "anything", "desc": "OR condition bypass"}
        ]
        
        login_vulnerable = False
        for payload in sql_payloads:
            try:
                response = self.session.post(f"{self.base_url}/login", data=payload, timeout=10)
                
                if "Welcome" in response.text or "dashboard" in response.text.lower():
                    self.add_result(
                        "SQL Injection",
                        f"Login Bypass - {payload['desc']}",
                        "VULNERABLE",
                        f"Successful login with payload: {payload['username']}",
                        "Critical"
                    )
                    login_vulnerable = True
                elif "error" in response.text.lower() or "exception" in response.text.lower():
                    self.add_result(
                        "SQL Injection",
                        f"Login Error Disclosure - {payload['desc']}",
                        "VULNERABLE",
                        "Database error messages exposed",
                        "High"
                    )
                else:
                    self.add_result(
                        "SQL Injection",
                        f"Login Protection - {payload['desc']}",
                        "SECURE",
                        "Login properly protected against SQL injection",
                        "Info"
                    )
            except Exception as e:
                self.add_result(
                    "SQL Injection",
                    f"Login Test Error - {payload['desc']}",
                    "ERROR",
                    f"Test failed: {str(e)}",
                    "Medium"
                )
        
        # Test 2: Search function
        search_payloads = [
            "electronics' UNION SELECT username,password,1,1 FROM users --",
            "books'; DROP TABLE products; --",
            "' OR '1'='1' --"
        ]
        
        for i, payload in enumerate(search_payloads, 1):
            try:
                response = self.session.get(f"{self.base_url}/search", 
                                          params={"category": payload}, timeout=10)
                
                if "username" in response.text.lower() or "password" in response.text.lower():
                    self.add_result(
                        "SQL Injection",
                        f"Search Data Exposure (Payload {i})",
                        "VULNERABLE",
                        "Sensitive data exposed via UNION injection",
                        "Critical"
                    )
                elif "error" in response.text.lower():
                    self.add_result(
                        "SQL Injection",
                        f"Search Error Disclosure (Payload {i})",
                        "VULNERABLE",
                        "Database error messages exposed",
                        "High"
                    )
                else:
                    self.add_result(
                        "SQL Injection",
                        f"Search Protection (Payload {i})",
                        "SECURE",
                        "Search function protected against SQL injection",
                        "Info"
                    )
            except Exception as e:
                self.add_result(
                    "SQL Injection",
                    f"Search Test Error (Payload {i})",
                    "ERROR",
                    f"Test failed: {str(e)}",
                    "Medium"
                )
    
    def test_xss(self):
        """Test Cross-Site Scripting vulnerabilities"""
        print("🧨 Testing Cross-Site Scripting (XSS)")
        print("-" * 40)
        
        xss_payloads = [
            ("<script>alert('XSS')</script>", "Script injection"),
            ("<img src=x onerror=alert('XSS')>", "Image event handler"),
            ("javascript:alert('XSS')", "JavaScript protocol"),
            ("<svg onload=alert('XSS')>", "SVG event handler")
        ]
        
        for payload, desc in xss_payloads:
            try:
                response = self.session.get(f"{self.base_url}/search", 
                                          params={"category": payload}, timeout=10)
                
                if payload in response.text:
                    self.add_result(
                        "Cross-Site Scripting",
                        f"Reflected XSS - {desc}",
                        "VULNERABLE",
                        f"Payload reflected: {payload}",
                        "High"
                    )
                else:
                    self.add_result(
                        "Cross-Site Scripting",
                        f"XSS Protection - {desc}",
                        "SECURE",
                        "XSS payload properly filtered/escaped",
                        "Info"
                    )
            except Exception as e:
                self.add_result(
                    "Cross-Site Scripting",
                    f"XSS Test Error - {desc}",
                    "ERROR",
                    f"Test failed: {str(e)}",
                    "Medium"
                )
    
    def test_idor(self):
        """Test Insecure Direct Object Reference"""
        print("🔓 Testing Insecure Direct Object Reference (IDOR)")
        print("-" * 50)
        
        usernames_to_test = ["admin", "user1", "test", "john", "alice"]
        
        for username in usernames_to_test:
            try:
                response = self.session.get(f"{self.base_url}/profile/{username}", timeout=10)
                
                if response.status_code == 200 and "Profile:" in response.text:
                    self.add_result(
                        "IDOR",
                        f"Unauthorized Profile Access - {username}",
                        "VULNERABLE",
                        f"Profile accessible without proper authorization",
                        "High"
                    )
                elif "login" in response.text.lower() or response.status_code == 401:
                    self.add_result(
                        "IDOR",
                        f"Profile Protection - {username}",
                        "SECURE",
                        "Profile properly protected with authentication",
                        "Info"
                    )
                elif response.status_code == 404:
                    self.add_result(
                        "IDOR",
                        f"Profile Not Found - {username}",
                        "SECURE",
                        "Profile not found (expected behavior)",
                        "Info"
                    )
                else:
                    self.add_result(
                        "IDOR",
                        f"Profile Access Unknown - {username}",
                        "ERROR",
                        f"Unexpected response: {response.status_code}",
                        "Medium"
                    )
            except Exception as e:
                self.add_result(
                    "IDOR",
                    f"Profile Test Error - {username}",
                    "ERROR",
                    f"Test failed: {str(e)}",
                    "Medium"
                )
    
    def test_api_security(self):
        """Test API Security"""
        print("🔌 Testing API Security")
        print("-" * 25)
        
        api_endpoints = [
            ("/api/users/1", "User API endpoint"),
            ("/api/users/2", "User API endpoint 2"),
            ("/api/admin/users", "Admin API endpoint")
        ]
        
        for endpoint, desc in api_endpoints:
            try:
                response = self.session.get(f"{self.base_url}{endpoint}", timeout=10)
                
                if response.status_code == 200:
                    try:
                        data = response.json()
                        if 'username' in str(data) or 'password' in str(data):
                            self.add_result(
                                "API Security",
                                f"Unauthorized API Access - {desc}",
                                "VULNERABLE",
                                f"Sensitive data exposed via {endpoint}",
                                "Critical"
                            )
                        else:
                            self.add_result(
                                "API Security",
                                f"API Data Access - {desc}",
                                "VULNERABLE",
                                f"API accessible without authentication: {endpoint}",
                                "High"
                            )
                    except:
                        self.add_result(
                            "API Security",
                            f"API Access - {desc}",
                            "VULNERABLE",
                            f"API accessible without authentication: {endpoint}",
                            "High"
                        )
                elif response.status_code in [401, 403]:
                    self.add_result(
                        "API Security",
                        f"API Protection - {desc}",
                        "SECURE",
                        f"API properly protected with authentication",
                        "Info"
                    )
                else:
                    self.add_result(
                        "API Security",
                        f"API Status - {desc}",
                        "ERROR",
                        f"Unexpected status: {response.status_code}",
                        "Medium"
                    )
            except Exception as e:
                self.add_result(
                    "API Security",
                    f"API Test Error - {desc}",
                    "ERROR",
                    f"Test failed: {str(e)}",
                    "Medium"
                )
    
    def test_security_headers(self):
        """Test Security Headers"""
        print("🔒 Testing Security Headers")
        print("-" * 30)
        
        try:
            response = self.session.get(self.base_url, timeout=10)
            
            security_headers = {
                'X-Content-Type-Options': 'Prevents MIME type sniffing',
                'X-Frame-Options': 'Prevents clickjacking attacks',
                'X-XSS-Protection': 'Browser XSS protection',
                'Strict-Transport-Security': 'Enforces HTTPS',
                'Content-Security-Policy': 'Controls resource loading'
            }
            
            for header, purpose in security_headers.items():
                if header in response.headers:
                    self.add_result(
                        "Security Headers",
                        f"{header} Present",
                        "SECURE",
                        f"Header implemented: {response.headers[header]}",
                        "Low"
                    )
                else:
                    self.add_result(
                        "Security Headers",
                        f"{header} Missing",
                        "VULNERABLE",
                        f"Missing security header: {purpose}",
                        "Medium"
                    )
            
            # Check for information disclosure headers
            disclosure_headers = ['Server', 'X-Powered-By', 'Via']
            for header in disclosure_headers:
                if header in response.headers:
                    self.add_result(
                        "Information Disclosure",
                        f"{header} Header",
                        "VULNERABLE",
                        f"Information disclosure: {response.headers[header]}",
                        "Low"
                    )
        except Exception as e:
            self.add_result(
                "Security Headers",
                "Header Analysis Error",
                "ERROR",
                f"Failed to analyze headers: {str(e)}",
                "Medium"
            )
    
    def generate_json_report(self):
        """Generate JSON report"""
        summary = self.get_summary()
        
        report = {
            "scan_info": {
                "target": self.base_url,
                "scan_time": self.test_time.isoformat(),
                "duration": str(datetime.now() - self.test_time),
                "total_tests": len(self.results)
            },
            "summary": summary,
            "detailed_results": self.results
        }
        
        filename = f"reports/security-test-report-{self.test_time.strftime('%Y%m%d-%H%M%S')}.json"
        os.makedirs('reports', exist_ok=True)
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(report, f, indent=2, ensure_ascii=False)
        
        return filename
    
    def generate_html_report(self):
        """Generate HTML report"""
        summary = self.get_summary()
        
        html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Security Test Report</title>
    <style>
        body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 0; padding: 20px; background-color: #f5f5f5; }}
        .container {{ max-width: 1200px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 0 20px rgba(0,0,0,0.1); }}
        .header {{ text-align: center; margin-bottom: 30px; padding-bottom: 20px; border-bottom: 2px solid #eee; }}
        .header h1 {{ color: #2c3e50; margin: 0; }}
        .header .subtitle {{ color: #7f8c8d; margin-top: 10px; }}
        .summary {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; margin-bottom: 30px; }}
        .summary-card {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 10px; text-align: center; }}
        .summary-card h3 {{ margin: 0; font-size: 2em; }}
        .summary-card p {{ margin: 5px 0 0 0; }}
        .risk-critical {{ background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%); }}
        .risk-high {{ background: linear-gradient(135deg, #ffa726 0%, #ff7043 100%); }}
        .risk-medium {{ background: linear-gradient(135deg, #ffeb3b 0%, #ffc107 100%); color: #333; }}
        .risk-low {{ background: linear-gradient(135deg, #4caf50 0%, #8bc34a 100%); }}
        .results {{ margin-top: 30px; }}
        .test-category {{ margin-bottom: 30px; }}
        .test-category h2 {{ color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px; }}
        .test-item {{ background: white; border: 1px solid #ddd; border-radius: 5px; margin-bottom: 10px; padding: 15px; }}
        .test-item.vulnerable {{ border-left: 4px solid #e74c3c; }}
        .test-item.secure {{ border-left: 4px solid #27ae60; }}
        .test-item.error {{ border-left: 4px solid #f39c12; }}
        .test-name {{ font-weight: bold; color: #2c3e50; }}
        .test-status {{ display: inline-block; padding: 4px 8px; border-radius: 4px; font-size: 0.8em; font-weight: bold; margin-left: 10px; }}
        .status-vulnerable {{ background: #e74c3c; color: white; }}
        .status-secure {{ background: #27ae60; color: white; }}
        .status-error {{ background: #f39c12; color: white; }}
        .test-details {{ color: #7f8c8d; margin-top: 10px; }}
        .risk-badge {{ display: inline-block; padding: 2px 6px; border-radius: 3px; font-size: 0.7em; font-weight: bold; margin-left: 10px; }}
        .footer {{ text-align: center; margin-top: 40px; padding-top: 20px; border-top: 2px solid #eee; color: #7f8c8d; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🛡️ Security Test Report</h1>
            <div class="subtitle">
                Target: {self.base_url}<br>
                Scan Time: {self.test_time.strftime('%Y-%m-%d %H:%M:%S')}<br>
                Duration: {str(datetime.now() - self.test_time)}
            </div>
        </div>
        
        <div class="summary">
            <div class="summary-card">
                <h3>{len(self.results)}</h3>
                <p>Total Tests</p>
            </div>
            <div class="summary-card risk-critical">
                <h3>{summary['Critical']}</h3>
                <p>Critical Issues</p>
            </div>
            <div class="summary-card risk-high">
                <h3>{summary['High']}</h3>
                <p>High Risk Issues</p>
            </div>
            <div class="summary-card risk-medium">
                <h3>{summary['Medium']}</h3>
                <p>Medium Risk Issues</p>
            </div>
            <div class="summary-card risk-low">
                <h3>{summary['Low']}</h3>
                <p>Low Risk Issues</p>
            </div>
        </div>
        
        <div class="results">
"""

        # Group results by test type
        grouped_results = {}
        for result in self.results:
            test_type = result['test_type']
            if test_type not in grouped_results:
                grouped_results[test_type] = []
            grouped_results[test_type].append(result)
        
        # Generate HTML for each test category
        for test_type, tests in grouped_results.items():
            html_content += f"""
            <div class="test-category">
                <h2>{test_type} Tests</h2>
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
            <p>Generated by Security Testing Portfolio | QA Professional Security Testing Framework</p>
            <p>Report generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        </div>
    </div>
</body>
</html>
"""
        
        filename = f"reports/security-test-report-{self.test_time.strftime('%Y%m%d-%H%M%S')}.html"
        os.makedirs('reports', exist_ok=True)
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        return filename
    
    def get_summary(self):
        """Get test results summary"""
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
        
        for result in self.results:
            summary[result['risk_level']] += 1
            summary[result['status']] += 1
        
        return summary
    
    def run_all_tests(self):
        """Menjalankan semua security tests"""
        print("🛡️  COMPREHENSIVE SECURITY TESTING")
        print("=" * 60)
        print(f"🎯 Target: {self.base_url}")
        print(f"⏰ Started at: {self.test_time.strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)
        print()
        
        # Test connectivity first
        if not self.test_connectivity():
            print("❌ Cannot proceed - target application not accessible")
            return False
        
        # Run all security tests
        self.test_sql_injection()
        self.test_xss()
        self.test_idor()
        self.test_api_security()
        self.test_security_headers()
        
        # Generate reports
        print("📋 GENERATING REPORTS")
        print("-" * 25)
        
        json_file = self.generate_json_report()
        html_file = self.generate_html_report()
        
        print(f"✅ JSON Report: {json_file}")
        print(f"✅ HTML Report: {html_file}")
        print()
        
        # Print summary
        summary = self.get_summary()
        print("📊 TEST SUMMARY")
        print("-" * 20)
        print(f"🔍 Total Tests: {len(self.results)}")
        print(f"🚨 Vulnerabilities Found: {summary['VULNERABLE']}")
        print(f"✅ Secure Components: {summary['SECURE']}")
        print(f"❌ Test Errors: {summary['ERROR']}")
        print()
        print("🎯 Risk Distribution:")
        print(f"   🔴 Critical: {summary['Critical']}")
        print(f"   🟠 High: {summary['High']}")
        print(f"   🟡 Medium: {summary['Medium']}")
        print(f"   🟢 Low: {summary['Low']}")
        print(f"   ℹ️  Info: {summary['Info']}")
        print()
        print("🎉 Security testing completed successfully!")
        print("📁 Check the reports/ directory for detailed findings")
        
        return True

def main():
    tester = SecurityTestReporter()
    tester.run_all_tests()

if __name__ == "__main__":
    main()
