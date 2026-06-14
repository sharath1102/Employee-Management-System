from sqlalchemy import or_

from extensions import db
from models.employee import Employee
from services.audit_service import AuditService


class EmployeeService:
    @staticmethod
    def get_paginated(search=None, department=None, status=None, page=1, per_page=10):
        query = Employee.query

        if search:
            pattern = f"%{search.strip()}%"
            query = query.filter(
                or_(
                    Employee.first_name.ilike(pattern),
                    Employee.last_name.ilike(pattern),
                    Employee.email.ilike(pattern),
                    Employee.department.ilike(pattern),
                    Employee.id.cast(db.String).ilike(pattern),
                )
            )
        if department:
            query = query.filter(Employee.department == department)
        if status:
            query = query.filter(Employee.status == status)

        return query.order_by(Employee.id.desc()).paginate(
            page=page, per_page=per_page, error_out=False
        )

    @staticmethod
    def create(data):
        employee = Employee(**data)
        db.session.add(employee)
        db.session.flush()
        AuditService.record("CREATE", "Employee", employee.id, f"Created {employee.full_name}")
        return employee

    @staticmethod
    def update(employee, data):
        for key, value in data.items():
            setattr(employee, key, value)
        AuditService.record("UPDATE", "Employee", employee.id, f"Updated {employee.full_name}")
        return employee

    @staticmethod
    def delete(employee):
        AuditService.record("DELETE", "Employee", employee.id, f"Deleted {employee.full_name}")
        db.session.delete(employee)
