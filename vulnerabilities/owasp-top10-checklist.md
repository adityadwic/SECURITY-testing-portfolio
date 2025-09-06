# OWASP Top 10 2021 Security Testing Checklist

## 📋 Overview
Checklist ini mengcover testing untuk OWASP Top 10 2021 vulnerabilities. Setiap item memiliki test steps dan expected results untuk memastikan comprehensive coverage.

---

## 🔓 A01: Broken Access Control

### Authentication Testing
- [ ] **Username Enumeration**
  - Test dengan valid vs invalid usernames
  - Check response time differences
  - Analyze error message variations
  - **Tool**: Burp Intruder, Custom scripts

- [ ] **Password Brute Force Protection**
  - Test account lockout mechanisms
  - Verify CAPTCHA implementation
  - Check rate limiting
  - **Tool**: Hydra, Burp Intruder

- [ ] **Session Management**
  - Test session fixation vulnerabilities
  - Verify session invalidation after logout
  - Check concurrent session handling
  - **Tool**: Burp Suite, OWASP ZAP

### Authorization Testing
- [ ] **Vertical Privilege Escalation**
  - Test access to admin functions as regular user
  - Try direct URL access to privileged pages
  - Parameter manipulation testing
  - **Test**: `/admin/panel` access with user role

- [ ] **Horizontal Privilege Escalation**
  - Test access to other users' data
  - Manipulate user ID parameters
  - Check object-level authorization
  - **Test**: `/user/123/profile` vs `/user/456/profile`

- [ ] **Missing Function Level Access Control**
  - Test API endpoints without authentication
  - Check hidden admin functions
  - Verify role-based restrictions
  - **Tool**: Postman, curl commands

**Risk Level**: Critical  
**Testing Priority**: High

---

## 💉 A02: Cryptographic Failures

### Data Protection Testing
- [ ] **Sensitive Data in Transit**
  - Verify HTTPS implementation
  - Check TLS version and ciphers
  - Test for mixed content issues
  - **Tool**: SSL Labs, testssl.sh

- [ ] **Sensitive Data at Rest**
  - Check password storage mechanisms
  - Verify encryption of sensitive fields
  - Test database security
  - **Tool**: Database scanners

- [ ] **Cryptographic Implementation**
  - Test for weak encryption algorithms
  - Check key management practices
  - Verify random number generation
  - **Tool**: Code review, static analysis

### Password Security
- [ ] **Password Policy Enforcement**
  - Test minimum password requirements
  - Check password complexity rules
  - Verify password history checking
  - **Test**: Register with weak passwords

- [ ] **Password Storage**
  - Verify password hashing mechanisms
  - Check for plaintext password storage
  - Test password recovery process
  - **Tool**: Database inspection

**Risk Level**: High  
**Testing Priority**: High

---

## 💉 A03: Injection

### SQL Injection Testing
- [ ] **Basic SQL Injection**
  - Test input fields dengan SQL payloads
  - Check URL parameters
  - Test POST data injection
  - **Payloads**: `' OR '1'='1`, `'; DROP TABLE--`

- [ ] **Blind SQL Injection**
  - Time-based injection testing
  - Boolean-based injection testing
  - Error-based injection testing
  - **Tool**: SQLMap, Burp Suite

- [ ] **NoSQL Injection**
  - Test MongoDB injection payloads
  - Check JSON parameter injection
  - Test NoSQL operator injection
  - **Payloads**: `{"$gt": ""}`, `{"$ne": null}`

### Other Injection Types
- [ ] **Command Injection**
  - Test OS command execution
  - Check file upload functionality
  - Test system function calls
  - **Payloads**: `; ls -la`, `&& whoami`

- [ ] **LDAP Injection**
  - Test LDAP query manipulation
  - Check authentication bypass
  - Test directory traversal
  - **Payloads**: `*)(uid=*))(|(uid=*`

- [ ] **XPath Injection**
  - Test XML query manipulation
  - Check XPath function injection
  - Test node set manipulation
  - **Tool**: XPath injection scanners

**Risk Level**: Critical  
**Testing Priority**: High

