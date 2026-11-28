# CampusConnect – Task 3: Test Execution Report

## 1. Overview

**Application:** CampusConnect – Student Management System  
**Testing approach:** Automated functional testing using Flask's test client and pytest  
**Test file:** `assignment-testing/Task-3-Test-Execution/test_execution.py`  
**Database:** Temporary SQLite database created separately for each test  
**Execution result:** 33 passed, 2 failed (35 total)  
**Execution time:** 2.10 seconds

The tests were executed against the Flask application routes. A temporary database was used so that the application's normal database records were not changed by these tests.

## 2. Test Execution Summary

| Metric | Result |
|---|---:|
| Total automated tests | 35 |
| Passed | 33 |
| Failed | 2 |
| Pass rate | 94.3% |
| Execution time | 2.10 seconds |

## 3. Detailed Test Execution

The actual results below reflect the assertions that passed during the recorded pytest run.

| Test ID | Feature / Test | Input / Action | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| TE-01 | Create valid student | Valid name, email, age 21, department, marks 85, Active | HTTP 201; student is created | HTTP 201; returned student name matched | Pass |
| TE-02 | Reject invalid email | Email `invalid-email` | HTTP 400 with email validation error | HTTP 400; email error assertion passed | Pass |
| TE-03 | Reject missing department | Department is empty | HTTP 400 with department error | HTTP 400; department error assertion passed | Pass |
| TE-04 | Age below minimum | Age 15 | HTTP 400 | HTTP 400 | Pass |
| TE-05 | Minimum valid age | Age 16 | HTTP 201 | HTTP 201 | Pass |
| TE-06 | Maximum valid age | Age 100 | HTTP 201 | HTTP 201 | Pass |
| TE-07 | Age above maximum | Age 101 | HTTP 400 | HTTP 400 | Pass |
| TE-08 | Minimum marks boundary | Marks 0 | HTTP 201 | HTTP 201 | Pass |
| TE-09 | Maximum marks boundary | Marks 100 | HTTP 201 | HTTP 201 | Pass |
| TE-10 | Marks above maximum | Marks 100.1 | HTTP 400 | HTTP 400 | Pass |
| TE-11 | Duplicate student email | Submit two student records with the same email | Second request returns HTTP 409 | Second request returned HTTP 409 | Pass |
| TE-12 | Invalid student status | Status `Pending` | HTTP 400 | HTTP 400 | Pass |
| TE-13 | Create and retrieve student | Create a student, then GET using its returned ID | Create returns 201; GET returns 200 and matching email | Both assertions passed; email matched | Pass |
| TE-14 | Update student | Create a student, then PUT an updated name | HTTP 200; updated name is returned | HTTP 200; updated name matched | Pass |
| TE-15 | Delete student | Create a student, DELETE its ID, then GET it | DELETE returns 200; subsequent GET returns 404 | Both status-code assertions passed | Pass |
| TE-16 | Retrieve nonexistent student | GET student ID 99999 | HTTP 404 | HTTP 404 | Pass |
| TE-17 | Search for student | Create `Searchable Student`; search for `Searchable` | HTTP 200 and matching student appears in results | HTTP 200; matching student found | Pass |
| TE-18 | Valid user registration | Name `Test User`, email `newuser@example.com`, password `secure123` | Redirect to login after registration | HTTP 302; redirect location ended in `/login` | Pass |
| TE-19 | Registration with short name | Name `A`, otherwise valid details | Registration rejected; form re-rendered | HTTP 200 | Pass |
| TE-20 | Registration with invalid email | Email `invalidemail` | Registration rejected; form re-rendered | HTTP 200 | Pass |
| TE-21 | Registration with short password | Password `123` | Registration rejected; form re-rendered | HTTP 200 | Pass |
| TE-22 | Duplicate user registration | Register the same email twice | First request redirects; second is rejected | First HTTP 302; second HTTP 200 | Pass |
| TE-23 | Login with valid credentials | Register a user, then log in with correct email and password | Redirect to dashboard | HTTP 302; redirect location ended in `/dashboard` | Pass |
| TE-24 | Login with incorrect password | Existing email with password `wrong123` | Login rejected; form re-rendered | HTTP 200 | Pass |
| TE-25 | Dashboard authentication | Request `/dashboard` without a logged-in session | Redirect to login | HTTP 302; redirect location ended in `/login` | Pass |
| TE-26 | Decimal age validation | Age `21.5` | HTTP 400; age must be a whole number | HTTP 201; student was created | **Fail** |
| TE-27 | Non-numeric marks validation | Marks `eighty` | HTTP 400; marks must be a number | HTTP 400; validation error returned | Pass |
| TE-28 | Malformed email validation | Email `user@.com` | HTTP 400; malformed email rejected | HTTP 201; student was created | **Fail** |
| TE-29 | Duplicate email during update | Update one student using another student's email | HTTP 409; duplicate email rejected | HTTP 409 | Pass |
| TE-30 | Empty JSON student request | POST `/api/students` with `{}` | HTTP 400; required fields rejected | HTTP 400 | Pass |
| TE-31 | Malformed JSON student request | POST invalid JSON with `Content-Type: application/json` | HTTP 400; request rejected | HTTP 400 | Pass |
| TE-32 | Whitespace-only student name | Name contains only spaces | HTTP 400; name rejected | HTTP 400 | Pass |
| TE-33 | Text age validation | Age `twenty` | HTTP 400; age must be a whole number | HTTP 400; validation error returned | Pass |
| TE-34 | Maximum student name length | Name contains 61 characters | HTTP 400; name length rejected | HTTP 400 | Pass |
| TE-35 | Negative marks validation | Marks `-0.1` | HTTP 400; marks must be between 0 and 100 | HTTP 400 | Pass |

## 4. Evidence

The `evidence/` folder contains screenshots captured during test execution. These screenshots provide visual proof of the testing process and results, including the full pytest summary and the two failed test cases.

## 5. Conclusion

A total of 35 automated functional tests were executed against CampusConnect using pytest. Of these, 33 passed and 2 failed, giving a pass rate of 94.3%. The execution took 2.10 seconds.

The tests covered student validation, age and marks boundaries, duplicate student records, student CRUD operations, search, user registration, login, dashboard authentication, and additional invalid-input cases. The two failed tests identified defects in decimal-age validation and malformed-email validation.