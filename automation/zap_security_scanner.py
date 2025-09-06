"""
OWASP ZAP Automated Security Testing
====================================

Script ini menggunakan OWASP ZAP untuk melakukan automated security testing
terhadap web applications. Script mencakup spider, passive scan, dan active scan.

Requirements:
- OWASP ZAP installed dan running di port 8080
- Python zaproxy library: pip install python-owasp-zap-v2.4
"""

import time
import json
from zapv2 import ZAPv2
from datetime import datetime
import argparse
import sys

class ZAPSecurityTester:
    def __init__(self, zap_proxy='http://127.0.0.1:8080'):
        """Initialize ZAP connection"""
        self.zap = ZAPv2(proxies={
            'http': zap_proxy,
            'https': zap_proxy
        })
        
    def start_zap_session(self, session_name):
        """Start new ZAP session"""
        try:
            self.zap.core.new_session(session_name)
            print(f"✓ Started new ZAP session: {session_name}")
            return True
        except Exception as e:
            print(f"✗ Failed to start ZAP session: {e}")
            return False
    
    def spider_target(self, target_url, max_depth=5):
        """Spider the target URL to discover pages"""
        print(f"🕷️ Starting spider scan on: {target_url}")
        
        try:
            # Start spider
            spider_id = self.zap.spider.scan(target_url, maxchildren=max_depth)
            
            # Wait for spider to complete
            while int(self.zap.spider.status(spider_id)) < 100:
                print(f"Spider progress: {self.zap.spider.status(spider_id)}%")
                time.sleep(2)
            
            print("✓ Spider scan completed")
            
            # Get spider results
            spider_results = self.zap.spider.results(spider_id)
            print(f"📄 Found {len(spider_results)} URLs")
            
            return spider_results
            
        except Exception as e:
            print(f"✗ Spider scan failed: {e}")
            return []
    
    def passive_scan_wait(self):
        """Wait for passive scan to complete"""
        print("🔍 Running passive security scan...")
        
        # Wait for passive scan to finish
        while int(self.zap.pscan.records_to_scan) > 0:
            print(f"Passive scan queue: {self.zap.pscan.records_to_scan} records remaining")
            time.sleep(2)
        
        print("✓ Passive scan completed")
    
    def active_scan(self, target_url):
        """Perform active security scan"""
        print(f"🔬 Starting active security scan on: {target_url}")
        
        try:
            # Configure scan policy
            self.configure_scan_policy()
            
            # Start active scan
            scan_id = self.zap.ascan.scan(target_url)
            
            # Wait for active scan to complete
            while int(self.zap.ascan.status(scan_id)) < 100:
                print(f"Active scan progress: {self.zap.ascan.status(scan_id)}%")
                time.sleep(5)
            
            print("✓ Active scan completed")
            return scan_id
            
        except Exception as e:
            print(f"✗ Active scan failed: {e}")
            return None
    
    def configure_scan_policy(self):
        """Configure ZAP scan policy untuk comprehensive testing"""
        print("⚙️ Configuring scan policy...")
        
        # Enable key security scanners
        scanners_to_enable = [
            '40018',  # SQL Injection - MySQL
            '40019',  # SQL Injection - Hypersonic SQL
            '40020',  # SQL Injection - Oracle
            '40021',  # SQL Injection - PostgreSQL
            '40022',  # SQL Injection - Generic
            '40012',  # Cross Site Scripting (Reflected)
            '40014',  # Cross Site Scripting (Persistent) - Prime
            '40016',  # Cross Site Scripting (Persistent) - Spider
            '40017',  # Cross Site Scripting (Persistent) - Prime
            '90019',  # Code Injection
            '90020',  # Command Injection
            '10095',  # Backup File Disclosure
            '10098',  # Cross-Domain Misconfiguration
            '10109',  # Insufficient Transport Layer Protection
            '10055',  # CSP Scanner
        ]
        
        for scanner_id in scanners_to_enable:
            try:
                self.zap.ascan.enable_scanners(scanner_id)
                print(f"  ✓ Enabled scanner: {scanner_id}")
            except:
                print(f"  ✗ Failed to enable scanner: {scanner_id}")
    
    def generate_report(self, output_file='security_report'):
        """Generate comprehensive security report"""
        print("📊 Generating security report...")
        
        try:
            # Get alerts
            alerts = self.zap.core.alerts()
            
            # Generate HTML report
            html_report = self.zap.core.htmlreport()
            with open(f"{output_file}.html", 'w', encoding='utf-8') as f:
                f.write(html_report)
            
            # Generate JSON report for further processing
            json_report = {
                'scan_date': datetime.now().isoformat(),
                'total_alerts': len(alerts),
                'alerts_by_risk': self.categorize_alerts_by_risk(alerts),
                'detailed_alerts': alerts
            }
            
            with open(f"{output_file}.json", 'w', encoding='utf-8') as f:
                json.dump(json_report, f, indent=2, ensure_ascii=False)
            
            print(f"✓ Reports generated: {output_file}.html, {output_file}.json")
            return json_report
            
        except Exception as e:
            print(f"✗ Report generation failed: {e}")
            return None
    
    def categorize_alerts_by_risk(self, alerts):
        """Categorize alerts by risk level"""
        risk_categories = {'High': 0, 'Medium': 0, 'Low': 0, 'Informational': 0}
        
        for alert in alerts:
            risk_level = alert.get('risk', 'Informational')
            if risk_level in risk_categories:
                risk_categories[risk_level] += 1
        
        return risk_categories
    
    def print_summary(self, report_data):
        """Print scan summary"""
        if not report_data:
            return
        
        print("\n" + "="*50)
        print("SECURITY SCAN SUMMARY")
        print("="*50)
        print(f"Scan Date: {report_data['scan_date']}")
        print(f"Total Alerts: {report_data['total_alerts']}")
        print("\nAlerts by Risk Level:")
        
        for risk_level, count in report_data['alerts_by_risk'].items():
            print(f"  {risk_level}: {count}")
        
        if report_data['total_alerts'] > 0:
            print("\nTop Vulnerabilities Found:")
            for alert in report_data['detailed_alerts'][:5]:  # Show top 5
                print(f"  • {alert['name']} ({alert['risk']} Risk)")
        
        print("="*50)

