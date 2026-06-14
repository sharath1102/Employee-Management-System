from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required

from extensions import db
from forms.employee_forms import EmployeeForm
from models.employee import Employee
from services.employee_service import EmployeeService
from utils.decorators import admin_required

employees_bp = Blueprint("employees", __name__, url_prefix="/employees")


@employees_bp.route("/")
@login_required
def list_employees():
    page = request.args.get("page", 1, type=int)
    search = request.args.get("search", "")
    department = request.args.get("department", "")
    status = request.args.get("status", "")
    pagination = EmployeeService.get_paginated(
        search=search or None,
        department=department or None,
        status=status or None,
        page=page,
        per_page=10,
    )
    departments = [row[0] for row in db.session.query(Employee.department).distinct().all()]
    return render_template(
        "employees/list.html",
        pagination=pagination,
        employees=pagination.items,
        departments=departments,
        search=search,
        department=department,
        status=status,
    )


@employees_bp.route("/<int:employee_id>")
@login_required
def detail(employee_id):
    employee = db.get_or_404(Employee, employee_id)
    return render_template("employees/detail.html", employee=employee)


@employees_bp.route("/new", methods=["GET", "POST"])
@admin_required
def create():
    form = EmployeeForm()
    if form.validate_on_submit():
        try:
            employee = EmployeeService.create(_form_to_data(form))
            db.session.commit()
            flash("Employee created successfully.", "success")
            return redirect(url_for("employees.detail", employee_id=employee.id))
        except Exception as exc:
            db.session.rollback()
            flash(f"Could not create employee: {exc}", "danger")
    return render_template("employees/form.html", form=form, title="Add Employee")


@employees_bp.route("/<int:employee_id>/edit", methods=["GET", "POST"])
@admin_required
def edit(employee_id):
    employee = db.get_or_404(Employee, employee_id)
    form = EmployeeForm(obj=employee)
    if form.validate_on_submit():
        try:
            EmployeeService.update(employee, _form_to_data(form))
            db.session.commit()
            flash("Employee updated successfully.", "success")
            return redirect(url_for("employees.detail", employee_id=employee.id))
        except Exception as exc:
            db.session.rollback()
            flash(f"Could not update employee: {exc}", "danger")
    return render_template("employees/form.html", form=form, title="Update Employee")


@employees_bp.route("/<int:employee_id>/delete", methods=["POST"])
@admin_required
def delete(employee_id):
    employee = db.get_or_404(Employee, employee_id)
    EmployeeService.delete(employee)
    db.session.commit()
    flash("Employee deleted successfully.", "success")
    return redirect(url_for("employees.list_employees"))


def _form_to_data(form):
    return {
        "first_name": form.first_name.data.strip(),
        "last_name": form.last_name.data.strip(),
        "email": form.email.data.strip().lower(),
        "phone_number": form.phone_number.data.strip(),
        "department": form.department.data.strip(),
        "designation": form.designation.data.strip(),
        "date_of_joining": form.date_of_joining.data,
        "salary": form.salary.data,
        "status": form.status.data,
    }
