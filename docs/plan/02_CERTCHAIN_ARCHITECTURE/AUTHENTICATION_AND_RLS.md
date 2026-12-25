# Authentication, authorisation and tenant isolation
## Who can call
| Principal | Credential | Verification |
|---|---|---|
| User | Supabase access token | signature via the project's JWKS (asymmetric signing keys), `iss`, `aud`, `exp`; confirm the project's key type in Phase 0 |
| Integration | `cc_live_` + 32 random bytes | SHA-256 lookup by `app.resolve_api_key`; high entropy makes a slow hash unnecessary |
| Visitor | none | public verify only |

## Roles
| Action | viewer | editor | admin | owner |
|---|---|---|---|---|
| read | yes | yes | yes | yes |
| events, templates, imports, approve, generate | | yes | yes | yes |
| revoke, reissue, e-mail, keys, webhooks, members | | | yes | yes |
| grant or remove owner | | | | yes |

API keys get scopes, never roles, and cannot manage members or keys.

## Three layers
1. **API permission check** (role or scope) on every route.
2. **RLS** with transaction-local `app.org_id`, so a missing `where` clause returns nothing.
3. **Composite foreign keys**, so a row cannot point into another tenant.

`anon` and `authenticated` have no table grants. Security-definer functions are the only cross-tenant doors: each has an empty `search_path`, explicit execute grants, and needs senior review to change.

**What RLS does not protect against:** a compromised API process can set any `app.org_id`. Keep the Supabase service key only where Storage needs it, and never in the browser.
