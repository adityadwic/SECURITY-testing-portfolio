# Security Test Cases - Input Validation & Injection Attacks

## 📋 Test Case Information
- **Module**: Input Validation & Injection Attacks
- **Priority**: Critical
- **Test Environment**: Web Application & API
- **Tools Required**: OWASP ZAP, Burp Suite, SQLMap, Browser Dev Tools

## 💉 SQL Injection Test Cases

### TC_SQLI_001: Basic SQL Injection
**Objective**: Detect SQL injection vulnerabilities dalam input fields

**Test Steps**:
1. Identify input fields (login, search, forms)
2. Test dengan basic SQL injection payloads:
   ```sql
   ' OR '1'='1
   ' OR 1=1--
   '; DROP TABLE users;--
   ' UNION SELECT null,null,null--
   ```
3. Monitor aplikasi responses dan database errors
4. Check untuk data disclosure atau unauthorized access

**Expected Result**: Aplikasi harus sanitize input dan tidak vulnerable terhadap SQL injection

**Risk Level**: Critical

---

### TC_SQLI_002: Blind SQL Injection
**Objective**: Detect blind SQL injection vulnerabilities

**Test Steps**:
1. Test dengan time-based payloads:
   ```sql
   '; WAITFOR DELAY '00:00:05'--
   ' AND (SELECT SLEEP(5))--
   ' OR (SELECT * FROM (SELECT(SLEEP(5)))a)--
   ```
2. Test dengan boolean-based payloads:
   ```sql
   ' AND 1=1--
   ' AND 1=2--
   ' AND ASCII(SUBSTRING((SELECT version()),1,1))>50--
   ```
3. Monitor response times dan behavior differences
4. Use SQLMap untuk automated testing

**Expected Result**: Aplikasi tidak boleh vulnerable terhadap blind SQL injection

**Risk Level**: Critical

---

### TC_SQLI_003: NoSQL Injection
**Objective**: Test untuk NoSQL injection vulnerabilities

**Test Steps**:
1. Identify NoSQL database usage (MongoDB, CouchDB, etc.)
2. Test dengan NoSQL injection payloads:
   ```javascript
   {"$gt": ""}
   {"$ne": null}
   {"$regex": ".*"}
   {"$where": "function() { return true; }"}
   ```
3. Test dalam different contexts (JSON, form data)
4. Monitor untuk unauthorized data access

**Expected Result**: NoSQL queries harus properly sanitized

**Risk Level**: Critical

---

## 🌐 Cross-Site Scripting (XSS) Test Cases

### TC_XSS_001: Reflected XSS
**Objective**: Detect reflected XSS vulnerabilities

**Test Steps**:
1. Identify input parameters dalam URL dan forms
2. Test dengan basic XSS payloads:
   ```html
   <script>alert('XSS')</script>
   <img src=x onerror=alert('XSS')>
   ';alert('XSS');//
   javascript:alert('XSS')
   ```
3. Check if payload di-execute dalam browser
4. Test dengan encoded payloads untuk bypass filters

**Expected Result**: User input harus di-encode dan tidak execute malicious scripts

**Risk Level**: High

---

### TC_XSS_002: Stored XSS
**Objective**: Detect stored XSS vulnerabilities

**Test Steps**:
1. Identify fields yang store user input (comments, profiles, etc.)
2. Submit XSS payloads:
   ```html
   <script>alert('Stored XSS')</script>
   <iframe src="javascript:alert('XSS')"></iframe>
   <svg onload=alert('XSS')>
   ```
3. Navigate ke pages yang display stored data
4. Check if scripts execute untuk other users

**Expected Result**: Stored user content harus properly sanitized

**Risk Level**: High

---

### TC_XSS_003: DOM-based XSS
**Objective**: Detect DOM-based XSS vulnerabilities

**Test Steps**:
1. Identify client-side JavaScript yang process user input
2. Test dengan DOM XSS payloads:
   ```html
   #<script>alert('DOM XSS')</script>
   #<img src=x onerror=alert('XSS')>
   javascript:alert('DOM XSS')
   ```
3. Use browser dev tools untuk analyze DOM manipulation
4. Test dengan different input sources (URL fragments, postMessage)

**Expected Result**: Client-side code harus safely handle user input

**Risk Level**: High

---

## 💻 Command Injection Test Cases

### TC_CMDI_001: OS Command Injection
**Objective**: Detect OS command injection vulnerabilities

**Test Steps**:
1. Identify input fields yang might interact dengan OS
2. Test dengan command injection payloads:
   ```bash
   ; ls -la
   && whoami
   | cat /etc/passwd
   `id`
   $(sleep 5)
   ```
3. Monitor untuk command execution evidence
4. Test dalam different OS contexts (Windows/Linux)

