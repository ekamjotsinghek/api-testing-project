import requests
import pytest
from jsonschema import validate
from utils.logger import get_logger
from config import JSONPLACEHOLDER_URL as BASE_URL

logger = get_logger("test_users")

# Schema defining expected structure of a single user
USER_SCHEMA = {
    "type": "object",
    "properties": {
        "id":       {"type": "integer"},
        "name":     {"type": "string"},
        "username": {"type": "string"},
        "email":    {"type": "string"},
        "phone":    {"type": "string"},
        "website":  {"type": "string"}
    },
    "required": ["id", "name", "username", "email"]
}

def test_get_all_users():
    # Checks if we can retrieve all users
    logger.info("Starting test: test_get_all_users")
    response = requests.get(f"{BASE_URL}/users")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 10
    validate(instance=data[0], schema=USER_SCHEMA)
    logger.info(f"PASSED: Retrieved {len(data)} users with valid schema")

def test_get_single_user():
    # Checks if we can retrieve a single user with correct fields and schema
    logger.info("Starting test: test_get_single_user")
    response = requests.get(f"{BASE_URL}/users/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "name" in data
    assert "email" in data
    assert "username" in data
    validate(instance=data, schema=USER_SCHEMA)
    logger.info(f"PASSED: Retrieved user: {data['name']} with valid schema")

def test_get_invalid_user():
    # Checks if requesting non-existent user returns 404
    logger.info("Starting test: test_get_invalid_user")
    response = requests.get(f"{BASE_URL}/users/99999")
    assert response.status_code == 404
    logger.info("PASSED: Non-existent user correctly returned 404")

def test_get_user_posts():
    # Checks if we can retrieve all posts for a specific user
    logger.info("Starting test: test_get_user_posts")
    response = requests.get(f"{BASE_URL}/users/1/posts")
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    for post in data:
        assert post["userId"] == 1
    logger.info(f"PASSED: Retrieved {len(data)} posts for user 1")