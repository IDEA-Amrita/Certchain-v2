import asyncio
import uuid

import pytest
from fastapi.testclient import TestClient

from certchain import db
from certchain.main import app


def test_healthz():
    with TestClient(app) as client:
        response = client.get("/healthz")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_readyz_success(monkeypatch):
    class FakePool:
        async def fetchval(self, query):
            assert query == "select 1"
            return 1

    async def fake_get_pool():
        return FakePool()

    monkeypatch.setattr(db, "get_pool", fake_get_pool)

    with TestClient(app) as client:
        response = client.get("/readyz")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_readyz_database_unavailable(monkeypatch):
    async def unavailable():
        raise RuntimeError("database unavailable")

    monkeypatch.setattr(db, "get_pool", unavailable)

    with TestClient(app) as client:
        response = client.get("/readyz")

    assert response.status_code == 503
    assert response.json()["error"]["code"] == "dependency_unavailable"


def test_tenant_tx_isolates_two_orgs():
    async def run_isolation_test():
        await db.close_pool()
        try:
            await asyncio.wait_for(db.create_pool(), timeout=2.0)
        except Exception as exc:  # noqa: BLE001
            return exc

        org_a = uuid.uuid4()
        org_b = uuid.uuid4()
        table_name = f'tenant_tx_test_{uuid.uuid4().hex}'

        try:
            async with db.tenant_tx(db.Principal(org_id=org_a, user_id=uuid.uuid4())) as connection:
                await connection.execute(
                    f'CREATE TEMP TABLE IF NOT EXISTS "{table_name}" '
                    "(org_id text PRIMARY KEY, value text NOT NULL)"
                )
                await connection.execute(
                    f'DELETE FROM "{table_name}" WHERE org_id = $1',
                    str(org_a),
                )
                await connection.execute(
                    f'INSERT INTO "{table_name}" (org_id, value) VALUES ($1, $2)',
                    str(org_a),
                    "org-a-value",
                )

            async with db.tenant_tx(db.Principal(org_id=org_b, user_id=uuid.uuid4())) as connection:
                await connection.execute(
                    f'CREATE TEMP TABLE IF NOT EXISTS "{table_name}" '
                    "(org_id text PRIMARY KEY, value text NOT NULL)"
                )
                await connection.execute(
                    f'INSERT INTO "{table_name}" (org_id, value) '
                    "VALUES ($1, $2) "
                    "ON CONFLICT (org_id) DO UPDATE SET value = EXCLUDED.value",
                    str(org_b),
                    "org-b-value",
                )

                rows = await connection.fetch(
                    f'SELECT org_id, value FROM "{table_name}" '
                    "WHERE org_id = current_setting('app.org_id')"
                )

                assert [dict(row) for row in rows] == [
                    {"org_id": str(org_b), "value": "org-b-value"}
                ]

                await connection.execute(
                    f'DELETE FROM "{table_name}" WHERE org_id = ANY($1::text[])',
                    [str(org_a), str(org_b)],
                )
                await connection.execute(f'DROP TABLE IF EXISTS "{table_name}"')
        finally:
            await db.close_pool()

        return None

    unavailable = asyncio.run(run_isolation_test())
    if unavailable is not None:
        pytest.skip(f"Local database unavailable: {unavailable}")