**Expected Result**: User input tidak boleh execute OS commands

**Risk Level**: Critical

---

### TC_CMDI_002: Code Injection
**Objective**: Detect code injection vulnerabilities

**Test Steps**:
1. Identify aplikasi yang evaluate user input sebagai code
2. Test dengan code injection payloads:
   ```python
   __import__('os').system('ls')
   eval('1+1')
   exec('print("injected")')
   ```
3. Test dalam different programming contexts
4. Monitor untuk code execution indicators

**Expected Result**: User input tidak boleh di-evaluate sebagai executable code

**Risk Level**: Critical

---

## 📁 File Upload & Path Traversal Test Cases

### TC_FILE_001: Malicious File Upload
**Objective**: Test file upload security controls

**Test Steps**:
1. Identify file upload functionality
2. Test dengan malicious files:
   - PHP web shells (shell.php)
   - Executable files (.exe, .bat)
   - Script files (.js, .py)
   - Files dengan double extensions (image.jpg.php)
3. Test file type validation bypass
4. Check file execution capabilities

**Expected Result**: Only safe file types harus di-accept dan properly validated

**Risk Level**: High

---

### TC_FILE_002: Path Traversal
**Objective**: Detect path traversal vulnerabilities

**Test Steps**:
1. Identify file access parameters
2. Test dengan path traversal payloads:
   ```
   ../../../etc/passwd
   ..\..\..\..\windows\system32\drivers\etc\hosts
   ....//....//....//etc/passwd
   %2e%2e%2f%2e%2e%2f%2e%2e%2fetc%2fpasswd
   ```
3. Monitor untuk unauthorized file access
4. Test dalam different encoding formats

**Expected Result**: File access harus restricted ke authorized directories

**Risk Level**: High

---

## 🌐 XML/JSON Injection Test Cases

### TC_XML_001: XML External Entity (XXE) Injection
**Objective**: Detect XXE vulnerabilities dalam XML processing

**Test Steps**:
1. Identify XML input processing
2. Test dengan XXE payloads:
   ```xml
   <?xml version="1.0" encoding="UTF-8"?>
   <!DOCTYPE foo [<!ENTITY xxe SYSTEM "file:///etc/passwd">]>
   <root>&xxe;</root>
   ```
3. Test untuk file disclosure dan SSRF
4. Monitor server responses untuk sensitive data

**Expected Result**: XML processing harus disable external entity processing

**Risk Level**: High

---

### TC_JSON_001: JSON Injection
**Objective**: Detect JSON injection vulnerabilities

**Test Steps**:
1. Identify JSON input processing dalam APIs
2. Test dengan malicious JSON payloads:
   ```json
   {"test": "value\"; malicious_function(); //"}
   {"$where": "function() { return true; }"}
   ```
3. Test JSON parsing vulnerabilities
4. Monitor untuk code execution atau data disclosure

**Expected Result**: JSON input harus properly validated dan parsed

**Risk Level**: Medium

---

## 🛡️ Input Validation Test Cases

### TC_INPUT_001: Data Type Validation
**Objective**: Verify proper data type validation

**Test Steps**:
1. Test numeric fields dengan non-numeric input
2. Test email fields dengan invalid email formats
3. Test date fields dengan invalid date formats
4. Test dengan boundary values (max/min lengths)

**Expected Result**: Invalid data types harus di-reject dengan proper error messages

**Risk Level**: Medium

---

### TC_INPUT_002: Input Length Validation
**Objective**: Test untuk buffer overflow dan length-based attacks

**Test Steps**:
1. Submit extremely long strings ke input fields
2. Test dengan null bytes dan special characters
3. Monitor aplikasi stability dan responses
4. Test memory consumption dengan large inputs

**Expected Result**: Input length harus properly validated dan limited

**Risk Level**: Medium

---

## 📝 Automation Scripts

### OWASP ZAP Configuration
```python
# ZAP automated scanning untuk injection vulnerabilities
from zapv2 import ZAPv2

zap = ZAPv2(proxies={'http': 'http://127.0.0.1:8080', 'https': 'http://127.0.0.1:8080'})

# Enable injection scanning
zap.ascan.enable_scanners('40018,40019,40020,40021,40022')  # SQL Injection scanners
zap.ascan.enable_scanners('40012,40014,40016,40017')       # XSS scanners
zap.ascan.enable_scanners('90019,90020')                    # Code Injection scanners

# Start scan
scan_id = zap.ascan.scan(target_url)
```

### Burp Suite Integration
- Configure Burp proxy untuk capture requests
- Use Intruder untuk automated payload testing
- Setup Scanner untuk vulnerability detection
- Export results untuk reporting

---
**Test Cases Version**: 1.0  
**Last Updated**: September 2025  
**Created By**: QA Security Tester
