import sys
from pathlib import Path

import pytest

# Locate the CampusConnect application.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
APP_FOLDER = PROJECT_ROOT / "application-campusconnect"
sys.path.insert(0, str(APP_FOLDER))

import app as campus_app


@pytest.fixture()
def client(tmp_path, monkeypatch):
    """Use an isolated database for every test."""
    test_database = tmp_path / "test_campusconnect.db"
    monkeypatch.setattr(campus_app, "DATABASE", test_database)
    campus_app.init_db()

    campus_app.app.config.update(
        TESTING=True,
        SECRET_KEY="test-secret-key",
    )

    with campus_app.app.test_client() as test_client:
        yield test_client


def valid_student(**overrides):
    data = {
        "name": "Test Student",
        "email": "test.student@example.com",
        "age": 21,
        "department": "Software Engineering",
        "marks": 85,
        "status": "Active",
    }
    data.update(overrides)
    return data


def add_student(client, **overrides):
    return client.post(
        "/api/students",
        json=valid_student(**overrides),
    )


# Equivalence Partitioning and Boundary Value Analysis

def test_ep_valid_student_is_created(client):
    response = add_student(client)
    assert response.status_code == 201
    assert response.get_json()["name"] == "Test Student"


def test_ep_invalid_email_is_rejected(client):
    response = add_student(client, email="invalid-email")
    assert response.status_code == 400
    assert "valid email" in response.get_json()["error"].lower()


def test_ep_missing_department_is_rejected(client):
    response = add_student(client, department="")
    assert response.status_code == 400
    assert "department" in response.get_json()["error"].lower()


def test_bva_age_below_minimum_is_rejected(client):
    response = add_student(client, age=15)
    assert response.status_code == 400


def test_bva_age_minimum_is_accepted(client):
    response = add_student(client, age=16)
    assert response.status_code == 201


def test_bva_age_maximum_is_accepted(client):
    response = add_student(client, age=100)
    assert response.status_code == 201


def test_bva_age_above_maximum_is_rejected(client):
    response = add_student(client, age=101)
    assert response.status_code == 400


def test_bva_marks_zero_is_accepted(client):
    response = add_student(client, marks=0)
    assert response.status_code == 201


def test_bva_marks_hundred_is_accepted(client):
    response = add_student(client, marks=100)
    assert response.status_code == 201


def test_bva_marks_above_maximum_is_rejected(client):
    response = add_student(client, marks=100.1)
    assert response.status_code == 400


# Decision Table / Error Guessing

def test_duplicate_student_email_is_rejected(client):
    first = add_student(client)
    assert first.status_code == 201

    second = add_student(client, name="Another Student")
    assert second.status_code == 409


def test_invalid_status_is_rejected(client):
    response = add_student(client, status="Pending")
    assert response.status_code == 400


# State Transition / Scenario-Based API behaviour

def test_student_can_be_created_then_retrieved(client):
    created = add_student(client)
    assert created.status_code == 201

    student_id = created.get_json()["id"]
    retrieved = client.get(f"/api/students/{student_id}")

    assert retrieved.status_code == 200
    assert retrieved.get_json()["email"] == "test.student@example.com"


def test_student_can_be_updated(client):
    created = add_student(client)
    student_id = created.get_json()["id"]

    updated = client.put(
        f"/api/students/{student_id}",
        json={"name": "Updated Student"},
    )

    assert updated.status_code == 200
    assert updated.get_json()["name"] == "Updated Student"


def test_student_can_be_deleted(client):
    created = add_student(client)
    student_id = created.get_json()["id"]

    deleted = client.delete(f"/api/students/{student_id}")
    retrieved = client.get(f"/api/students/{student_id}")

    assert deleted.status_code == 200
    assert retrieved.status_code == 404


def test_nonexistent_student_returns_not_found(client):
    response = client.get("/api/students/99999")
    assert response.status_code == 404


