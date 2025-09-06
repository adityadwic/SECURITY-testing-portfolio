#!/usr/bin/env python3
"""
Security Testing Report Generator
================================

Script untuk generate comprehensive security testing reports
dari berbagai tool outputs dan manual testing results.
"""

import json
import os
import sys
import argparse
from datetime import datetime
from pathlib import Path
import yaml

class SecurityReportGenerator:
    def __init__(self, project_name="Security Testing Project"):
        self.project_name = project_name
        self.vulnerabilities = []
        self.scan_metadata = {
            'scan_date': datetime.now().isoformat(),
            'tools_used': [],
            'total_vulnerabilities': 0,
            'risk_summary': {'Critical': 0, 'High': 0, 'Medium': 0, 'Low': 0}
        }
    
    def load_zap_report(self, zap_json_file):
        """Load vulnerabilities from OWASP ZAP JSON report"""
        try:
            with open(zap_json_file, 'r', encoding='utf-8') as f:
                zap_data = json.load(f)
            
            self.scan_metadata['tools_used'].append('OWASP ZAP')
            
            if 'detailed_alerts' in zap_data:
                for alert in zap_data['detailed_alerts']:
                    vuln = {
                        'id': f"ZAP-{len(self.vulnerabilities) + 1:03d}",
                        'title': alert.get('name', 'Unknown Vulnerability'),
                        'description': alert.get('description', ''),
                        'risk_level': alert.get('risk', 'Medium'),
                        'confidence': alert.get('confidence', 'Medium'),
                        'url': alert.get('url', ''),
                        'param': alert.get('param', ''),
                        'evidence': alert.get('evidence', ''),
                        'solution': alert.get('solution', ''),
                        'reference': alert.get('reference', ''),
                        'cwe_id': alert.get('cweid', ''),
                        'source': 'OWASP ZAP'
                    }
                    self.vulnerabilities.append(vuln)
                    self.scan_metadata['risk_summary'][vuln['risk_level']] += 1
            
            print(f"✓ Loaded {len(zap_data.get('detailed_alerts', []))} vulnerabilities from ZAP report")
            
        except Exception as e:
            print(f"✗ Error loading ZAP report: {e}")
    
    def load_api_report(self, api_json_file):
        """Load vulnerabilities from API security testing report"""
        try:
            with open(api_json_file, 'r', encoding='utf-8') as f:
                api_data = json.load(f)
            
            self.scan_metadata['tools_used'].append('API Security Tester')
            
            if 'vulnerabilities' in api_data:
                for vuln_data in api_data['vulnerabilities']:
                    vuln = {
                        'id': f"API-{len(self.vulnerabilities) + 1:03d}",
                        'title': vuln_data.get('type', 'API Vulnerability'),
                        'description': vuln_data.get('description', ''),
                        'risk_level': vuln_data.get('severity', 'Medium'),
                        'endpoint': vuln_data.get('endpoint', ''),
                        'timestamp': vuln_data.get('timestamp', ''),
                        'source': 'API Security Tester'
                    }
                    self.vulnerabilities.append(vuln)
                    self.scan_metadata['risk_summary'][vuln['risk_level']] += 1
            
            print(f"✓ Loaded {len(api_data.get('vulnerabilities', []))} vulnerabilities from API report")
            
        except Exception as e:
            print(f"✗ Error loading API report: {e}")
    
    def load_manual_findings(self, manual_file):
        """Load manual testing findings from YAML file"""
        try:
            with open(manual_file, 'r', encoding='utf-8') as f:
                manual_data = yaml.safe_load(f)
            
            self.scan_metadata['tools_used'].append('Manual Testing')
            
            if 'vulnerabilities' in manual_data:
                for vuln_data in manual_data['vulnerabilities']:
                    vuln = {
                        'id': f"MAN-{len(self.vulnerabilities) + 1:03d}",
                        'title': vuln_data.get('title', 'Manual Finding'),
                        'description': vuln_data.get('description', ''),
                        'risk_level': vuln_data.get('risk_level', 'Medium'),
                        'test_case': vuln_data.get('test_case', ''),
                        'reproduction_steps': vuln_data.get('reproduction_steps', []),
                        'remediation': vuln_data.get('remediation', ''),
                        'source': 'Manual Testing'
                    }
                    self.vulnerabilities.append(vuln)
                    self.scan_metadata['risk_summary'][vuln['risk_level']] += 1
            
            print(f"✓ Loaded {len(manual_data.get('vulnerabilities', []))} manual findings")
            
        except Exception as e:
            print(f"✗ Error loading manual findings: {e}")
    
    def generate_executive_summary(self):
        """Generate executive summary section"""
        total_vulns = len(self.vulnerabilities)
        critical_high = self.scan_metadata['risk_summary']['Critical'] + self.scan_metadata['risk_summary']['High']
        
        risk_percentage = {
            risk: (count / total_vulns * 100) if total_vulns > 0 else 0
            for risk, count in self.scan_metadata['risk_summary'].items()
        }
        
        summary = f"""# Security Assessment Report

## 📋 Executive Summary

**Project**: {self.project_name}  
**Assessment Date**: {datetime.now().strftime('%B %d, %Y')}  
**Assessment Type**: Comprehensive Web Application Security Testing  
**Tools Used**: {', '.join(self.scan_metadata['tools_used'])}  

### Summary of Findings

| Risk Level | Count | Percentage |
|------------|-------|------------|
| Critical   | {self.scan_metadata['risk_summary']['Critical']}     | {risk_percentage['Critical']:.1f}%        |
| High       | {self.scan_metadata['risk_summary']['High']}     | {risk_percentage['High']:.1f}%        |
| Medium     | {self.scan_metadata['risk_summary']['Medium']}     | {risk_percentage['Medium']:.1f}%        |
| Low        | {self.scan_metadata['risk_summary']['Low']}     | {risk_percentage['Low']:.1f}%        |
| **Total**  | **{total_vulns}**| **100%**   |

### Key Security Concerns

{"🚨 **URGENT**: " + str(critical_high) + " Critical/High risk vulnerabilities require immediate attention." if critical_high > 0 else "✅ No critical or high-risk vulnerabilities identified."}

### Compliance Impact
- **OWASP Top 10 2021**: {len([v for v in self.vulnerabilities if any(owasp in v.get('title', '') + v.get('description', '') for owasp in ['injection', 'xss', 'authentication', 'authorization'])])} categories affected
- **Data Protection**: {"⚠️ Potential GDPR/privacy compliance issues identified" if any('data' in v.get('description', '').lower() for v in self.vulnerabilities) else "✅ No immediate data protection concerns"}

---
"""
        return summary
    
    def generate_vulnerability_details(self):
        """Generate detailed vulnerability findings"""
        if not self.vulnerabilities:
            return "\n## 🎉 No Vulnerabilities Found\n\nNo security vulnerabilities were identified during this assessment.\n"
        
        # Sort vulnerabilities by risk level
        risk_order = {'Critical': 0, 'High': 1, 'Medium': 2, 'Low': 3}
        sorted_vulns = sorted(self.vulnerabilities, key=lambda x: risk_order.get(x['risk_level'], 4))
        
        details = "\n## 🔍 Detailed Vulnerability Findings\n\n"
        
        current_risk = None
        for vuln in sorted_vulns:
            if vuln['risk_level'] != current_risk:
                current_risk = vuln['risk_level']
                emoji = {'Critical': '🚨', 'High': '⚠️', 'Medium': '🔸', 'Low': '📝'}.get(current_risk, '📝')
                details += f"### {emoji} {current_risk} Risk Vulnerabilities\n\n"
            
            details += f"#### {vuln['id']}: {vuln['title']}\n"
            details += f"**Risk Level**: {vuln['risk_level']}  \n"
            
            if vuln.get('url'):
                details += f"**Affected URL**: `{vuln['url']}`  \n"
            if vuln.get('endpoint'):
                details += f"**Affected Endpoint**: `{vuln['endpoint']}`  \n"
            if vuln.get('param'):
                details += f"**Parameter**: `{vuln['param']}`  \n"
            
            details += f"**Source**: {vuln['source']}  \n\n"
            
            details += "**Description**  \n"
            details += f"{vuln['description']}\n\n"
            
            if vuln.get('evidence'):
                details += "**Evidence**  \n"
                details += f"```\n{vuln['evidence']}\n```\n\n"
            
            if vuln.get('reproduction_steps'):
                details += "**Reproduction Steps**  \n"
                for i, step in enumerate(vuln['reproduction_steps'], 1):
                    details += f"{i}. {step}\n"
                details += "\n"
            
            if vuln.get('solution') or vuln.get('remediation'):
                details += "**Remediation**  \n"
                details += f"{vuln.get('solution') or vuln.get('remediation')}\n\n"
            
            if vuln.get('reference'):
                details += f"**References**: {vuln['reference']}\n\n"
            
            if vuln.get('cwe_id'):
                details += f"**CWE ID**: CWE-{vuln['cwe_id']}\n\n"
            
            details += "---\n\n"
        
        return details
    
    def generate_recommendations(self):
        """Generate security recommendations"""
        critical_high_count = self.scan_metadata['risk_summary']['Critical'] + self.scan_metadata['risk_summary']['High']
        
        recommendations = """## 📋 Security Recommendations

### Immediate Actions (0-30 days)
"""
        
        if critical_high_count > 0:
            recommendations += f"""
1. **Address Critical/High Risk Vulnerabilities** ({critical_high_count} issues)
   - Prioritize critical vulnerabilities for immediate patching
   - Implement temporary mitigations where needed
   - Test fixes in staging environment before production deployment

"""
        
        # Check for common vulnerability patterns
        has_injection = any('injection' in v.get('title', '').lower() + v.get('description', '').lower() for v in self.vulnerabilities)
        has_xss = any('xss' in v.get('title', '').lower() + v.get('description', '').lower() for v in self.vulnerabilities)
        has_auth = any('auth' in v.get('title', '').lower() + v.get('description', '').lower() for v in self.vulnerabilities)
        
        if has_injection:
            recommendations += """2. **Input Validation Enhancement**
   - Implement parameterized queries for database operations
   - Add comprehensive input sanitization
   - Deploy Web Application Firewall (WAF) rules

"""
        
        if has_xss:
            recommendations += """3. **XSS Protection Implementation**
   - Implement Content Security Policy (CSP)
   - Add output encoding for all user inputs
   - Review and sanitize rich text handling

"""
        
        if has_auth:
            recommendations += """4. **Authentication/Authorization Strengthening**
   - Review and enhance access control mechanisms
   - Implement multi-factor authentication
   - Audit user privilege assignments

"""
        
        recommendations += """### Short-term Improvements (30-90 days)

1. **Security Headers Implementation**
   - Deploy comprehensive security headers (HSTS, CSP, X-Frame-Options)
   - Configure secure cookie attributes
   - Implement proper CORS policies

2. **Security Monitoring Enhancement**
   - Implement security event logging
   - Deploy intrusion detection systems
   - Set up automated vulnerability scanning

3. **Developer Security Training**
   - Conduct secure coding workshops
   - Implement security code review processes
   - Establish security testing guidelines

### Long-term Strategy (90+ days)

1. **Secure Development Lifecycle (SDLC)**
   - Integrate security testing into CI/CD pipeline
   - Implement automated security scanning
   - Establish regular security assessments

2. **Third-party Security Management**
   - Inventory and audit third-party components
   - Implement dependency vulnerability monitoring
   - Establish vendor security requirements

3. **Incident Response Planning**
   - Develop comprehensive incident response procedures
   - Conduct regular security drills
   - Establish communication protocols

---
"""
        return recommendations
    
    def generate_appendix(self):
        """Generate appendix with technical details"""
        appendix = f"""## 📚 Appendix

### Testing Methodology

This security assessment was conducted using a combination of automated and manual testing techniques:

**Automated Testing Tools:**
{chr(10).join(f"- {tool}" for tool in self.scan_metadata['tools_used'])}

**Testing Approach:**
1. **Reconnaissance** - Application mapping and technology identification
2. **Automated Scanning** - Vulnerability discovery using security tools
3. **Manual Testing** - In-depth analysis of critical functions
4. **Verification** - Confirmation of findings and false positive removal

### Risk Rating Methodology

**Critical Risk**: Vulnerabilities that could lead to complete system compromise
**High Risk**: Vulnerabilities with significant impact and high likelihood of exploitation
**Medium Risk**: Vulnerabilities with moderate impact or exploitation difficulty
**Low Risk**: Vulnerabilities with minimal impact or low likelihood of exploitation

### Technical Environment

**Assessment Date**: {self.scan_metadata['scan_date']}  
**Total Test Duration**: Based on scope and complexity  
**Testing Approach**: OWASP Testing Guide v4.0  

### Contact Information

For technical questions regarding this assessment, please contact the security testing team.

---

**Report Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  
**Report Version**: 1.0  
**Confidentiality**: Internal Use Only  
"""
        return appendix
    
    def generate_full_report(self, output_file):
        """Generate complete security report"""
        self.scan_metadata['total_vulnerabilities'] = len(self.vulnerabilities)
        
        report_content = ""
        report_content += self.generate_executive_summary()
        report_content += self.generate_vulnerability_details()
        report_content += self.generate_recommendations()
        report_content += self.generate_appendix()
        
        # Write to file
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(report_content)
        
        print(f"✓ Security report generated: {output_file}")
        return output_file
    
    def generate_json_summary(self, output_file):
        """Generate JSON summary for further processing"""
        summary = {
            'project_name': self.project_name,
            'scan_metadata': self.scan_metadata,
            'vulnerability_summary': {
                'total_count': len(self.vulnerabilities),
                'by_risk_level': self.scan_metadata['risk_summary'],
                'by_source': {}
            },
            'vulnerabilities': self.vulnerabilities,
            'generated_at': datetime.now().isoformat()
        }
        
        # Count by source
        for vuln in self.vulnerabilities:
            source = vuln.get('source', 'Unknown')
            summary['vulnerability_summary']['by_source'][source] = summary['vulnerability_summary']['by_source'].get(source, 0) + 1
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(summary, f, indent=2, ensure_ascii=False)
        
        print(f"✓ JSON summary generated: {output_file}")
        return output_file

