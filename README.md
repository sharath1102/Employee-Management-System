# Employee Management System

A production-style Employee Management System built with Python Flask, MySQL, Bootstrap 5, JavaScript, and REST APIs. The project demonstrates authentication, role-based access control, employee CRUD, search, pagination, dashboard analytics, normalized SQL design, audit logging, validation, testing, and clean software engineering practices.

## Features

- User registration, login, logout, password hashing, and session management
- Admin/User role-based access control
- Add, update, delete, view, search, and paginate employees
- Employee fields: auto-generated ID, name, email, phone, department, designation, joining date, salary, and status
- Dashboard metrics: total employees, active/inactive count, average salary, highest salary employee, and department-wise statistics
- REST APIs for authentication, employee CRUD, filtering, and dashboard data
- MySQL schema with roles, users, employees, and audit logs
- CSRF-protected web forms, input validation, SQL injection prevention through SQLAlchemy ORM, centralized error handling, and logging
- Pytest unit and integration tests

## Tech Stack

- Backend: Python Flask
- Database: MySQL
- ORM: SQLAlchemy
- Frontend: HTML5, CSS3, Bootstrap 5, JavaScript
- Authentication: Flask-Login, Werkzeug password hashing
- Forms/Security: Flask-WTF CSRF protection
- Testing: Pytest
- Version Control: Git

## Project Structure

```text
EmployeeManagementSystem/
├── app.py
├── config.py
├── extensions.py
├── requirements.txt
├── README.md
├── .env.example
├── forms/
├── models/
├── routes/
├── services/
├── templates/
├── static/
├── database/
├── docs/
├── tests/
└── utils/
```

## Architecture

The project follows an MVC-inspired Flask architecture:

- Models: `models/` contains SQLAlchemy database models.
- Views: `templates/` contains Bootstrap/Jinja UI pages.
- Controllers: `routes/` contains Flask blueprints for web and API endpoints.
- Services: `services/` contains reusable business logic.
- Utilities: `utils/` contains decorators, validators, error handlers, and logging setup.

Request flow: client request -> Flask blueprint -> validation/auth checks -> service layer -> SQLAlchemy model/database -> template or JSON response.

## Database Setup

Create a MySQL database and load the schema:

```bash
mysql -u root -p < database/schema.sql
mysql -u root -p employee_management < database/sample_data.sql
```

Copy `.env.example` to `.env` and update database credentials:

```bash
cp .env.example .env
```

For Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

On macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run the Application

```bash
flask --app app run --debug
```

Open:

```text
http://127.0.0.1:5000
```

Sample users from `database/sample_data.sql`:

```text
admin@example.com / Admin@123
viewer@example.com / Admin@123
```

## REST API Summary

- `POST /api/auth/register`
- `POST /api/auth/login`
- `POST /api/auth/logout`
- `GET /api/employees`
- `POST /api/employees`
- `GET /api/employees/<id>`
- `PATCH /api/employees/<id>`
- `DELETE /api/employees/<id>`
- `GET /api/dashboard/stats`

Full request and response examples are in [docs/API.md](docs/API.md).

## Run Tests

```bash
pytest -q
```

Coverage:

```bash
pytest --cov=. --cov-report=term-missing
```

## Deployment Notes

- Set `FLASK_ENV=production`.
- Use a long random `SECRET_KEY` and `WTF_CSRF_SECRET_KEY`.
- Use a managed MySQL instance or provisioned MySQL server.
- Run behind a production WSGI server such as Gunicorn or uWSGI.
- Serve static files through the web server or platform CDN.
- Enable HTTPS so secure cookies are protected in transit.
- Configure database backups and log rotation.

Example production command:

```bash
gunicorn "app:create_app('production')" --bind 0.0.0.0:8000
```

## Security Highlights

- Passwords are hashed with Werkzeug.
- Session authentication is managed by Flask-Login.
- Web forms are CSRF protected by Flask-WTF; JSON APIs are kept script-friendly and should be served over HTTPS.
- Admin-only routes use a reusable authorization decorator.
- SQLAlchemy ORM avoids string-built SQL queries.
- Validation rejects malformed employee payloads.
- Audit logs track important user and employee actions.

## Resume Description

Built an end-to-end Employee Management System using Python Flask, MySQL, Bootstrap, and REST APIs with secure authentication, role-based authorization, employee CRUD, dashboard analytics, normalized schema design, audit logging, validation, exception handling, and automated tests.

More resume and interview notes are available in [docs/RESUME_AND_INTERVIEW.md](docs/RESUME_AND_INTERVIEW.md).
