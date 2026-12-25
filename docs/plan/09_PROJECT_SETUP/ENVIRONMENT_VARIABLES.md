# Environment variables
Names only. Values live in each host's secret store and local untracked env files.

| Variable | Used by | Secret | Purpose |
|---|---|---|---|
| `APP_ENV` | api, worker | no | development, staging, production |
| `DATABASE_URL_API` | api | yes | login as `app_api` |
| `DATABASE_URL_WORKER` | worker | yes | login as `app_worker` |
| `SUPABASE_URL` | api, worker | no | project URL, JWKS |
| `SUPABASE_SECRET_KEY` | api, worker | yes | Storage only |
| `VERIFY_TOKEN_KEYS` | api, worker | yes | `kid:base64` list for link derivation |
| `WEBHOOK_SECRET_KEY` | api, worker | yes | AES-256-GCM key |
| `PUBLIC_WEB_URL` | api, worker | no | QR and links |
| `CORS_ORIGINS` | api | no | exact web origins |
| `EMAIL_PROVIDER_API_KEY` | worker | yes | Phase 11 |
| `LLM_API_KEY`, `LLM_MODEL` | worker | key yes | Phase 13 |
| `NEXT_PUBLIC_SUPABASE_URL` | web | no | |
| `NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY` | web | no | public by design |
| `NEXT_PUBLIC_API_URL` | web | no | |

Anything prefixed `NEXT_PUBLIC_` is visible to every visitor.
