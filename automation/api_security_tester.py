"""
API Security Testing Framework
==============================

This script performs comprehensive security testing for REST APIs
using requests library and various security test patterns.

Features:
- Authentication/Authorization testing
- Input validation testing
- SQL Injection detection
- XSS testing
- Rate limiting testing
- Security headers validation
"""

import requests
import json
import time
import random
import string
from urllib.parse import urljoin, urlparse
import argparse
import sys
from datetime import datetime

class APISecurityTester:
    def __init__(self, base_url, auth_token=None):
        """Initialize API Security Tester"""
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        self.vulnerabilities = []
        
        # Set authentication if provided
        if auth_token:
            self.session.headers.update({'Authorization': f'Bearer {auth_token}'})
    
    def log_vulnerability(self, endpoint, vulnerability_type, description, severity="Medium"):
        """Log discovered vulnerability"""
        vuln = {
            'timestamp': datetime.now().isoformat(),
            'endpoint': endpoint,
            'type': vulnerability_type,
            'description': description,
            'severity': severity
        }
        self.vulnerabilities.append(vuln)
        print(f"🚨 {severity} - {vulnerability_type}: {endpoint}")
        print(f"   Description: {description}")
    
    def test_sql_injection(self, endpoint, method='GET', params=None, data=None):
        """Test for SQL injection vulnerabilities"""
        print(f"🔍 Testing SQL Injection: {endpoint}")
        
        sql_payloads = [
            "' OR '1'='1",
            "' OR 1=1--",
            "'; DROP TABLE users;--",
            "' UNION SELECT null,null,null--",
            "admin'--",
            "admin' #",
            "' OR 'a'='a",
            "1' OR '1'='1' --",
            "' OR 1=1 LIMIT 1 --"
        ]
        
        for payload in sql_payloads:
            try:
                # Test in URL parameters
                if params and method == 'GET':
                    test_params = params.copy()
                    for key in test_params:
                        original_value = test_params[key]
                        test_params[key] = payload
                        
                        response = self.session.get(f"{self.base_url}{endpoint}", params=test_params)
                        
                        # Check for SQL error indicators
                        if self.check_sql_error_indicators(response):
                            self.log_vulnerability(
                                endpoint, 
                                "SQL Injection", 
                                f"SQL injection detected in parameter '{key}' with payload: {payload}",
                                "Critical"
                            )
                        
                        test_params[key] = original_value
                
                # Test in POST data
                if data and method == 'POST':
                    test_data = data.copy()
                    for key in test_data:
                        original_value = test_data[key]
                        test_data[key] = payload
                        
                        response = self.session.post(f"{self.base_url}{endpoint}", json=test_data)
                        
                        if self.check_sql_error_indicators(response):
                            self.log_vulnerability(
                                endpoint,
                                "SQL Injection",
                                f"SQL injection detected in data field '{key}' with payload: {payload}",
                                "Critical"
                            )
                        
                        test_data[key] = original_value
                        
            except Exception as e:
                print(f"Error testing SQL injection: {e}")
    
    def check_sql_error_indicators(self, response):
        """Check response for SQL error indicators"""
        error_indicators = [
            "sql syntax",
            "mysql_fetch",
            "ORA-",
            "Microsoft OLE DB Provider",
            "Unclosed quotation mark",
            "ODBC SQL Server Driver",
            "PostgreSQL query failed",
            "Warning: mysql_",
            "valid MySQL result",
            "MySqlClient.",
            "com.mysql.jdbc",
            "Zend_Db_",
            "Pdo_MySQL",
            "DisconnectedContext"
        ]
        
        response_text = response.text.lower()
        return any(indicator.lower() in response_text for indicator in error_indicators)
    
    def test_xss(self, endpoint, method='GET', params=None, data=None):
        """Test for Cross-Site Scripting vulnerabilities"""
        print(f"🔍 Testing XSS: {endpoint}")
        
        xss_payloads = [
            "<script>alert('XSS')</script>",
            "<img src=x onerror=alert('XSS')>",
            "';alert('XSS');//",
            "<svg onload=alert('XSS')>",
            "javascript:alert('XSS')",
            "<iframe src=\"javascript:alert('XSS')\"></iframe>",
            "<body onload=alert('XSS')>",
            "'\"><script>alert('XSS')</script>"
        ]
        
        for payload in xss_payloads:
            try:
                if method == 'GET' and params:
                    test_params = params.copy()
                    for key in test_params:
                        original_value = test_params[key]
                        test_params[key] = payload
                        
                        response = self.session.get(f"{self.base_url}{endpoint}", params=test_params)
                        
                        # Check if payload is reflected in response
                        if payload in response.text and "text/html" in response.headers.get('content-type', ''):
                            self.log_vulnerability(
                                endpoint,
                                "Cross-Site Scripting (XSS)",
                                f"XSS vulnerability detected in parameter '{key}'",
                                "High"
                            )
                        
                        test_params[key] = original_value
                
                elif method == 'POST' and data:
                    test_data = data.copy()
                    for key in test_data:
                        original_value = test_data[key]
                        test_data[key] = payload
                        
                        response = self.session.post(f"{self.base_url}{endpoint}", json=test_data)
                        
                        if payload in response.text and "text/html" in response.headers.get('content-type', ''):
                            self.log_vulnerability(
                                endpoint,
                                "Cross-Site Scripting (XSS)",
                                f"XSS vulnerability detected in data field '{key}'",
                                "High"
                            )
                        
                        test_data[key] = original_value
                        
            except Exception as e:
                print(f"Error testing XSS: {e}")
    
    def test_authentication_bypass(self, endpoint):
        """Test for authentication bypass vulnerabilities"""
        print(f"🔍 Testing Authentication Bypass: {endpoint}")
        
        # Store original auth header
        original_auth = self.session.headers.get('Authorization')
        
        bypass_attempts = [
            None,  # No auth header
            'Bearer invalid_token',
            'Bearer ',
            'Basic YWRtaW46YWRtaW4=',  # admin:admin
            'Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.invalid'
        ]
        
        for auth_header in bypass_attempts:
            try:
                # Modify auth header
                if auth_header is None:
                    if 'Authorization' in self.session.headers:
                        del self.session.headers['Authorization']
                else:
                    self.session.headers['Authorization'] = auth_header
                
                response = self.session.get(f"{self.base_url}{endpoint}")
                
                # Check if request was successful (potential bypass)
                if response.status_code == 200:
                    self.log_vulnerability(
                        endpoint,
                        "Authentication Bypass",
                        f"Endpoint accessible with invalid/missing authentication: {auth_header}",
                        "Critical"
                    )
                
            except Exception as e:
                print(f"Error testing auth bypass: {e}")
            finally:
                # Restore original auth header
                if original_auth:
                    self.session.headers['Authorization'] = original_auth
                elif 'Authorization' in self.session.headers:
                    del self.session.headers['Authorization']
    
    def test_rate_limiting(self, endpoint, requests_count=20):
        """Test for rate limiting implementation"""
        print(f"🔍 Testing Rate Limiting: {endpoint}")
        
        success_count = 0
        start_time = time.time()
        
        for i in range(requests_count):
            try:
                response = self.session.get(f"{self.base_url}{endpoint}")
                if response.status_code == 200:
                    success_count += 1
                elif response.status_code == 429:  # Too Many Requests
                    print(f"✓ Rate limiting detected after {i+1} requests")
                    return
                
            except Exception as e:
                print(f"Error in rate limiting test: {e}")
        
        elapsed_time = time.time() - start_time
        
        if success_count >= requests_count * 0.8:  # 80% success rate
            self.log_vulnerability(
                endpoint,
                "Missing Rate Limiting",
                f"No rate limiting detected. {success_count}/{requests_count} requests succeeded in {elapsed_time:.2f} seconds",
                "Medium"
            )
    
    def test_security_headers(self, endpoint):
        """Test for security headers"""
        print(f"🔍 Testing Security Headers: {endpoint}")
        
        try:
            response = self.session.get(f"{self.base_url}{endpoint}")
            headers = response.headers
            
            security_headers = {
                'X-Content-Type-Options': 'nosniff',
                'X-Frame-Options': ['DENY', 'SAMEORIGIN'],
                'X-XSS-Protection': '1; mode=block',
                'Strict-Transport-Security': 'max-age',
                'Content-Security-Policy': 'default-src',
                'Referrer-Policy': 'strict-origin'
            }
            
            for header, expected in security_headers.items():
                if header not in headers:
                    self.log_vulnerability(
                        endpoint,
                        "Missing Security Header",
                        f"Security header '{header}' is missing",
                        "Low"
                    )
                elif isinstance(expected, list):
                    if not any(exp in headers[header] for exp in expected):
                        self.log_vulnerability(
                            endpoint,
                            "Weak Security Header",
                            f"Security header '{header}' has weak value: {headers[header]}",
                            "Low"
                        )
                elif expected not in headers.get(header, ''):
                    self.log_vulnerability(
                        endpoint,
                        "Weak Security Header",
                        f"Security header '{header}' has weak value: {headers[header]}",
                        "Low"
                    )
        
        except Exception as e:
            print(f"Error testing security headers: {e}")
    
    def test_http_methods(self, endpoint):
        """Test for allowed HTTP methods"""
        print(f"🔍 Testing HTTP Methods: {endpoint}")
        
        methods = ['GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'HEAD', 'OPTIONS', 'TRACE']
        allowed_methods = []
        
        for method in methods:
            try:
                response = self.session.request(method, f"{self.base_url}{endpoint}")
                if response.status_code not in [405, 501]:  # Method Not Allowed, Not Implemented
                    allowed_methods.append(method)
            
            except Exception as e:
                print(f"Error testing {method}: {e}")
        
        # Check for potentially dangerous methods
        dangerous_methods = ['TRACE', 'DELETE']
        for method in dangerous_methods:
            if method in allowed_methods:
                self.log_vulnerability(
                    endpoint,
                    "Dangerous HTTP Method",
                    f"Potentially dangerous HTTP method '{method}' is allowed",
                    "Medium"
                )
    
    def run_comprehensive_test(self, endpoints_config):
        """Run comprehensive security test suite"""
        print("🛡️ Starting Comprehensive API Security Testing")
        print("-" * 50)
        
        for endpoint_config in endpoints_config:
            endpoint = endpoint_config['path']
            method = endpoint_config.get('method', 'GET')
            params = endpoint_config.get('params', {})
            data = endpoint_config.get('data', {})
            
            print(f"\n🎯 Testing endpoint: {method} {endpoint}")
            
            # Run all security tests
            self.test_sql_injection(endpoint, method, params, data)
            self.test_xss(endpoint, method, params, data)
            self.test_authentication_bypass(endpoint)
            self.test_rate_limiting(endpoint)
            self.test_security_headers(endpoint)
            self.test_http_methods(endpoint)
    
    def generate_report(self, output_file='api_security_report.json'):
        """Generate security testing report"""
        report = {
            'scan_date': datetime.now().isoformat(),
            'target_url': self.base_url,
            'total_vulnerabilities': len(self.vulnerabilities),
            'vulnerabilities_by_severity': self.count_by_severity(),
            'vulnerabilities': self.vulnerabilities
        }
        
        with open(output_file, 'w') as f:
            json.dump(report, f, indent=2)
        
        print(f"\n📊 Security report generated: {output_file}")
        return report
    
    def count_by_severity(self):
        """Count vulnerabilities by severity"""
        counts = {'Critical': 0, 'High': 0, 'Medium': 0, 'Low': 0}
        for vuln in self.vulnerabilities:
            severity = vuln.get('severity', 'Medium')
            if severity in counts:
                counts[severity] += 1
        return counts
    
    def print_summary(self):
        """Print testing summary"""
        print("\n" + "="*50)
        print("API SECURITY TESTING SUMMARY")
        print("="*50)
        print(f"Total Vulnerabilities Found: {len(self.vulnerabilities)}")
        
        if self.vulnerabilities:
            severity_counts = self.count_by_severity()
            for severity, count in severity_counts.items():
                if count > 0:
                    print(f"{severity} Risk: {count}")
        else:
            print("🎉 No vulnerabilities detected!")
        
        print("="*50)

def main():
    parser = argparse.ArgumentParser(description='API Security Testing Tool')
    parser.add_argument('base_url', help='Base URL of the API to test')
    parser.add_argument('--config', '-c', help='JSON configuration file with endpoints')
    parser.add_argument('--token', '-t', help='Authentication token')
    parser.add_argument('--output', '-o', default='api_security_report.json', help='Output report file')
    
    args = parser.parse_args()
    
    # Default endpoint configuration if no config file provided
    default_endpoints = [
        {'path': '/api/users', 'method': 'GET', 'params': {'id': '1'}},
        {'path': '/api/login', 'method': 'POST', 'data': {'username': 'test', 'password': 'test'}},
        {'path': '/api/profile', 'method': 'GET'},
    ]
    
    # Load configuration
    if args.config:
        try:
            with open(args.config, 'r') as f:
                endpoints_config = json.load(f)
        except Exception as e:
            print(f"Error loading config file: {e}")
            sys.exit(1)
    else:
        endpoints_config = default_endpoints
    
    # Initialize tester
    tester = APISecurityTester(args.base_url, args.token)
    
    try:
        # Run comprehensive test
        tester.run_comprehensive_test(endpoints_config)
        
        # Generate report
        tester.generate_report(args.output)
        
        # Print summary
        tester.print_summary()
        
    except KeyboardInterrupt:
        print("\n⚠️ Testing interrupted by user")
    except Exception as e:
        print(f"\n✗ Testing failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