---

## 🔧 A04: Insecure Design

### Business Logic Testing
- [ ] **Workflow Bypass**
  - Test multi-step process bypass
  - Check state management
  - Verify sequential step enforcement
  - **Test**: Skip payment steps in checkout

- [ ] **Race Condition Testing**
  - Test concurrent transaction handling
  - Check resource locking mechanisms
  - Test time-of-check vs time-of-use
  - **Tool**: Multi-threaded testing scripts

- [ ] **Business Rule Validation**
  - Test negative value inputs
  - Check quantity limitations
  - Verify pricing logic
  - **Test**: Purchase with -1 quantity

### Design Flaw Testing
- [ ] **Trust Boundary Violations**
  - Test client-side security controls
  - Check server-side validation
  - Verify data flow security
  - **Tool**: Proxy tools, source code review

- [ ] **Insufficient Security Architecture**
  - Review security design patterns
  - Check defense in depth implementation
  - Verify security control placement
  - **Method**: Architecture review

**Risk Level**: High  
**Testing Priority**: Medium

---

## ⚙️ A05: Security Misconfiguration

### Server Configuration
- [ ] **Default Configurations**
  - Check for default passwords
  - Test default error pages
  - Verify default accounts disabled
  - **Tool**: Nmap, Nikto

- [ ] **Security Headers**
  - Test for missing security headers
  - Check header configuration
  - Verify CSP implementation
  - **Headers**: `X-Frame-Options`, `X-XSS-Protection`, `HSTS`

- [ ] **Error Handling**
  - Test error message disclosure
  - Check stack trace exposure
  - Verify custom error pages
  - **Test**: Trigger 500 errors, invalid inputs

### Application Configuration
- [ ] **Debug Mode**
  - Check for debug information disclosure
  - Test development mode detection
  - Verify verbose error messages
  - **Tool**: Source code review, response analysis

- [ ] **Directory Listings**
  - Test for directory browsing
  - Check file access controls
  - Verify backup file exposure
  - **Tool**: Dirb, Gobuster

**Risk Level**: Medium  
**Testing Priority**: Medium

---

## 🕰️ A06: Vulnerable and Outdated Components

### Component Inventory
- [ ] **Software Version Detection**
  - Identify web server versions
  - Check framework versions
  - Detect library versions
  - **Tool**: Wappalyzer, Retire.js

- [ ] **Known Vulnerability Scanning**
  - Check CVE databases
  - Test for known exploits
  - Verify patch levels
  - **Tool**: OWASP Dependency Check, Snyk

- [ ] **Third-party Components**
  - Audit JavaScript libraries
  - Check plugin vulnerabilities
  - Verify update mechanisms
  - **Tool**: npm audit, Component scanning

### Update Management
- [ ] **Patch Management**
  - Check update frequency
  - Verify security patches
  - Test update mechanisms
  - **Method**: Version comparison, changelog review

**Risk Level**: High  
**Testing Priority**: Medium

---

## 🔐 A07: Identification and Authentication Failures

### Authentication Mechanisms
- [ ] **Multi-factor Authentication**
  - Test MFA bypass techniques
  - Check backup codes security
  - Verify MFA enrollment process
  - **Test**: MFA token manipulation

- [ ] **Password Recovery**
  - Test recovery token security
  - Check token expiration
  - Verify identity validation
  - **Test**: Password reset link manipulation

- [ ] **Session Security**
  - Test session token predictability
  - Check session timeout
  - Verify logout functionality
  - **Tool**: Burp Sequencer

### Identity Management
- [ ] **User Registration**
  - Test duplicate account creation
  - Check email verification
  - Verify registration rate limiting
  - **Test**: Mass account creation

- [ ] **Account Lockout**
  - Test lockout thresholds
  - Check unlock mechanisms
  - Verify lockout duration
  - **Tool**: Account lockout testing scripts

**Risk Level**: High  
**Testing Priority**: High

---

## 🛡️ A08: Software and Data Integrity Failures

### Code Integrity
- [ ] **Software Updates**
  - Test update mechanism security
  - Check signature verification
  - Verify update source validation
  - **Tool**: Code signing verification

