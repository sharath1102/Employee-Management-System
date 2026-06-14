def login(client, email="admin@example.com", password="Admin@123"):
    return client.post("/api/auth/login", json={"email": email, "password": password})


def test_list_employees_supports_search(client):
    login(client)
    response = client.get("/api/employees?search=Asha")

    payload = response.get_json()
    assert response.status_code == 200
    assert payload["meta"]["total"] == 1
    assert payload["data"][0]["department"] == "Engineering"


def test_admin_can_create_update_and_delete_employee(client):
    login(client)
    create_response = client.post(
        "/api/employees",
        json={
            "first_name": "Sam",
            "last_name": "Wilson",
            "email": "sam.wilson@example.com",
            "phone_number": "+1 555 0101",
            "department": "Product",
            "designation": "Product Engineer",
            "date_of_joining": "2026-06-01",
            "salary": 125000,
            "status": "Active",
        },
    )

    assert create_response.status_code == 201
    employee_id = create_response.get_json()["data"]["id"]

    update_response = client.patch(
        f"/api/employees/{employee_id}",
        json={"status": "Inactive", "department": "Engineering"},
    )
    assert update_response.status_code == 200
    assert update_response.get_json()["data"]["status"] == "Inactive"

    delete_response = client.delete(f"/api/employees/{employee_id}")
    assert delete_response.status_code == 200


def test_user_cannot_create_employee(client):
    login(client, "viewer@example.com", "User@1234")
    response = client.post(
        "/api/employees",
        json={
            "first_name": "Read",
            "last_name": "Only",
            "email": "readonly@example.com",
            "phone_number": "+1 555 0102",
            "department": "Finance",
            "designation": "Analyst",
            "date_of_joining": "2026-06-01",
            "salary": 95000,
            "status": "Active",
        },
    )

    assert response.status_code == 403


def test_dashboard_stats(client):
    login(client)
    response = client.get("/api/dashboard/stats")

    assert response.status_code == 200
    data = response.get_json()["data"]
    assert data["total_employees"] == 1
    assert data["active_employees"] == 1
    assert data["department_statistics"][0]["department"] == "Engineering"
