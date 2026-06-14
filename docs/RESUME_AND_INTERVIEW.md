# Resume Project Description

Employee Management System: Built a production-style Flask and MySQL web application with secure authentication, role-based access control, employee CRUD workflows, REST APIs, dashboard analytics, normalized SQL schema, audit logging, validation, exception handling, and automated tests.

## Resume Bullets

- Developed an end-to-end Employee Management System using Python Flask, MySQL, Bootstrap 5, JavaScript, and REST APIs.
- Implemented secure authentication with password hashing, Flask sessions, CSRF-protected forms, and Admin/User role-based authorization.
- Designed a normalized MySQL schema for users, roles, employees, and audit logs with indexes for search and reporting.
- Built employee CRUD, pagination, search, filtering, and dashboard analytics including department-wise statistics and salary insights.
- Added service-layer business logic, centralized error handling, input validation, logging, and Pytest-based unit/integration tests.

## Interview Explanation

The project follows an MVC-style Flask architecture. Routes act as controllers, templates act as views, SQLAlchemy models represent database entities, and services contain business logic. Authentication uses Flask-Login sessions and Werkzeug password hashing. Admin-only actions are enforced through a reusable decorator. The database is normalized so authentication roles, users, employee records, and audit logs each have clear ownership.

For API design, the system exposes REST endpoints for auth, employee CRUD, search/filtering, and dashboard statistics. For security, ORM queries prevent SQL injection, Flask-WTF protects forms from CSRF, validators reject invalid payloads, and mutating employee operations write audit logs for traceability.
