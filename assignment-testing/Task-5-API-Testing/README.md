# CampusConnect API Testing

## Overview

This folder contains the Postman collection used to test the
CampusConnect REST API. The API was tested locally using Postman against
`http://127.0.0.1:5000`.

## Collection

-   `CampusConnect API Testing_collection.json` --- exported Postman
    collection containing the API requests and automated assertions.

## API Endpoints Tested

  Method   Endpoint               Purpose
  -------- ---------------------- ----------------------------
  GET      `/health`              Check API availability
  GET      `/api/students`        Retrieve all students
  POST     `/api/students`        Create a student
  GET      `/api/students/<id>`   Retrieve a student by ID
  PUT      `/api/students/<id>`   Fully update a student
  PATCH    `/api/students/<id>`   Partially update a student
  DELETE   `/api/students/<id>`   Delete a student

## Test Cases

The collection includes the following 12 test cases:

1.  **TC-API-01 -- Health Check:** verifies that the API returns HTTP
    200 and the expected health message.
2.  **TC-API-02 -- Get All Students:** verifies HTTP 200 and that the
    response is an array.
3.  **TC-API-03 -- Create a Student:** verifies HTTP 201 and checks the
    created student's ID and data.
4.  **TC-API-04 -- Get Student by ID:** verifies HTTP 200 and that the
    returned ID matches the created student.
5.  **TC-API-05 -- Update Student:** verifies HTTP 200 and the updated
    student values.
6.  **TC-API-06 -- Partial Update:** verifies HTTP 200 and confirms that
    the marks are updated while the name remains unchanged.
7.  **TC-API-07 -- Delete Student:** verifies HTTP 200 and the deletion
    confirmation message.
8.  **TC-API-08 -- Student Not Found:** verifies HTTP 404 and the
    not-found error message.
9.  **TC-API-09 -- Duplicate Email:** verifies HTTP 409 and the
    duplicate-email error message.
10. **TC-API-10 -- Invalid Student Data:** verifies HTTP 400 when marks
    are outside the allowed range and checks the validation message.
11. **TC-API-11 -- Missing Required Fields:** verifies HTTP 400 and
    checks that a validation error is returned.
12. **TC-API-12 -- Search Students:** verifies HTTP 200 and that the
    search response is an array.

## Automated Assertions

Postman tests are included in the requests to check expected HTTP status
codes and important response data, such as response types, IDs,
messages, and updated values.

## Execution Results

The Postman Collection Runner was used to execute the collection.

-   Total assertions: **24**
-   Passed: **24**
-   Failed: **0**
-   Errors: **0**
-   Average response time in the recorded run: **5 ms**

All 24 assertions passed in the recorded execution.

## How to Run

1.  Start the CampusConnect Flask application.
2.  Confirm that it is running at `http://127.0.0.1:5000`.
3.  Import `CampusConnect API Testing_collection.json` into Postman.
4.  Open the collection and select **Run**.
5.  Run the requests in collection order so that the create, retrieve,
    update, and delete tests use the student created during the run.
6.  Review the Collection Runner results.