def test_student_search_returns_matching_record(client):
    add_student(client, name="Searchable Student")
    response = client.get("/api/students?q=Searchable")

    assert response.status_code == 200
    assert any(
        student["name"] == "Searchable Student"
        for student in response.get_json()
    )

# Registration Testing

def test_registration_with_valid_details(client):
    response = client.post("/register", data={
        "name": "Test User",
        "email": "newuser@example.com",
        "password": "secure123"
    })
    assert response.status_code == 302
    assert response.location.endswith("/login")


def test_registration_with_short_name_is_rejected(client):
    response = client.post("/register", data={
        "name": "A",
        "email": "user@example.com",
        "password": "secure123"
    })
    assert response.status_code == 200


def test_registration_with_invalid_email_is_rejected(client):
    response = client.post("/register", data={
        "name": "Test User",
        "email": "invalidemail",
        "password": "secure123"
    })
    assert response.status_code == 200


def test_registration_with_short_password_is_rejected(client):
    response = client.post("/register", data={
        "name": "Test User",
        "email": "user@example.com",
        "password": "123"
    })
    assert response.status_code == 200


def test_duplicate_user_registration_is_rejected(client):
    user_data = {
        "name": "Test User",
        "email": "duplicate@example.com",
        "password": "secure123"
    }
    first = client.post("/register", data=user_data)
    second = client.post("/register", data=user_data)

    assert first.status_code == 302
    assert second.status_code == 200


# Login Testing

def test_login_with_valid_credentials(client):
    client.post("/register", data={
        "name": "Test User",
        "email": "login@example.com",
        "password": "secure123"
    })
    response = client.post("/login", data={
        "email": "login@example.com",
        "password": "secure123"
    })

    assert response.status_code == 302
    assert response.location.endswith("/dashboard")


def test_login_with_wrong_password_is_rejected(client):
    client.post("/register", data={
        "name": "Test User",
        "email": "login@example.com",
        "password": "secure123"
    })
    response = client.post("/login", data={
        "email": "login@example.com",
        "password": "wrong123"
    })

    assert response.status_code == 200


# Authentication Testing

def test_dashboard_requires_login(client):
    response = client.get("/dashboard")

    assert response.status_code == 302
    assert response.location.endswith("/login")

# Additional Exploratory Testing

def test_decimal_age_is_rejected(client):
    response = add_student(client, age=21.5)
    assert response.status_code == 400
    assert "whole number" in response.get_json()["error"].lower()

def test_non_numeric_marks_are_rejected(client):
    response = add_student(client, marks="eighty")
    assert response.status_code == 400
    assert "marks must be a number" in response.get_json()["error"].lower()

def test_malformed_email_is_rejected(client):
    response = add_student(client, email="user@.com")
    assert response.status_code == 400

def test_duplicate_email_during_update_is_rejected(client):
    first = add_student(client, email="first@example.com")
    second = add_student(
        client,
        name="Second Student",
        email="second@example.com"
    )

    first_id = first.get_json()["id"]

    response = client.put(
        f"/api/students/{first_id}",
        json={"email": "second@example.com"}
    )

    assert response.status_code == 409

def test_empty_json_student_request_is_rejected(client):
    response = client.post("/api/students", json={})
    assert response.status_code == 400

def test_malformed_json_request_is_rejected(client):
    response = client.post(
        "/api/students",
        data='{"name": "Test Student"',
        content_type="application/json"
    )
    assert response.status_code == 400

def test_whitespace_only_name_is_rejected(client):
    response = add_student(client, name="   ")
    assert response.status_code == 400

def test_text_age_is_rejected(client):
    response = add_student(client, age="twenty")
    assert response.status_code == 400
    assert "whole number" in response.get_json()["error"].lower()

def test_name_exceeding_maximum_length_is_rejected(client):
    response = add_student(client, name="A" * 61)
    assert response.status_code == 400

def test_negative_marks_are_rejected(client):
    response = add_student(client, marks=-0.1)
    assert response.status_code == 400
