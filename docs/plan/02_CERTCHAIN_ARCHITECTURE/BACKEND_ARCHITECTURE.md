# Backend architecture
**Request path:** request id, rate limit, authentication, tenant resolution, permission check, one database transaction with tenant context, service, response or error envelope.

```python
async def tenant_tx(principal):
    async with pool.acquire() as con, con.transaction():
        await con.execute("select set_config('app.org_id',$1,true), set_config('app.user_id',$2,true)",
                          str(principal.org_id), str(principal.user_id or ""))
        yield con
```
This is the only way application code obtains a connection for tenant data. Use `asyncpg` with parameterised SQL. With Supabase's shared pooler in transaction mode, create the pool with `statement_cache_size=0` (that mode does not support prepared statements).

## Modules
`router.py` (HTTP), `service.py` (rules, permissions), `repo.py` (SQL). Providers (`storage`, `email`, `llm`) are interfaces with a fake implementation for tests.

## Ingestion and validation
Accept JSON rows (the browser parses files for preview; a server-side file parser with pandas/openpyxl is used by the same validator for scripts). Normalise Unicode (NFC) and whitespace; never silently change a name's spelling or case.

| Check | Severity |
|---|---|
| missing name; missing external_id; unknown category without a template | error |
| invalid e-mail syntax | error |
| duplicate external_id in one request | error |
| same e-mail or same normalised name twice in a batch | warning |
| winner without rank; name longer than 60 characters | warning |
| CSV cell starting with `= + - @` | escape on export only |

## Background processing
`worker/main.py` loops: claim job, claim webhook delivery, sleep 1 s. A job handler is idempotent: it looks at what already exists, processes the rest, renews its lease every 20 certificates, checks for cancellation, and records per-row failures without stopping the batch.

## Logging and monitoring
JSON logs with `request_id`, `org_id`, `job_id`. Never log tokens, API keys, names or e-mails; redact `/verify/{token}` in access logs. `/healthz` (process) and `/readyz` (database, storage). Sentry or similar, with request bodies disabled. Alert on failed jobs and queue age over 5 minutes.

## Testing
pytest with a real Postgres; fake providers; contract test comparing generated OpenAPI with the specification; tenant-isolation tests for every new route.
