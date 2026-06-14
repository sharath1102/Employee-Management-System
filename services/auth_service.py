from extensions import db
from models.role import Role
from models.user import User


class AuthService:
    @staticmethod
    def register_user(username, email, password, role_name="User"):
        username = (username or "").strip()
        email = (email or "").strip().lower()
        if len(username) < 3:
            raise ValueError("Username must be at least 3 characters.")
        if "@" not in email or "." not in email:
            raise ValueError("A valid email address is required.")
        if not password or len(password) < 8:
            raise ValueError("Password must be at least 8 characters.")

        role = Role.query.filter_by(name=role_name).first()
        if not role:
            raise ValueError("Invalid role selected.")

        if User.query.filter((User.email == email) | (User.username == username)).first():
            raise ValueError("A user with that username or email already exists.")

        user = User(username=username, email=email, role=role)
        user.set_password(password)
        db.session.add(user)
        return user

    @staticmethod
    def authenticate(email, password):
        user = User.query.filter_by(email=email).first()
        if not user or not user.check_password(password) or not user.is_active:
            return None
        return user
