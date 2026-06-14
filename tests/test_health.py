import app as app_module


def test_database_health_reports_runtime_errors(monkeypatch):
    app = app_module.create_app("testing")

    def broken_connect(*args, **kwargs):
        raise RuntimeError("missing cryptography")

    with app.app_context():
        monkeypatch.setattr(app_module.db.engine, "connect", broken_connect)
        result = app_module._check_database_health()

    assert result["status"] == "error"
    assert "missing cryptography" in result["error"]
