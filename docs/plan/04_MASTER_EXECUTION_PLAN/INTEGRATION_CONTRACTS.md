# Integration contracts
A contract changes only through a pull request reviewed by a senior and both juniors.

| Contract | Source of truth | Producer | Consumer |
|---|---|---|---|
| Database schema and grants | `supabase/migrations/` (from 03_DATABASE_AND_API) | J2 | API, worker |
| Request and response models | `apps/api/certchain/schemas.py` | J2 | web, integrations |
| OpenAPI file | `packages/api-client/openapi.json` | API | web types |
| Layout format | `Layout` model + `layout.fixtures.json` | J2 | editor (J1), renderer |
| Error envelope | ERROR_CONVENTIONS.md | API | web |
| Tenant context | `app.org_id`, `app.user_id` set per transaction | API, worker | RLS |
| Principal headers | `Authorization`, `X-Org-Id`, `Idempotency-Key`, `X-Request-ID` | web, clients | API |
| Job row | `jobs` columns and `app.claim_job` | API | worker |
| Certificate snapshot keys | DATABASE_ARCHITECTURE.md | worker | verify |
| Webhook payload and signature | API_SPECIFICATION.md | worker | organisers |
