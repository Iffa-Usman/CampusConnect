# CampusConnect – Task 3: Defect Report

## 1. Overview

**Application:** CampusConnect – Student Management System  
**Testing method:** Automated functional testing using Flask's test client and pytest  
**Related test report:** `test_execution_report.md`  
**Defects identified:** 2  
**Status:** Both defects are open

This report documents the two defects identified during execution of the CampusConnect test suite. The detailed execution results remain in the separate test execution report.

## 2. Defect Summary

| Defect ID | Title | Related Test ID | Severity | Priority | Status |
|---|---|---|---|---|---|
| DEF-01 | Decimal age is accepted | TE-26 | Medium | Medium | Open |
| DEF-02 | Malformed email address is accepted | TE-28 | Medium | Medium | Open |

## 3. Defect Details

### DEF-01: Decimal age is accepted

- **Related test case:** TE-26 – Decimal age validation
- **Feature:** Add student / student input validation
- **Severity:** Medium
- **Priority:** Medium
- **Status:** Open

**Description:**  
The application accepts a decimal value for a student's age. Age should be entered as a whole number, but the application creates the student record when the age is supplied as `21.5`.

**Preconditions:**
- The CampusConnect application is running.
- The test database is available.

**Steps to reproduce:**
1. Send a valid student creation request to `POST /api/students`.
2. Provide otherwise valid student details.
3. Set the `age` field to `21.5`.
4. Submit the request and check the HTTP response.

**Test input (relevant field):**
```json
{
  "age": 21.5
}
```
All other required student fields should contain valid values.

**Expected result:**  
The application should reject the decimal age and return HTTP `400` with an age validation message stating that age must be a whole number.

**Actual result:**  
The application returned HTTP `201 Created` and created the student record.

**Evidence:**  
screenshot sved in `evidence/` folder by name " DEF-01-decimal-age ".

---

### DEF-02: Malformed email address is accepted

- **Related test case:** TE-28 – Malformed email validation
- **Feature:** Add student / email input validation
- **Severity:** Medium
- **Priority:** Medium
- **Status:** Open

**Description:**  
The application accepts the malformed email address `user@.com`. The address has no domain name before the dot, but the application still creates the student record.

**Preconditions:**
- The CampusConnect application is running.
- The test database is available.

**Steps to reproduce:**
1. Send a student creation request to `POST /api/students`.
2. Provide otherwise valid student details.
3. Set the `email` field to `user@.com`.
4. Submit the request and check the HTTP response.

**Test input (relevant field):**
```json
{
  "email": "user@.com"
}
```
All other required student fields should contain valid values.

**Expected result:**  
The application should reject the malformed email address and return HTTP `400` with an email validation error.

**Actual result:**  
The application returned HTTP `201 Created` and created the student record.

**Evidence:**  
screenshot saved in 'evidence/' folder by name "DEF-02-malformed-email"

## 4. Conclusion

The automated testing identified two input-validation defects in CampusConnect. The application accepts a decimal age and a malformed email address instead of rejecting these inputs. Both defects are recorded as open and should be addressed before the application is considered fully validated.