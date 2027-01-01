from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from dataclasses import dataclass
from uuid import UUID

import asyncpg

from .config import settings


@dataclass(frozen=True)
class Principal:
    org_id: UUID | str
    user_id: UUID | str | None = None


pool: asyncpg.Pool | None = None


async def create_pool() -> asyncpg.Pool:
    global pool
    if pool is None:
        pool = await asyncpg.create_pool(
            dsn=settings.database_url_api,
            statement_cache_size=0,
        )
    return pool


async def close_pool() -> None:
    global pool
    if pool is not None:
        await pool.close()
        pool = None


async def get_pool() -> asyncpg.Pool:
    if pool is None:
        return await create_pool()
    return pool


@asynccontextmanager
async def tenant_tx(principal: Principal) -> AsyncIterator[asyncpg.Connection]:
    db_pool = await get_pool()
    async with db_pool.acquire() as connection, connection.transaction():
        await connection.execute(
            "select set_config('app.org_id',$1,true), "
            "set_config('app.user_id',$2,true)",
            str(principal.org_id),
            str(principal.user_id or ""),
        )
        yield connection
