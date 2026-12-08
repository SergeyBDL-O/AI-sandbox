import app


def test_health_returns_status_and_version():
    assert app.health() == {"status": "ok", "version": app.VERSION}  # AC-1


def test_version_constant():
    assert app.VERSION == "0.1.0"  # AC-2


def test_status_is_string_ok():
    result = app.health()
    assert isinstance(result["status"], str)  # AC-3
    assert result["status"] == "ok"


def test_result_is_independent_between_calls():
    first = app.health()
    first["status"] = "changed"
    second = app.health()
    assert second["status"] == "ok"  # AC-4
