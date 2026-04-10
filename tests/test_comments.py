import requests
import pytest
from utils.logger import get_logger
from config import JSONPLACEHOLDER_URL as BASE_URL

logger = get_logger("test_comments")

def test_get_all_comments():
    # Checks if we can retrieve all comments
    logger.info("Starting test: test_get_all_comments")
    response = requests.get(f"{BASE_URL}/comments")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 500
    logger.info(f"PASSED: Retrieved {len(data)} comments successfully")

def test_get_single_comment():
    # Checks if we can retrieve a single comment with correct fields
    logger.info("Starting test: test_get_single_comment")
    response = requests.get(f"{BASE_URL}/comments/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "email" in data
    assert "body" in data
    assert "postId" in data
    logger.info("PASSED: Comment contains correct fields")

def test_get_comments_for_post():
    # Checks if we can retrieve all comments for a specific post
    logger.info("Starting test: test_get_comments_for_post")
    response = requests.get(f"{BASE_URL}/posts/1/comments")
    assert response.status_code == 200
    data = response.json()
    assert len(data) > 0
    for comment in data:
        assert comment["postId"] == 1
    logger.info(f"PASSED: Retrieved {len(data)} comments for post 1")

def test_get_invalid_comment():
    # Checks if requesting non-existent comment returns 404
    logger.info("Starting test: test_get_invalid_comment")
    response = requests.get(f"{BASE_URL}/comments/99999")
    assert response.status_code == 404
    logger.info("PASSED: Non-existent comment correctly returned 404")