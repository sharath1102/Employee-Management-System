# Architecture

## MVC Structure

- Models: SQLAlchemy entities in `models/`.
- Views: Bootstrap/Jinja templates in `templates/`.
- Controllers: Flask blueprints in `routes/`.
- Services: Business logic in `services/`.
- Utilities: validation, logging, decorators, and error handling in `utils/`.

## Request Flow

Browser or API client sends a request to Flask. A blueprint route validates authentication and authorization, delegates business logic to a service, persists through SQLAlchemy models, records audit logs for mutations, and returns either a rendered template or JSON response.

## ER Diagram Explanation

Text ER diagram:

```text
roles 1 ---- * users 1 ---- * audit_logs

employees
```

`roles` stores authorization categories such as Admin and User. `users` stores login accounts and references one role. `employees` stores HR records independently from login accounts. `audit_logs` stores a trail of user actions such as registration, login, create, update, and delete.

## Design Decisions

- Flask app factory supports testing and production configuration.
- SQLAlchemy ORM prevents SQL injection through parameterized queries.
- Service classes keep routes small and make business rules testable.
- Flask-WTF protects web forms from CSRF attacks.
- Flask-Login handles session management.
- Admin-only decorators centralize role-based access checks.
- Audit logging improves traceability for employee mutations.
