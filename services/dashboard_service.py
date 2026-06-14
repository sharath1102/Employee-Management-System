from sqlalchemy import func

from models.employee import Employee


class DashboardService:
    @staticmethod
    def stats():
        total = Employee.query.count()
        active = Employee.query.filter_by(status="Active").count()
        inactive = Employee.query.filter_by(status="Inactive").count()
        highest_salary_employee = Employee.query.order_by(Employee.salary.desc()).first()
        average_salary = Employee.query.with_entities(func.avg(Employee.salary)).scalar() or 0
        departments = (
            Employee.query.with_entities(
                Employee.department,
                func.count(Employee.id).label("employee_count"),
                func.avg(Employee.salary).label("average_salary"),
                func.sum(Employee.salary).label("total_salary"),
            )
            .group_by(Employee.department)
            .order_by(Employee.department)
            .all()
        )

        return {
            "total_employees": total,
            "active_employees": active,
            "inactive_employees": inactive,
            "highest_salary_employee": highest_salary_employee.to_dict()
            if highest_salary_employee
            else None,
            "average_salary": float(average_salary),
            "department_statistics": [
                {
                    "department": row.department,
                    "employee_count": row.employee_count,
                    "average_salary": float(row.average_salary or 0),
                    "total_salary": float(row.total_salary or 0),
                }
                for row in departments
            ],
        }
