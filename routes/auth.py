from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_user, logout_user

from extensions import db
from forms.auth_forms import LoginForm, RegisterForm
from services.audit_service import AuditService
from services.auth_service import AuthService

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        try:
            user = AuthService.register_user(
                form.username.data.strip(),
                form.email.data.strip().lower(),
                form.password.data,
                form.role.data,
            )
            db.session.flush()
            AuditService.record("REGISTER", "User", user.id, f"Registered {user.email}")
            db.session.commit()
            flash("Registration successful. Please log in.", "success")
            return redirect(url_for("auth.login"))
        except ValueError as exc:
            db.session.rollback()
            flash(str(exc), "danger")
    return render_template("auth/register.html", form=form)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = AuthService.authenticate(form.email.data.strip().lower(), form.password.data)
        if user:
            login_user(user)
            AuditService.record("LOGIN", "User", user.id, f"Logged in {user.email}")
            db.session.commit()
            next_page = request.args.get("next")
            return redirect(next_page or url_for("dashboard.dashboard"))
        flash("Invalid email or password.", "danger")
    return render_template("auth/login.html", form=form)


@auth_bp.route("/logout")
def logout():
    if hasattr(request, "remote_addr"):
        AuditService.record("LOGOUT", "User", None, "User logged out")
        db.session.commit()
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("index"))
