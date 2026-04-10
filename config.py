import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# API base URLs
BASE_URL = os.getenv("BASE_URL")
JSONPLACEHOLDER_URL = os.getenv("JSONPLACEHOLDER_URL")

# Validate all required variables are set before tests run
if not BASE_URL:
    raise ValueError("BASE_URL is not set in .env file")
if not JSONPLACEHOLDER_URL:
    raise ValueError("JSONPLACEHOLDER_URL is not set in .env file")