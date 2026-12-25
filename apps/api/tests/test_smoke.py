from fastapi.testclient import TestClient

from certchain import schemas
from certchain.main import app


def test_healthz():
    assert TestClient(app).get("/healthz").json() == {"status": "ok"}


def test_schemas_import():
    assert schemas
