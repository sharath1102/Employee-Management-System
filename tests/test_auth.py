from models.user import User


def test_user_password_hashing(app):
    with app.app_context():
        user = User.query.filter_by(email="admin@example.com").first()
        assert user.password_hash != "Admin@123"
        assert user.check_password("Admin@123")
        assert not user.check_password("wrong-password")


def test_api_login_success(client):
    response = client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "Admin@123"},
    )

    assert response.status_code == 200
    assert response.get_json()["user"]["role"] == "Admin"


def test_api_login_rejects_invalid_password(client):
    response = client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "bad"},
    )

    assert response.status_code == 401


def test_api_register_rejects_duplicate_email(client):
    response = client.post(
        "/api/auth/register",
        json={
            "username": "another",
            "email": "admin@example.com",
            "password": "Admin@123",
            "role": "User",
        },
    )

    assert response.status_code == 400
