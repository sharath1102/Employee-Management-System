from flask import request
from flask_login import current_user

from extensions import db
from models.audit_log import AuditLog


class AuditService:
    @staticmethod
    def record(action, entity_type, entity_id=None, details=None):
        user_id = current_user.id if current_user and current_user.is_authenticated else None
        log = AuditLog(
            user_id=user_id,
            action=action,
            entity_type=entity_type,
            entity_id=entity_id,
            details=details,
            ip_address=request.remote_addr if request else None,
        )
        db.session.add(log)
        return log