def main():
    parser = argparse.ArgumentParser(description='OWASP ZAP Automated Security Testing')
    parser.add_argument('target_url', help='Target URL to scan')
    parser.add_argument('--output', '-o', default='zap_security_report', 
                       help='Output file prefix for reports')
    parser.add_argument('--max-depth', '-d', type=int, default=5,
                       help='Maximum spider depth')
    parser.add_argument('--session-name', '-s', default='security_test_session',
                       help='ZAP session name')
    
    args = parser.parse_args()
    
    # Validate URL
    if not args.target_url.startswith(('http://', 'https://')):
        print("✗ Error: Target URL must start with http:// or https://")
        sys.exit(1)
    
    print("🛡️ OWASP ZAP Security Testing Started")
    print(f"Target: {args.target_url}")
    print("-" * 50)
    
    # Initialize ZAP tester
    zap_tester = ZAPSecurityTester()
    
    try:
        # Start ZAP session
        if not zap_tester.start_zap_session(args.session_name):
            sys.exit(1)
        
        # Spider the target
        spider_results = zap_tester.spider_target(args.target_url, args.max_depth)
        
        # Wait for passive scan
        zap_tester.passive_scan_wait()
        
        # Perform active scan
        scan_id = zap_tester.active_scan(args.target_url)
        
        # Generate report
        report_data = zap_tester.generate_report(args.output)
        
        # Print summary
        zap_tester.print_summary(report_data)
        
        print("\n✓ Security testing completed successfully!")
        
    except KeyboardInterrupt:
        print("\n⚠️ Scan interrupted by user")
    except Exception as e:
        print(f"\n✗ Security testing failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
