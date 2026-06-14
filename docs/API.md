# REST API Documentation

Base URL: `http://127.0.0.1:5000/api`

The API uses Flask session authentication. Log in first, then reuse the returned session cookie for protected endpoints. Browser forms are CSRF-protected; JSON API endpoints are exempted so script and Postman clients can call them directly.

## Authentication

### Register

`POST /auth/register`

Request:

```json
{
  "username": "admin2",
  "email": "admin2@example.com",
  "password": "Admin@123",
  "role": "Admin"
}
```

Response `201`:

```json
{
  "message": "Registration successful",
  "user": {
    "id": 3,
    "username": "admin2",
    "email": "admin2@example.com",
    "role": "Admin",
    "created_at": "2026-06-13T10:00:00"
  }
}
```

### Login

`POST /auth/login`

```json
{
  "email": "admin@example.com",
  "password": "Admin@123"
}
```

Response `200`:

```json
{
  "message": "Login successful",
  "user": {
    "id": 1,
    "username": "admin",
    "email": "admin@example.com",
    "role": "Admin",
    "created_at": "2026-06-13T10:00:00"
  }
}
```

### Logout

`POST /auth/logout`

Response `200`:

```json
{ "message": "Logout successful" }
```

## Employees

### List, Search, and Filter

`GET /employees?page=1&per_page=10&search=asha&department=Engineering&status=Active`

Response `200`:

```json
{
  "data": [
    {
      "id": 1,
      "first_name": "Asha",
      "last_name": "Raman",
      "full_name": "Asha Raman",
      "email": "asha.raman@example.com",
      "phone_number": "+91 98765 10001",
      "department": "Engineering",
      "designation": "Backend Engineer",
      "date_of_joining": "2022-04-11",
      "salary": 1450000.0,
      "status": "Active"
    }
  ],
  "meta": { "page": 1, "per_page": 10, "total": 1, "pages": 1 }
}
```

### Create Employee

`POST /employees` requires Admin.

```json
{
  "first_name": "Sam",
  "last_name": "Wilson",
  "email": "sam.wilson@example.com",
  "phone_number": "+1 555 0101",
  "department": "Engineering",
  "designation": "Software Engineer",
  "date_of_joining": "2026-06-01",
  "salary": 125000,
  "status": "Active"
}
```

Response `201`:

```json
{
  "message": "Employee created",
  "data": { "id": 7, "full_name": "Sam Wilson", "department": "Engineering" }
}
```

### Get Employee

`GET /employees/{id}`

### Update Employee

`PATCH /employees/{id}` requires Admin.

```json
{ "department": "Product", "status": "Active" }
```

### Delete Employee

`DELETE /employees/{id}` requires Admin.

Response:

```json
{ "message": "Employee deleted" }
```

## Dashboard

`GET /dashboard/stats`

Response:

```json
{
  "data": {
    "total_employees": 6,
    "active_employees": 5,
    "inactive_employees": 1,
    "highest_salary_employee": { "id": 5, "full_name": "Priya Nair" },
    "average_salary": 1280000.0,
    "department_statistics": [
      {
        "department": "Engineering",
        "employee_count": 2,
        "average_salary": 1385000.0,
        "total_salary": 2770000.0
      }
    ]
  }
}
```
