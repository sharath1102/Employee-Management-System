import pytest
from datetime import date

from app import create_app
from extensions import db
from models.employee import Employee
from models.role import Role
from models.user import User


@pytest.fixture()
def app():
    app = create_app("testing")
    with app.app_context():
        db.create_all()
        admin_role = Role(name="Admin", description="Administrator")
        user_role = Role(name="User", description="Standard user")
        db.session.add_all([admin_role, user_role])

        admin = User(username="admin", email="admin@example.com", role=admin_role)
        admin.set_password("Admin@123")
        user = User(username="viewer", email="viewer@example.com", role=user_role)
        user.set_password("User@1234")
        employee = Employee(
            first_name="Asha",
            last_name="Raman",
            email="asha.raman@example.com",
            phone_number="+91 98765 10001",
            department="Engineering",
            designation="Backend Engineer",
            date_of_joining=date(2022, 4, 11),
            salary=1450000,
            status="Active",
        )
        db.session.add_all([admin, user, employee])
        db.session.commit()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture()
def client(app):
    return app.test_client()
