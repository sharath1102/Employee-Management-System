import os

from flask import Flask, current_app, jsonify, render_template
from flask_wtf import CSRFProtect
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from config import config_by_name
from extensions import db, login_manager
from routes.auth import auth_bp
from routes.dashboard import dashboard_bp
from routes.employees import employees_bp
from routes.api import api_bp
from utils.errors import register_error_handlers
from utils.logging_config import configure_logging

csrf = CSRFProtect()


def _check_database_health():
    try:
        with db.engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {"status": "ok", "dialect": db.engine.dialect.name}
    except Exception as exc:  # pragma: no cover - exercised via regression test
        return {"status": "error", "error": f"{exc.__class__.__name__}: {exc}"}


def _check_configuration_health():
    issues = []
    warnings = []

    secret_key = current_app.config.get("SECRET_KEY")
    if not secret_key or secret_key == "change-this-secret-key":
        issues.append("SECRET_KEY is using the default placeholder value")

    csrf_secret = current_app.config.get("WTF_CSRF_SECRET_KEY")
    if not csrf_secret or csrf_secret == secret_key:
        warnings.append("WTF_CSRF_SECRET_KEY is not separately configured")

    db_uri = current_app.config.get("SQLALCHEMY_DATABASE_URI", "")
    if not db_uri:
        issues.append("SQLALCHEMY_DATABASE_URI is missing")
    elif db_uri.startswith("mysql") and os.getenv("DB_HOST") in {None, "", "localhost"}:
        warnings.append("MySQL defaults are being used; verify DB_HOST and DB_NAME")

    return {
        "status": "ok" if not issues else "error",
        "issues": issues,
        "warnings": warnings,
    }


def create_app(config_name="development"):
    app = Flask(__name__)
    app.config.from_object(config_by_name[config_name])

    configure_logging(app)
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)
    csrf.exempt(api_bp)

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(employees_bp)
    app.register_blueprint(api_bp, url_prefix="/api")
    register_error_handlers(app)

    @app.route("/health")
    @app.route("/health/live")
    def health_check():
        return jsonify({
            "status": "ok",
            "service": "Employee Management System",
            "checks": {
                "database": _check_database_health(),
                "configuration": _check_configuration_health(),
            },
        })

    @app.route("/health/ready")
    def health_ready():
        database = _check_database_health()
        configuration = _check_configuration_health()
        is_ready = database["status"] == "ok" and configuration["status"] == "ok"
        payload = {
            "status": "ready" if is_ready else "not-ready",
            "service": "Employee Management System",
            "checks": {
                "database": database,
                "configuration": configuration,
            },
        }
        return jsonify(payload), (200 if is_ready else 503)

    @app.route("/")
    def index():
        return render_template("index.html")

    return app


if __name__ == "__main__":
    application = create_app()
    application.run()
