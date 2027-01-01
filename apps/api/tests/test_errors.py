import pytest
from fastapi.testclient import TestClient
from pydantic import BaseModel
from starlette.exceptions import HTTPException

from certchain.errors import ApiError
from certchain.main import app


class ErrorTestBody(BaseModel):
    count: int


@pytest.fixture
def error_client():
    route_count = len(app.router.routes)

    @app.post("/test-validation")
    def validation_route(body: ErrorTestBody):
        return body

    @app.get("/test-api-error")
    def api_error_route():
        raise ApiError(
            status_code=409,
            code="conflict",
            message="State changed",
            details={"reason": "stale"},
            retryable=False,
        )

    @app.get("/test-api-error-500")
    def api_error_500_route():
        raise ApiError(
            status_code=500,
            code="database_password",
            message="postgres://secret@example.com",
            details={"password": "secret"},
        )

    @app.get("/test-api-error-503")
    def api_error_503_route():
        raise ApiError(
            status_code=503,
            code="database_password",
            message="database host secret.example.com",
            details={"host": "secret.example.com"},
        )

    @app.get("/test-http-error")
    def http_error_route():
        raise HTTPException(status_code=404, detail="Missing item")

    @app.get("/test-http-detail")
    def http_detail_route():
        raise HTTPException(
            status_code=409,
            detail={"field": "name", "reason": "duplicate"},
        )

    @app.get("/test-http-500")
    def http_500_route():
        raise HTTPException(status_code=500, detail="postgres password leaked")

    @app.get("/test-http-503")
    def http_503_route():
        raise HTTPException(status_code=503, detail="database host leaked")

    @app.get("/test-unhandled")
    def unhandled_route():
        raise RuntimeError("secret internal traceback")

    with TestClient(app, raise_server_exceptions=False) as client:
        yield client

    del app.router.routes[route_count:]


def test_api_error_handler(error_client):
    response = error_client.get("/test-api-error")

    assert response.status_code == 409
    assert response.json()["error"] == {
        "code": "conflict",
        "message": "State changed",
        "request_id": response.json()["error"]["request_id"],
        "retryable": False,
        "details": [{"reason": "stale"}],
    }


@pytest.mark.parametrize(
    ("path", "expected_code"),
    [
        ("/test-api-error-500", "internal_error"),
        ("/test-api-error-503", "dependency_unavailable"),
    ],
)
def test_api_error_server_errors_hide_internals(
    error_client, path, expected_code
):
    response = error_client.get(path)
    error = response.json()["error"]

    assert response.status_code in (500, 503)
    assert error["code"] == expected_code
    assert error["message"] == "Internal server error"
    assert error["details"] == []
    assert "secret" not in response.text
    assert "postgres" not in response.text
    assert "example.com" not in response.text


def test_request_validation_handler(error_client):
    response = error_client.post("/test-validation", json={"count": "wrong"})

    assert response.status_code == 422
    error = response.json()["error"]
    assert error["code"] == "validation_failed"
    assert error["message"] == "Some rows need attention."
    assert error["retryable"] is False
    assert error["details"]
    assert error["details"][0]["field"] == "count"


def test_http_exception_handler(error_client):
    response = error_client.get("/test-http-error")

    assert response.status_code == 404
    error = response.json()["error"]
    assert error["code"] == "not_found"
    assert error["message"] == "Missing item"
    assert error["retryable"] is False
    assert error["details"] == []


def test_http_exception_handler_uses_non_string_detail(error_client):
    response = error_client.get("/test-http-detail")

    assert response.status_code == 409
    error = response.json()["error"]
    assert error["details"] == [{"field": "name", "reason": "duplicate"}]


@pytest.mark.parametrize(
    ("path", "expected_status", "expected_code"),
    [
        ("/test-http-500", 500, "internal_error"),
        ("/test-http-503", 503, "dependency_unavailable"),
    ],
)
def test_http_server_errors_hide_internals(
    error_client, path, expected_status, expected_code
):
    response = error_client.get(path)
    error = response.json()["error"]

    assert response.status_code == expected_status
    assert error["code"] == expected_code
    assert error["message"] == "Internal server error"
    assert error["details"] == []
    assert "leaked" not in response.text
    assert "password" not in response.text
    assert "database" not in response.text


def test_unhandled_exception_handler(error_client):
    response = error_client.get("/test-unhandled")
    error = response.json()["error"]

    assert response.status_code == 500
    assert error["code"] == "internal_error"
    assert error["message"] == "Internal server error"
    assert error["retryable"] is True
    assert error["details"] == []
    assert "traceback" not in response.text
    assert "secret" not in response.text
