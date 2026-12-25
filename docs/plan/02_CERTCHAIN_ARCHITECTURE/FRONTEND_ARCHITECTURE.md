# Frontend architecture
| Route | Purpose | Phase |
|---|---|---|
| `/login`, `/signup`, `/reset-password` | Supabase Auth | 3 |
| `/onboarding`, `/invite` | create or join organisation | 3 |
| `/settings/{organisation,members,api-keys}` | administration | 3 |
| `/events`, `/events/[id]` | events | 5 |
| `/templates/[id]/edit` | editor | 5 |
| `/batches/[id]` (Import, Fix, Map, Approve) | ingestion | 7 |
| `/batches/[id]/generate`, `/certificates` | progress and history | 10 |
| `/verify/[token]` | public | 12 |

- **Data:** a typed client generated from the API's OpenAPI file (`openapi-typescript`); TanStack Query for caching and polling. No direct Supabase table queries.
- **Auth:** `@supabase/ssr` for the session; the access token goes to the API as a bearer token. Route guards are for user experience only; the API decides.
- **Editor:** boxes stored as percentages, top-left origin, so any screen size edits the same layout. The preview uses the same fit rule as the renderer, and "Preview PDF" (Phase 9) is the source of truth.
- **States:** every screen designs loading, empty, error and permission-denied.
- **Verify page:** fetches the API from the browser so rate limits see the visitor's address; `noindex`, `Referrer-Policy: no-referrer`, no third-party scripts.
