# API Testing Project

A professional API testing suite built with Python and Requests,
designed to validate REST API endpoints using industry-standard
QA practices including status code validation, response body
verification, schema validation, authentication testing, and
environment variable management.

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.14 | Programming language |
| Requests | HTTP library for API calls |
| Pytest | Test framework |
| Pytest-HTML | HTML report generation |
| JSONSchema | Response schema validation |
| Python-dotenv | Environment variable management |
| GitHub Actions | CI/CD pipeline |
| Git & GitHub | Version control |

## 📁 Project Structure

api-testing-project/
├── .github/
│   └── workflows/
│       └── run_tests.yml   # CI/CD pipeline configuration
├── tests/
│   ├── test_posts.py       # Post endpoint tests
│   ├── test_users.py       # User endpoint tests
│   ├── test_comments.py    # Comment endpoint tests
│   └── test_auth.py        # Authentication tests
├── utils/
│   ├── init.py         # Package initializer
│   └── logger.py           # Logging utility
├── reports/                # Auto-generated HTML test reports
├── logs/                   # Auto-generated test run logs
├── .env.example            # Environment variable template
├── .gitignore              # Git ignore rules
├── config.py               # Environment configuration
├── requirements.txt        # Project dependencies
└── README.md               # Project documentation

## ⚙️ Installation

1. Clone the repository
```
git clone https://github.com/ekamjotsinghek/api-testing-project.git
```
2. Navigate into the project folder
```
cd api-testing-project
```
3. Install dependencies
```
pip install -r requirements.txt
```
4. Set up environment variables
```
cp .env.example .env
```
Then fill in your values in the `.env` file.

## ▶️ Running the Tests

Run all tests with HTML report:
```
python -m pytest tests/ -v --html=reports/report.html --self-contained-html
```

## 🌐 APIs Under Test

| API | Base URL | Purpose |
|-----|----------|---------|
| JSONPlaceholder | jsonplaceholder.typicode.com | Posts, Users, Comments |
| DummyJSON | dummyjson.com | Authentication, JWT tokens |

## 🧪 Test Cases

### Posts Tests
| Test Case | Method | Expected Result |
|-----------|--------|-----------------|
| test_get_single_post | GET | Status 200, correct fields, valid schema |
| test_get_all_posts | GET | Status 200, 100 posts, valid schema |
| test_create_post | POST | Status 201, post created |
| test_update_post | PUT | Status 200, post updated, valid schema |
| test_delete_post | DELETE | Status 200, post deleted |
| test_get_invalid_post | GET | Status 404 |

### Users Tests
| Test Case | Method | Expected Result |
|-----------|--------|-----------------|
| test_get_all_users | GET | Status 200, 10 users, valid schema |
| test_get_single_user | GET | Status 200, correct fields, valid schema |
| test_get_invalid_user | GET | Status 404 |
| test_get_user_posts | GET | Status 200, posts belong to user |

### Comments Tests
| Test Case | Method | Expected Result |
|-----------|--------|-----------------|
| test_get_all_comments | GET | Status 200, 500 comments |
| test_get_single_comment | GET | Status 200, correct fields |
| test_get_comments_for_post | GET | Status 200, comments belong to post |
| test_get_invalid_comment | GET | Status 404 |

### Auth Tests
| Test Case | Method | Expected Result |
|-----------|--------|-----------------|
| test_successful_login | POST | Status 200, JWT token returned |
| test_failed_login | POST | Status 400, error returned |
| test_access_protected_route_with_token | GET | Status 200, user data returned |
| test_access_protected_route_without_token | GET | Status 401, unauthorized |
| test_token_contains_correct_user_data | POST | All user fields present |

## 🔒 Security

- API credentials stored in `.env` file — never committed to GitHub
- `.env.example` provided as a safe template for contributors
- GitHub Actions uses encrypted secrets for CI/CD pipeline
- No hardcoded credentials anywhere in the codebase

## ✨ Key Features

- **Full CRUD Coverage** — Tests GET, POST, PUT, DELETE methods
- **Authentication Testing** — JWT token login, protected routes, unauthorized access
- **Schema Validation** — Validates response structure and data types
- **Environment Variables** — Secure credential management with dotenv
- **Positive & Negative Testing** — Valid and invalid request scenarios
- **Logging System** — Detailed test execution logs with timestamps
- **CI/CD Pipeline** — Automated testing on every GitHub push

## 👤 Author

**Ekamjot Singh**  
📧 ekamjotsingh2004.ek@gmail.com  
🔗 [GitHub](https://github.com/ekamjotsinghek)
