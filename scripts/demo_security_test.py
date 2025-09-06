#!/usr/bin/env python3
"""
Simple Security Test Demo
=========================
Test vulnerabilities pada aplikasi web lokal dengan curl
"""

import subprocess
import time
import sys

def run_curl_test(description, url, method="GET", data=None, expected=""):
    """Menjalankan test dengan curl"""
    print(f"\n🔍 {description}")
    print("-" * 50)
    
    if method == "GET":
        cmd = ["curl", "-s", "-w", "Status: %{http_code}", url]
    else:
        cmd = ["curl", "-s", "-w", "Status: %{http_code}", "-X", method, url]
        if data:
            cmd.extend(["-d", data])
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        output = result.stdout
        
        print(f"Command: {' '.join(cmd)}")
        if expected and expected.lower() in output.lower():
            print(f"✅ SUCCESS: Found expected content: '{expected}'")
        elif "error" in output.lower() or "exception" in output.lower():
            print(f"⚠️  VULNERABILITY: Error/Exception detected")
        else:
            print(f"📋 Response received")
        
        # Show status and first 200 chars of response
        if "Status:" in output:
            status_part = output.split("Status:")[-1].strip()
            content_part = output.replace(f"Status: {status_part}", "").strip()
            print(f"HTTP Status: {status_part}")
            if content_part and len(content_part) > 10:
                print(f"Response: {content_part[:200]}...")
        
        return True
        
    except subprocess.TimeoutExpired:
        print("❌ TIMEOUT: Request timed out")
        return False
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        return False

def main():
    print("🛡️  SECURITY TESTING DEMONSTRATION")
    print("═" * 60)
    
    base_url = "http://localhost:8080"
    
    # Test 1: Basic connectivity
    print(f"\n🎯 Target: {base_url}")
    if not run_curl_test("Basic Connectivity Test", base_url):
        print("\n❌ Cannot connect to application!")
        print("Please ensure the vulnerable app is running:")
        print("python sample-apps/vulnerable-web-app.py")
        sys.exit(1)
    
    # Test 2: SQL Injection di login
    print("\n💉 SQL INJECTION TESTS")
    print("=" * 30)
    
    # Test dengan berbagai SQL injection payloads
    sqli_tests = [
        ("Admin Login Bypass", f"{base_url}/login", "POST", "username=admin'--&password=anything"),
        ("Union-based SQLi", f"{base_url}/search?category=electronics' UNION SELECT 1,2,3--", "GET", None),
        ("Error-based SQLi", f"{base_url}/search?category='; DROP TABLE users; --", "GET", None),
    ]
    
    for desc, url, method, data in sqli_tests:
        run_curl_test(desc, url, method, data)
    
    # Test 3: XSS Testing
    print("\n🧨 CROSS-SITE SCRIPTING (XSS) TESTS")
    print("=" * 40)
    
    xss_tests = [
        ("Reflected XSS", f"{base_url}/search?category=<script>alert('XSS')</script>", "GET", None),
        ("HTML Injection", f"{base_url}/search?category=<h1>INJECTED</h1>", "GET", None),
    ]
    
    for desc, url, method, data in xss_tests:
        run_curl_test(desc, url, method, data)
    
    # Test 4: IDOR Testing
    print("\n🔓 INSECURE DIRECT OBJECT REFERENCE (IDOR)")
    print("=" * 50)
    
    idor_tests = [
        ("Access Admin Profile", f"{base_url}/profile/admin", "GET", None),
        ("Access User1 Profile", f"{base_url}/profile/user1", "GET", None),
    ]
    
    for desc, url, method, data in idor_tests:
        run_curl_test(desc, url, method, data)
    
    # Test 5: API Security
    print("\n🔌 API SECURITY TESTS")
    print("=" * 25)
    
    api_tests = [
        ("API Users Endpoint", f"{base_url}/api/users/1", "GET", None),
        ("Admin API Endpoint", f"{base_url}/api/admin/users", "GET", None),
    ]
    
    for desc, url, method, data in api_tests:
        run_curl_test(desc, url, method, data)
    
    # Test 6: Security Headers
    print("\n🔒 SECURITY HEADERS ANALYSIS")
    print("=" * 35)
    
    print("Checking security headers...")
    try:
        cmd = ["curl", "-s", "-I", base_url]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        headers = result.stdout
        
        security_headers = [
            "X-Content-Type-Options",
            "X-Frame-Options", 
            "X-XSS-Protection",
            "Strict-Transport-Security",
            "Content-Security-Policy"
        ]
        
        print("Security Headers Status:")
        for header in security_headers:
            if header.lower() in headers.lower():
                print(f"✅ {header}: Present")
            else:
                print(f"❌ {header}: Missing")
        
        # Check for information disclosure
        if "Server:" in headers:
            server_line = [line for line in headers.split('\n') if 'Server:' in line]
            if server_line:
                print(f"⚠️  Server Header: {server_line[0].strip()} (Information Disclosure)")
        
    except Exception as e:
        print(f"❌ Error checking headers: {str(e)}")
    
    # Summary
    print("\n📋 SECURITY TEST SUMMARY")
    print("=" * 40)
    print("💉 SQL Injection: TESTED (login & search)")
    print("🧨 Cross-Site Scripting: TESTED (reflected)")
    print("🔓 IDOR: TESTED (profile access)")
    print("🔌 API Security: TESTED (unauthorized access)")
    print("🔒 Security Headers: ANALYZED")
    print()
    print("⚠️  This demonstrates comprehensive security testing capabilities!")
    print("🎯 Perfect for QA security testing portfolio!")
    print()
    print("📚 Next steps:")
    print("   - Integrate with OWASP ZAP for automated scanning")
    print("   - Add Burp Suite integration for advanced testing")
    print("   - Generate detailed vulnerability reports")
    print("   - Implement regression testing framework")

if __name__ == "__main__":
    main()