def main():
    parser = argparse.ArgumentParser(description='Security Testing Report Generator')
    parser.add_argument('--project-name', '-p', default='Security Testing Project',
                       help='Project name for the report')
    parser.add_argument('--zap-report', help='OWASP ZAP JSON report file')
    parser.add_argument('--api-report', help='API security testing JSON report file')
    parser.add_argument('--manual-findings', help='Manual testing findings YAML file')
    parser.add_argument('--output', '-o', default='security_assessment_report.md',
                       help='Output markdown report file')
    parser.add_argument('--json-output', help='Output JSON summary file')
    
    args = parser.parse_args()
    
    if not any([args.zap_report, args.api_report, args.manual_findings]):
        print("✗ Error: At least one input file must be specified")
        parser.print_help()
        sys.exit(1)
    
    print("🛡️ Security Report Generator Started")
    print("-" * 50)
    
    # Initialize report generator
    generator = SecurityReportGenerator(args.project_name)
    
    # Load reports
    if args.zap_report and os.path.exists(args.zap_report):
        generator.load_zap_report(args.zap_report)
    
    if args.api_report and os.path.exists(args.api_report):
        generator.load_api_report(args.api_report)
    
    if args.manual_findings and os.path.exists(args.manual_findings):
        generator.load_manual_findings(args.manual_findings)
    
    # Generate reports
    generator.generate_full_report(args.output)
    
    if args.json_output:
        generator.generate_json_summary(args.json_output)
    
    # Print summary
    print("\n" + "="*50)
    print("REPORT GENERATION SUMMARY")
    print("="*50)
    print(f"Project: {args.project_name}")
    print(f"Total Vulnerabilities: {len(generator.vulnerabilities)}")
    print(f"Tools Used: {', '.join(generator.scan_metadata['tools_used'])}")
    print(f"Report File: {args.output}")
    
    risk_summary = generator.scan_metadata['risk_summary']
    for risk_level, count in risk_summary.items():
        if count > 0:
            print(f"{risk_level} Risk: {count}")
    
    print("="*50)
    print("✓ Report generation completed successfully!")

if __name__ == "__main__":
    main()
