import requests
import pytest
from jsonschema import validate
from utils.logger import get_logger
from config import JSONPLACEHOLDER_URL as BASE_URL

logger = get_logger("test_posts")

# Schema defining expected structure of a single post
POST_SCHEMA = {
    "type": "object",
    "properties": {
        "id":     {"type": "integer"},
        "userId": {"type": "integer"},
        "title":  {"type": "string"},
        "body":   {"type": "string"}
    },
    "required": ["id", "userId", "title", "body"]
}

def test_get_single_post():
    # Checks if we can retrieve a single post with correct data and structure
    logger.info("Starting test: test_get_single_post")
    response = requests.get(f"{BASE_URL}/posts/1")
    logger.info(f"Response status code: {response.status_code}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert data["userId"] == 1
    assert "title" in data
    assert "body" in data
    validate(instance=data, schema=POST_SCHEMA)
    logger.info("PASSED: Response contains correct fields, values and schema")

def test_get_all_posts():
    # Checks if we can retrieve all posts and get the correct count
    logger.info("Starting test: test_get_all_posts")
    response = requests.get(f"{BASE_URL}/posts")
    logger.info(f"Response status code: {response.status_code}")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 100
    # Validate schema of first post in list
    validate(instance=data[0], schema=POST_SCHEMA)
    logger.info(f"PASSED: Retrieved {len(data)} posts with valid schema")

def test_create_post():
    # Checks if we can create a new post successfully
    logger.info("Starting test: test_create_post")
    new_post = {
        "userId": 1,
        "title": "QA Automation Test Post",
        "body": "This post was created by an automated test"
    }
    response = requests.post(f"{BASE_URL}/posts", json=new_post)
    logger.info(f"Response status code: {response.status_code}")
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "QA Automation Test Post"
    assert data["userId"] == 1
    assert "id" in data
    logger.info(f"PASSED: New post created with id: {data['id']}")

def test_update_post():
    # Checks if we can update an existing post successfully
    logger.info("Starting test: test_update_post")
    updated_post = {
        "userId": 1,
        "id": 1,
        "title": "Updated Title by QA Test",
        "body": "This post was updated by an automated test"
    }
    response = requests.put(f"{BASE_URL}/posts/1", json=updated_post)
    logger.info(f"Response status code: {response.status_code}")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title by QA Test"
    validate(instance=data, schema=POST_SCHEMA)
    logger.info("PASSED: Post updated successfully with valid schema")

def test_delete_post():
    # Checks if we can delete a post successfully
    logger.info("Starting test: test_delete_post")
    response = requests.delete(f"{BASE_URL}/posts/1")
    logger.info(f"Response status code: {response.status_code}")
    assert response.status_code == 200
    logger.info("PASSED: Post deleted successfully")

def test_get_invalid_post():
    # Checks if requesting a non-existent post returns 404
    logger.info("Starting test: test_get_invalid_post")
    response = requests.get(f"{BASE_URL}/posts/99999")
    logger.info(f"Response status code: {response.status_code}")
    assert response.status_code == 404
    logger.info("PASSED: Non-existent post correctly returned 404")