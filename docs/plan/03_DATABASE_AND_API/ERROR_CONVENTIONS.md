# Error conventions

```json
{"error":{"code":"validation_failed","message":"Some rows need attention.","request_id":"req_01H...",
  "retryable":false,"details":[{"field":"recipients.3.email","code":"invalid_email","message":"Email is not valid."}]}}
```

| HTTP | code | Retry? |
|---|---|---|
| 401 | unauthenticated | after re-login |
| 403 | forbidden | no |
| 404 | not_found (also used for other tenants' ids, so existence never leaks) | no |
| 409 | conflict, stale_version, idempotency_mismatch, batch_not_approved, last_owner | after fixing state |
| 413 | too_large | no |
| 422 | validation_failed | after correction |
| 429 | rate_limited (with Retry-After) | yes |
| 500 | internal_error (no internals in the message) | yes, with the same Idempotency-Key |
| 503 | dependency_unavailable | yes |

**Per-certificate failure codes** (`certificates.error_code`)

| Code | Class | Handling |
|---|---|---|
| render_timeout, storage_unavailable | transient | automatic retry with backoff, max 3 |
| missing_font, text_overflow, background_missing, template_invalid | permanent | fix, then `POST /jobs/{id}/retry` |

Delivery failures (email, webhook) never change a certificate's status.
FastAPI: register exception handlers for `ApiError`, `RequestValidationError` and unhandled exceptions so that every response uses this envelope.
