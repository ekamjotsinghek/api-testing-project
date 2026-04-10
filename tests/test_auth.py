import requests
import pytest
from utils.logger import get_logger
from config import BASE_URL

logger = get_logger("test_auth")

def test_successful_login():
    # Checks if valid credentials return an access token
    logger.info("Starting test: test_successful_login")

    credentials = {
        "username": "emilys",
        "password": "emilyspass"
    }

    response = requests.post(f"{BASE_URL}/auth/login", json=credentials)

    logger.info(f"Response status code: {response.status_code}")
    assert response.status_code == 200

    data = response.json()
    assert "accessToken" in data
    assert "refreshToken" in data
    assert len(data["accessToken"]) > 0
    logger.info(f"PASSED: Login successful, token received for user: {data['username']}")

def test_failed_login():
    # Checks if invalid credentials return 400 error
    logger.info("Starting test: test_failed_login")

    credentials = {
        "username": "wronguser",
        "password": "wrongpassword"
    }

    response = requests.post(f"{BASE_URL}/auth/login", json=credentials)

    logger.info(f"Response status code: {response.status_code}")
    assert response.status_code == 400
    logger.info("PASSED: Failed login correctly returned 400")

def test_access_protected_route_with_token():
    # Checks if a valid token allows access to protected endpoints
    logger.info("Starting test: test_access_protected_route_with_token")

    # Step 1 - Login to get token
    credentials = {
        "username": "emilys",
        "password": "emilyspass"
    }
    login_response = requests.post(f"{BASE_URL}/auth/login", json=credentials)
    token = login_response.json()["accessToken"]
    logger.info("Token received successfully")

    # Step 2 - Use token to access protected route
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(f"{BASE_URL}/auth/me", headers=headers)

    logger.info(f"Response status code: {response.status_code}")
    assert response.status_code == 200

    data = response.json()
    assert data["username"] == "emilys"
    logger.info(f"PASSED: Accessed protected route, user: {data['username']}")

def test_access_protected_route_without_token():
    # Checks if accessing protected route without token returns 401
    logger.info("Starting test: test_access_protected_route_without_token")

    response = requests.get(f"{BASE_URL}/auth/me")

    logger.info(f"Response status code: {response.status_code}")
    assert response.status_code == 401
    logger.info("PASSED: Protected route correctly rejected request without token")

def test_token_contains_correct_user_data():
    # Checks if token response contains all expected user fields
    logger.info("Starting test: test_token_contains_correct_user_data")

    credentials = {
        "username": "emilys",
        "password": "emilyspass"
    }

    response = requests.post(f"{BASE_URL}/auth/login", json=credentials)
    data = response.json()

    assert "id" in data
    assert "username" in data
    assert "email" in data
    assert "firstName" in data
    assert "lastName" in data
    logger.info(f"PASSED: Token response contains all expected user fields")