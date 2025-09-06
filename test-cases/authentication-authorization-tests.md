# Security Test Cases - Authentication & Authorization

## 📋 Test Case Information
- **Module**: Authentication & Authorization
- **Priority**: High
- **Test Environment**: Web Application
- **Tools Required**: OWASP ZAP, Burp Suite, Browser

## 🔐 Authentication Test Cases

### TC_AUTH_001: Username Enumeration
**Objective**: Verify that the application does not reveal information about existing usernames

**Test Steps**:
1. Navigate to login page
2. Enter valid username with invalid password
3. Enter invalid username with invalid password
4. Compare response messages, timing, and HTTP status codes

**Expected Result**: Application should provide generic error message for all failed login attempts

**Risk Level**: Medium

---

### TC_AUTH_002: Password Brute Force Protection
**Objective**: Verify that the application has protection against brute force attacks

**Test Steps**:
1. Attempt multiple failed login with same username
2. Monitor untuk account lockout atau rate limiting
3. Check if CAPTCHA atau additional security measures diterapkan
4. Verify lockout duration dan reset mechanism

**Expected Result**: Account harus di-lock setelah predetermined number of failed attempts

**Risk Level**: High

---

### TC_AUTH_003: Weak Password Policy
**Objective**: Verify bahwa aplikasi enforces strong password requirements

**Test Steps**:
1. Navigate ke registration atau change password page
2. Test dengan weak passwords:
   - Short passwords (< 8 characters)
   - Common passwords (123456, password, admin)
   - Passwords without special characters
   - Passwords tanpa uppercase/lowercase mix

**Expected Result**: Aplikasi harus reject weak passwords dengan appropriate error messages

**Risk Level**: Medium

---

### TC_AUTH_004: Password Reset Vulnerability
**Objective**: Verify security dari password reset functionality

**Test Steps**:
1. Initiate password reset untuk valid user account
2. Check reset link/token untuk:
   - Predictable patterns
   - Expiration time
   - Single-use enforcement
3. Test password reset dengan invalid/non-existent email
4. Attempt to bypass reset process

**Expected Result**: Reset process harus secure dengan proper validation

**Risk Level**: High

---

## 🔑 Authorization Test Cases

### TC_AUTHZ_001: Vertical Privilege Escalation
**Objective**: Verify bahwa users tidak dapat access higher privilege functions

**Test Steps**:
1. Login sebagai regular user
2. Attempt to access admin functions:
   - Direct URL manipulation
   - Parameter tampering
   - Cookie modification
3. Monitor responses untuk unauthorized access

**Expected Result**: Admin functions harus tidak accessible untuk regular users

**Risk Level**: Critical

---

### TC_AUTHZ_002: Horizontal Privilege Escalation
**Objective**: Verify bahwa users tidak dapat access other users' data

**Test Steps**:
1. Login sebagai User A
2. Identify User A's resources (profile, data, etc.)
3. Attempt to access User B's resources dengan:
   - ID parameter manipulation
   - URL modification
   - Direct object references

**Expected Result**: User A tidak boleh bisa access User B's data

**Risk Level**: High

---

### TC_AUTHZ_003: Role-Based Access Control
**Objective**: Verify proper implementation dari role-based permissions

**Test Steps**:
1. Test setiap user role (Admin, Manager, User, etc.)
2. Verify permissions untuk each role:
   - Read permissions
   - Write permissions
   - Delete permissions
   - Administrative functions
3. Attempt cross-role access

**Expected Result**: Each role harus memiliki appropriate permissions only

**Risk Level**: High

---

### TC_AUTHZ_004: Session-Based Authorization
**Objective**: Verify bahwa authorization checks dilakukan pada setiap request

**Test Steps**:
1. Login dengan valid credentials
2. Access authorized resource
3. Modify session token/cookie
4. Attempt to access same resource
5. Test dengan expired sessions

**Expected Result**: Modified atau expired sessions harus di-reject

**Risk Level**: High

---

## 🔍 Session Management Test Cases

### TC_SESS_001: Session Fixation
**Objective**: Verify protection terhadap session fixation attacks

**Test Steps**:
1. Obtain session ID sebelum authentication
2. Login dengan valid credentials
3. Check if session ID berubah setelah successful login
4. Attempt to use old session ID

**Expected Result**: Session ID harus regenerated setelah successful authentication

**Risk Level**: Medium

---

### TC_SESS_002: Session Hijacking Protection
**Objective**: Verify security dari session management

**Test Steps**:
1. Capture valid session token
2. Test session token properties:
   - Randomness dan unpredictability
   - Length dan complexity
   - Secure dan HttpOnly flags
3. Attempt session replay attacks

**Expected Result**: Session tokens harus unpredictable dan properly secured

**Risk Level**: High

---

### TC_SESS_003: Session Timeout
**Objective**: Verify proper session timeout implementation

**Test Steps**:
1. Login dengan valid credentials
2. Remain idle untuk extended period
3. Attempt to access protected resources setelah timeout
4. Check automatic logout behavior

**Expected Result**: Sessions harus timeout setelah predetermined period

**Risk Level**: Medium

---

### TC_SESS_004: Concurrent Session Handling
**Objective**: Verify handling dari multiple concurrent sessions

**Test Steps**:
1. Login dari first browser/device
2. Login dari second browser/device dengan same credentials
3. Check behavior dari first session
4. Test session limit enforcement

**Expected Result**: Aplikasi harus handle concurrent sessions appropriately

**Risk Level**: Medium

---

## 📝 Test Execution Notes

### Pre-requisites
- Test environment setup dengan sample user accounts
- Security testing tools configured
- Test data prepared untuk different scenarios

### Test Data Requirements
- Valid user credentials (different roles)
- Invalid user credentials
- Test email addresses untuk password reset
- Sample data untuk authorization testing

### Automation Considerations
- Authentication tests dapat di-automate dengan Selenium
- API authentication dapat di-test dengan Postman/Newman
- Security scanning dapat di-automate dengan OWASP ZAP

---
**Test Cases Version**: 1.0  
**Last Updated**: September 2025  
**Created By**: QA Security Tester
