from flask import jsonify, render_template, request

from extensions import db


def wants_json_response():
    return request.path.startswith("/api/") or request.accept_mimetypes["application/json"]


def register_error_handlers(app):
    @app.errorhandler(400)
    def bad_request(error):
        return _handle_error(400, "Bad request", error)

    @app.errorhandler(401)
    def unauthorized(error):
        return _handle_error(401, "Authentication required", error)

    @app.errorhandler(403)
    def forbidden(error):
        return _handle_error(403, "Admin access required", error)

    @app.errorhandler(404)
    def not_found(error):
        return _handle_error(404, "Resource not found", error)

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        app.logger.exception("Unhandled application error: %s", error)
        return _handle_error(500, "Internal server error", error)


def _handle_error(status_code, message, error):
    if wants_json_response():
        return jsonify({"error": {"code": status_code, "message": message}}), status_code
    return render_template("errors/error.html", status_code=status_code, message=message), status_code