- [ ] **CI/CD Pipeline Security**
  - Check pipeline configuration
  - Test for injection in build process
  - Verify artifact integrity
  - **Method**: Pipeline security review

### Data Integrity
- [ ] **Serialization Security**
  - Test insecure deserialization
  - Check object injection
  - Verify serialization controls
  - **Tool**: ysoserial, Burp extensions

- [ ] **Digital Signatures**
  - Test signature verification
  - Check certificate validation
  - Verify signature algorithms
  - **Tool**: Certificate analysis tools

**Risk Level**: High  
**Testing Priority**: Medium

---

## 📊 A09: Security Logging and Monitoring Failures

### Logging Testing
- [ ] **Security Event Logging**
  - Test login attempt logging
  - Check privilege escalation logging
  - Verify transaction logging
  - **Method**: Log analysis, event triggering

- [ ] **Log Injection**
  - Test log injection attacks
  - Check log tampering protection
  - Verify log integrity
  - **Payloads**: CRLF injection, log forging

### Monitoring Testing
- [ ] **Anomaly Detection**
  - Test alerting mechanisms
  - Check threshold configurations
  - Verify response procedures
  - **Method**: Anomaly simulation

- [ ] **Incident Response**
  - Test incident detection
  - Check response time
  - Verify escalation procedures
  - **Method**: Security incident simulation

**Risk Level**: Medium  
**Testing Priority**: Low

---

## 🌐 A10: Server-Side Request Forgery (SSRF)

### SSRF Testing
- [ ] **Internal Network Access**
  - Test access to internal services
  - Check localhost connections
  - Verify network segmentation
  - **Payloads**: `http://localhost:22`, `http://169.254.169.254/`

- [ ] **External Service Abuse**
  - Test external service connections
  - Check DNS resolution abuse
  - Verify URL filtering
  - **Test**: External URL in file upload, webhooks

- [ ] **Protocol Abuse**
  - Test non-HTTP protocols
  - Check file:// access
  - Verify protocol restrictions
  - **Payloads**: `file:///etc/passwd`, `ftp://internal-server/`

### SSRF Protection Testing
- [ ] **URL Validation**
  - Test URL filtering bypass
  - Check whitelist effectiveness
  - Verify input sanitization
  - **Method**: URL encoding, alternative formats

**Risk Level**: High  
**Testing Priority**: Medium

---

## 📋 Testing Execution Guidelines

### Pre-Testing Setup
1. **Environment Preparation**
   - Setup testing tools
   - Configure proxy settings
   - Prepare test accounts
   - Document baseline state

2. **Scope Definition**
   - Define testing boundaries
   - Identify critical functions
   - Set testing timeline
   - Establish communication channels

### Testing Execution
1. **Systematic Testing**
   - Follow checklist sequentially
   - Document all test steps
   - Record evidence screenshots
   - Note any deviations

2. **Risk Assessment**
   - Evaluate impact and likelihood
   - Assign severity ratings
   - Prioritize findings
   - Consider business context

### Post-Testing Activities
1. **Documentation**
   - Compile test results
   - Create vulnerability reports
   - Prepare remediation recommendations
   - Schedule follow-up testing

2. **Reporting**
   - Executive summary
   - Technical findings
   - Risk analysis
   - Remediation roadmap

---

## 🎯 Success Criteria

### Complete Testing Coverage
- [ ] All OWASP Top 10 categories tested
- [ ] Critical business functions verified
- [ ] Authentication/authorization thoroughly tested
- [ ] Input validation comprehensively checked

### Quality Assurance
- [ ] All findings documented with evidence
- [ ] Risk ratings properly assigned
- [ ] Remediation recommendations provided
- [ ] Testing methodology clearly documented

### Stakeholder Alignment
- [ ] Business impact clearly communicated
- [ ] Technical teams understand findings
- [ ] Remediation timeline agreed upon
- [ ] Re-testing schedule established

---

**OWASP Top 10 Testing Checklist v1.0**  
**Created for QA Security Testing Portfolio**
