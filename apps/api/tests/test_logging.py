import json
import logging
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

import certchain.logging as certchain_logging
from certchain.logging import (
    RequestLoggingMiddleware,
    redact_verify_token,
    uvicorn_access_logger,
)


@pytest.fixture
def logging_app():
    test_app = FastAPI()
    test_app.add_middleware(RequestLoggingMiddleware)

    @test_app.get("/health")
    def health():
        return {"status": "ok"}

    @test_app.get("/prefix/verify/{token}")
    def verify(token: str):
        return {"status": "ok"}

    @test_app.get("/failed")
    def failed():
        raise RuntimeError("secret traceback")

    with TestClient(test_app, raise_server_exceptions=False) as client:
        yield client


@pytest.fixture
def access_records():
    records = []

    class RecordHandler(logging.Handler):
        def emit(self, record):
            records.append(record)

    handler = RecordHandler()
    certchain_logging.logger.addHandler(handler)
    yield records
    certchain_logging.logger.removeHandler(handler)


def test_accepts_valid_request_id(logging_app):
    response = logging_app.get("/health", headers={"X-Request-ID": "Req_123-A"})

    assert response.status_code == 200
    assert response.headers["X-Request-ID"] == "Req_123-A"


@pytest.mark.parametrize(
    "request_id",
    [
        "",
        "contains spaces",
        "bad!",
        "x" * 65,
    ],
)
def test_rejects_invalid_request_id(logging_app, request_id):
    response = logging_app.get(
        "/health",
        headers={"X-Request-ID": request_id},
    )

    assert response.status_code == 200
    generated = response.headers["X-Request-ID"]
    assert generated.startswith("req_")
    assert len(generated) == 36
    assert generated[4:].isalnum()


def test_request_id_generated_for_missing_header(logging_app):
    response = logging_app.get("/health")

    assert response.status_code == 200
    assert response.headers["X-Request-ID"].startswith("req_")


def test_logs_once_with_sanitized_fields(logging_app, access_records):
    response = logging_app.get(
        "/prefix/verify/secret-token?email=person@example.com",
        headers={"X-Request-ID": "log_request_1"},
    )

    assert response.status_code == 200
    assert len(access_records) == 1
    entry = json.loads(access_records[0].message)
    assert entry["method"] == "GET"
    assert entry["path"] == "/prefix/verify/[REDACTED]"
    assert entry["status"] == 200
    assert isinstance(entry["duration_ms"], (int, float))
    assert entry["request_id"] == "log_request_1"
    assert "email" not in access_records[0].message
    assert "person@example.com" not in access_records[0].message


def test_failed_request_is_logged(logging_app, access_records):
    response = logging_app.get("/failed")

    assert response.status_code == 500
    assert len(access_records) == 1
    entry = json.loads(access_records[0].message)
    assert entry["method"] == "GET"
    assert entry["path"] == "/failed"
    assert entry["status"] == 500


def test_verify_redaction_under_prefix():
    assert (
        redact_verify_token("/api/v1/verify/secret-token/status")
        == "/api/v1/verify/[REDACTED]/status"
    )


def test_uvicorn_access_log_is_disabled():
    assert uvicorn_access_logger.disabled is True


def test_access_log_is_printed_by_subprocess_without_pytest_capture():
    script = textwrap.dedent(
        """
        from fastapi import FastAPI
        from fastapi.testclient import TestClient

        from certchain.logging import RequestLoggingMiddleware

        app = FastAPI()
        app.add_middleware(RequestLoggingMiddleware)

        @app.get("/prefix/verify/{token}")
        def verify(token: str):
            return {"status": "ok"}

        with TestClient(app) as client:
            client.get("/prefix/verify/subprocess-secret-token")
        """
    )

    result = subprocess.run(
        [sys.executable, "-c", script],
        cwd=Path(__file__).resolve().parent.parent,
        stdout=subprocess.PIPE,
        text=True,
        check=True,
        stderr=subprocess.STDOUT,
    )

    assert "/prefix/verify/[REDACTED]" in result.stdout
    assert "subprocess-secret-token" not in result.stdout
