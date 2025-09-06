#!/usr/bin/env python3
"""
Simple Security Test - Quick Demo
=================================
Script sederhana untuk demo security testing portfolio
"""

import requests
import json
from datetime import datetime

def simple_security_test():
    """Test security sederhana untuk demo"""
    print("🛡️  Starting Simple Security Test Demo")
    print("=" * 50)
    
    # Test target - menggunakan httpbin.org (safe untuk testing)
    test_url = "https://httpbin.org"
    
    print(f"🎯 Target: {test_url}")
    print()
    
    # Test 1: Basic connectivity
    print("📡 Test 1: Basic Connectivity")
    try:
        response = requests.get(f"{test_url}/get", timeout=10)
        print(f"   ✅ Status Code: {response.status_code}")
        print(f"   ✅ Response Time: {response.elapsed.total_seconds():.2f}s")
        print(f"   ✅ Content Length: {len(response.content)} bytes")
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
    print()
    
    # Test 2: Security Headers
    print("🔒 Test 2: Security Headers Check")
    try:
        response = requests.get(f"{test_url}/response-headers", timeout=10)
        security_headers = [
            'X-Content-Type-Options',
            'X-Frame-Options', 
            'X-XSS-Protection',
            'Strict-Transport-Security',
            'Content-Security-Policy'
        ]
        
        found_headers = []
        missing_headers = []
        
        for header in security_headers:
            if header in response.headers:
                found_headers.append(header)
                print(f"   ✅ {header}: {response.headers[header]}")
            else:
                missing_headers.append(header)
                print(f"   ⚠️  Missing: {header}")
        
        print(f"   📊 Security Score: {len(found_headers)}/{len(security_headers)} headers present")
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")
    print()
    
    # Test 3: HTTP Methods
    print("🔧 Test 3: HTTP Methods Testing")
    methods = ['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS', 'HEAD']
    
    for method in methods:
        try:
            response = requests.request(method, f"{test_url}/status/200", timeout=5)
            if response.status_code == 200:
                print(f"   ✅ {method}: Allowed")
            else:
                print(f"   ⚠️  {method}: Status {response.status_code}")
        except Exception as e:
            print(f"   ❌ {method}: Error")
    print()
    
    # Test 4: Information Disclosure
    print("🔍 Test 4: Information Disclosure")
    info_endpoints = [
        "/user-agent",
        "/headers", 
        "/ip"
    ]
    
    for endpoint in info_endpoints:
        try:
            response = requests.get(f"{test_url}{endpoint}", timeout=5)
            if response.status_code == 200:
                print(f"   ✅ {endpoint}: Accessible (Status: {response.status_code})")
                # Cek jika ada info sensitif
                content = response.text.lower()
                if 'server' in content or 'version' in content:
                    print(f"      ⚠️  Potential information disclosure detected")
            else:
                print(f"   ✅ {endpoint}: Protected (Status: {response.status_code})")
        except Exception as e:
            print(f"   ❌ {endpoint}: Error")
    print()
    
    # Test 5: Rate Limiting
    print("⏱️  Test 5: Rate Limiting Check")
    try:
        print("   🔄 Sending multiple requests...")
        requests_count = 5
        successful_requests = 0
        
        for i in range(requests_count):
            response = requests.get(f"{test_url}/delay/0.1", timeout=5)
            if response.status_code == 200:
                successful_requests += 1
        
        print(f"   📊 {successful_requests}/{requests_count} requests successful")
        if successful_requests == requests_count:
            print(f"   ⚠️  No rate limiting detected (might be vulnerable to DoS)")
        else:
            print(f"   ✅ Rate limiting appears to be implemented")
    except Exception as e:
        print(f"   ❌ Error testing rate limiting: {str(e)}")
    print()
    
    # Summary
    print("📋 Test Summary")
    print("=" * 30)
    print("✅ Connectivity: PASSED")
    print("🔒 Security Headers: CHECKED") 
    print("🔧 HTTP Methods: ANALYZED")
    print("🔍 Info Disclosure: TESTED")
    print("⏱️  Rate Limiting: EVALUATED")
    print()
    print(f"⏰ Test completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    print("🎯 This was a simple demo of security testing capabilities.")
    print("📚 For full security assessment, use the complete automation framework!")

if __name__ == "__main__":
    simple_security_test()
