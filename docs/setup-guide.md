# Security Testing Portfolio - Setup Guide

## 📋 Prerequisites
- Python 3.8 atau lebih tinggi
- Git
- Web browser (Chrome/Firefox)
- Administrator/sudo access untuk tool installation

## 🚀 Quick Setup

### 1. Clone atau Download Portfolio
```bash
# Jika menggunakan git
git clone <repository-url>
cd security-testing

# Atau download dan extract portfolio files
```

### 2. Setup Python Environment
```bash
# Membuat virtual environment
python3 -m venv security-testing-env

# Activate environment
# macOS/Linux:
source security-testing-env/bin/activate
# Windows:
security-testing-env\Scripts\activate

# Install Python dependencies
pip install -r requirements.txt
```

### 3. Install Security Testing Tools

#### OWASP ZAP
```bash
# macOS (menggunakan Homebrew)
brew install --cask owasp-zap

# Manual download
# Visit: https://www.zaproxy.org/download/
# Download dan install sesuai OS
```

#### Burp Suite Community Edition
```bash
# Download dari: https://portswigger.net/burp/communitydownload
# Install sesuai instruksi untuk OS Anda
```

#### Postman
```bash
# macOS (menggunakan Homebrew)
brew install --cask postman

# Manual download
# Visit: https://www.postman.com/downloads/
```

### 4. Install Browser Drivers (untuk Selenium)
```bash
# ChromeDriver (macOS dengan Homebrew)
brew install chromedriver

# Manual installation:
# Download dari https://chromedriver.chromium.org/
# Extract dan add ke PATH
```

### 5. Verify Installation
```bash
# Test Python dependencies
python -c "import requests, selenium, yaml; print('Python deps OK')"

# Test OWASP ZAP (pastikan ZAP running di port 8080)
python automation/zap_security_scanner.py --help

# Test API security tester
python automation/api_security_tester.py --help
```

## 🎯 Running Security Tests

### 1. Start Sample Vulnerable Application
```bash
# Navigate ke sample apps directory
cd sample-apps

# Run vulnerable web application
python vulnerable-web-app.py

# Application akan running di http://localhost:5000
```

### 2. Run OWASP ZAP Security Scan
```bash
# Start OWASP ZAP dengan GUI atau headless mode
# GUI mode: Open ZAP application
# Headless mode:
zap.sh -daemon -port 8080 -config api.key=your-api-key

# Run automated scan
python automation/zap_security_scanner.py http://localhost:5000 \
  --output sample_scan_report \
  --session-name "Portfolio Demo"
```

### 3. Run API Security Testing
```bash
# Test API endpoints
python automation/api_security_tester.py http://localhost:5000 \
  --output api_security_report.json

# Dengan authentication token
python automation/api_security_tester.py http://localhost:5000 \
  --token "your-jwt-token" \
  --output authenticated_api_report.json
```

### 4. Run Postman Security Collection
```bash
# Import collection ke Postman
# File: tools-config/postman-security-collection.json

# Atau run dengan Newman (command line)
newman run tools-config/postman-security-collection.json \
  --environment your-environment.json \
  --reporters html \
  --reporter-html-export postman-security-report.html
```

## 📁 Portfolio Structure Overview

```
security-testing/
├── docs/                              # Documentation
│   └── security-testing-strategy.md   # Testing framework
├── test-cases/                        # Manual test cases
│   ├── authentication-authorization-tests.md
│   └── input-validation-injection-tests.md
├── automation/                        # Automated testing scripts
│   ├── zap_security_scanner.py        # OWASP ZAP automation
│   └── api_security_tester.py         # API security testing
├── tools-config/                      # Tool configurations
│   ├── zap-config.yaml               # ZAP configuration
│   └── postman-security-collection.json # Postman tests
├── reports/                           # Sample reports
│   └── sample-vulnerability-assessment.md
├── sample-apps/                       # Test applications
│   └── vulnerable-web-app.py          # Vulnerable Flask app
└── vulnerabilities/                   # Vulnerability database
```

## 🔧 Configuration

### OWASP ZAP Configuration
1. Edit `tools-config/zap-config.yaml`
2. Set proxy port dan API key
3. Configure scan policies
4. Set authentication parameters

### API Testing Configuration
1. Create API endpoint configuration file:
```json
[
  {
    "path": "/api/users",
    "method": "GET",
    "params": {"id": "1"}
  },
  {
    "path": "/api/login",
    "method": "POST",
    "data": {"username": "test", "password": "test"}
  }
]
```

## 🎭 Demo Scenarios

### Scenario 1: SQL Injection Testing
```bash
# Target: Vulnerable search endpoint
# URL: http://localhost:5000/search?category=electronics' OR '1'='1

# Manual testing
curl "http://localhost:5000/search?category=electronics' OR '1'='1"

# Automated testing
python automation/api_security_tester.py http://localhost:5000
```

### Scenario 2: XSS Testing
```bash
# Target: Product comment system
# Payload: <script>alert('XSS')</script>

# Test via browser atau automated script
```

### Scenario 3: Authentication Bypass
```bash
# Target: Admin panel
# Method: Session manipulation

# Test dengan different user roles
```

## 📊 Viewing Reports

### HTML Reports
```bash
# Open generated HTML reports
open reports/zap_security_report.html
open reports/api_security_report.html
```

### JSON Reports
```bash
# Process JSON reports dengan Python
python -c "
import json
with open('reports/api_security_report.json') as f:
    data = json.load(f)
    print(f'Total vulnerabilities: {data[\"total_vulnerabilities\"]}')
"
```

## 🛡️ Best Practices

### Security Testing Workflow
1. **Plan** - Define scope dan objectives
2. **Reconnaissance** - Gather application information
3. **Test** - Execute security test cases
4. **Document** - Record findings dan evidence
5. **Report** - Create comprehensive reports
6. **Verify** - Retest after fixes

### Tool Usage Guidelines
- Always test dalam controlled environment
- Tidak test aplikasi tanpa permission
- Use rate limiting untuk avoid DoS
- Document semua testing activities
- Keep tools updated

## 🚨 Important Notes

### Legal Considerations
- ⚠️ **ONLY test applications you own atau have explicit permission**
- ⚠️ **Never use these tools against systems without authorization**
- ⚠️ **Vulnerable sample app adalah for educational purposes only**

### Safety Measures
- Run tests dalam isolated environment
- Backup data sebelum testing
- Monitor system resources during testing
- Have rollback plan for production testing

## 📞 Support & Resources

### Learning Resources
- [OWASP Testing Guide](https://owasp.org/www-project-web-security-testing-guide/)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [PortSwigger Web Security Academy](https://portswigger.net/web-security)

### Community
- OWASP Local Chapter meetings
- Security testing forums
- Bug bounty communities

---

**Happy Security Testing! 🛡️**
