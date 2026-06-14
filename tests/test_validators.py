import pytest

from utils.validators import employee_payload_from_json


def test_employee_payload_rejects_negative_salary():
    with pytest.raises(ValueError, match="salary cannot be negative"):
        employee_payload_from_json({"salary": -1}, partial=True)


def test_employee_payload_rejects_invalid_status():
    with pytest.raises(ValueError, match="status must be Active or Inactive"):
        employee_payload_from_json({"status": "Archived"}, partial=True)


def test_employee_payload_rejects_non_object_payload():
    with pytest.raises(ValueError, match="JSON object"):
        employee_payload_from_json(["not", "an", "object"], partial=True)


def test_employee_payload_allows_empty_partial_payload():
    assert employee_payload_from_json({}, partial=True) == {}
