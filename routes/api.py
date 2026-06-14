from flask import Blueprint, jsonify, request
from flask_login import login_required, login_user, logout_user

from extensions import db
from models.employee import Employee
from services.auth_service import AuthService
from services.dashboard_service import DashboardService
from services.employee_service import EmployeeService
from utils.decorators import admin_required
from utils.validators import employee_payload_from_json

api_bp = Blueprint("api", __name__)


@api_bp.route("/auth/register", methods=["POST"])
def api_register():
    payload = request.get_json(silent=True) or {}
    try:
        user = AuthService.register_user(
            username=str(payload.get("username", "")).strip(),
            email=str(payload.get("email", "")).strip().lower(),
            password=payload.get("password", ""),
            role_name=payload.get("role", "User"),
        )
        db.session.commit()
        return jsonify({"message": "Registration successful", "user": user.to_dict()}), 201
    except ValueError as exc:
        db.session.rollback()
        return jsonify({"error": {"message": str(exc)}}), 400


@api_bp.route("/auth/login", methods=["POST"])
def api_login():
    payload = request.get_json(silent=True) or {}
    user = AuthService.authenticate(payload.get("email", "").lower(), payload.get("password", ""))
    if not user:
        return jsonify({"error": {"message": "Invalid credentials"}}), 401
    login_user(user)
    return jsonify({"message": "Login successful", "user": user.to_dict()})


@api_bp.route("/auth/logout", methods=["POST"])
@login_required
def api_logout():
    logout_user()
    return jsonify({"message": "Logout successful"})


@api_bp.route("/employees", methods=["GET"])
@login_required
def api_employees():
    page = request.args.get("page", 1, type=int)
    per_page = min(request.args.get("per_page", 10, type=int), 100)
    pagination = EmployeeService.get_paginated(
        search=request.args.get("search"),
        department=request.args.get("department"),
        status=request.args.get("status"),
        page=page,
        per_page=per_page,
    )
    return jsonify(
        {
            "data": [employee.to_dict() for employee in pagination.items],
            "meta": {
                "page": pagination.page,
                "per_page": pagination.per_page,
                "total": pagination.total,
                "pages": pagination.pages,
            },
        }
    )


@api_bp.route("/employees/<int:employee_id>", methods=["GET"])
@login_required
def api_employee_detail(employee_id):
    employee = db.get_or_404(Employee, employee_id)
    return jsonify({"data": employee.to_dict()})


@api_bp.route("/employees", methods=["POST"])
@admin_required
def api_create_employee():
    try:
        data = employee_payload_from_json(request.get_json(silent=True))
        employee = EmployeeService.create(data)
        db.session.commit()
        return jsonify({"message": "Employee created", "data": employee.to_dict()}), 201
    except ValueError as exc:
        db.session.rollback()
        return jsonify({"error": {"message": str(exc)}}), 400


@api_bp.route("/employees/<int:employee_id>", methods=["PUT", "PATCH"])
@admin_required
def api_update_employee(employee_id):
    employee = db.get_or_404(Employee, employee_id)
    try:
        data = employee_payload_from_json(request.get_json(silent=True), partial=True)
        EmployeeService.update(employee, data)
        db.session.commit()
        return jsonify({"message": "Employee updated", "data": employee.to_dict()})
    except ValueError as exc:
        db.session.rollback()
        return jsonify({"error": {"message": str(exc)}}), 400


@api_bp.route("/employees/<int:employee_id>", methods=["DELETE"])
@admin_required
def api_delete_employee(employee_id):
    employee = db.get_or_404(Employee, employee_id)
    EmployeeService.delete(employee)
    db.session.commit()
    return jsonify({"message": "Employee deleted"})


@api_bp.route("/dashboard/stats", methods=["GET"])
@login_required
def api_dashboard_stats():
    return jsonify({"data": DashboardService.stats()})
