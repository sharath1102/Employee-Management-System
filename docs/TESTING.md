# Testing Guide

## Test Types

- Unit tests: model methods, password hashing, validators, and service behavior.
- Integration tests: route behavior using Flask test client and in-memory SQLite.
- API tests: JSON request and response coverage for login, employee CRUD, search, and dashboard statistics.

## Run Tests

```bash
pytest -q
pytest --cov=. --cov-report=term-missing
```

## Manual API Testing Examples

```bash
curl -c cookies.txt -X POST http://127.0.0.1:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d "{\"email\":\"admin@example.com\",\"password\":\"Admin@123\"}"

curl -b cookies.txt http://127.0.0.1:5000/api/employees?search=Engineering
```

## Test Scenarios

- User can register with a unique email and username.
- Duplicate registration is rejected.
- User can log in with a valid password.
- Invalid login returns an error.
- Admin can create, update, and delete employees.
- Normal user can view employees but cannot mutate employees.
- Search returns employees by ID, name, email, and department.
- Dashboard statistics match employee data.
- Negative salary and invalid status are rejected.
