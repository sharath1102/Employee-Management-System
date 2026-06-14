from datetime import date, datetime
from decimal import Decimal, InvalidOperation


REQUIRED_EMPLOYEE_FIELDS = {
    "first_name",
    "last_name",
    "email",
    "phone_number",
    "department",
    "designation",
    "date_of_joining",
    "salary",
    "status",
}


def employee_payload_from_json(payload, partial=False):
    if payload is None:
        raise ValueError("Request body must be valid JSON.")
    if not isinstance(payload, dict):
        raise ValueError("Request body must be a JSON object.")
    if not payload and partial:
        return {}

    missing = REQUIRED_EMPLOYEE_FIELDS - set(payload.keys())
    if missing and not partial:
        raise ValueError(f"Missing fields: {', '.join(sorted(missing))}")

    data = {}
    text_fields = [
        "first_name",
        "last_name",
        "email",
        "phone_number",
        "department",
        "designation",
    ]
    for field in text_fields:
        if field in payload:
            value = payload[field]
            if value is None:
                raise ValueError(f"{field} cannot be blank.")
            normalized = str(value).strip()
            if not normalized:
                raise ValueError(f"{field} cannot be blank.")
            data[field] = normalized

    if "date_of_joining" in payload:
        raw_value = payload["date_of_joining"]
        if isinstance(raw_value, datetime):
            data["date_of_joining"] = raw_value.date()
        elif isinstance(raw_value, date):
            data["date_of_joining"] = raw_value
        else:
            data["date_of_joining"] = datetime.strptime(str(raw_value), "%Y-%m-%d").date()

    if "salary" in payload:
        try:
            salary = Decimal(str(payload["salary"]))
        except InvalidOperation as exc:
            raise ValueError("salary must be a valid number.") from exc
        if salary < 0:
            raise ValueError("salary cannot be negative.")
        data["salary"] = salary

    if "status" in payload:
        if payload["status"] not in {"Active", "Inactive"}:
            raise ValueError("status must be Active or Inactive.")
        data["status"] = payload["status"]

    return data
