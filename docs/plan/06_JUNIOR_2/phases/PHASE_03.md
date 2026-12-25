# Phase 03: Auth API and tenant security

| | |
|---|---|
| Owner | Junior 2 |
| Support | Junior 1 |
| Depends on | Phase 02 Approved (Database and backend foundation, Junior 2) |
| Duration (estimate) | 1.5 weeks |
| Complexity | High |
| Unblocks | Phase 04 (Junior 1); Phase 05 (Junior 2) |

## Objective
JWT and API key authentication, roles and scopes, organisations, members, invitations, keys, audit log.

## Learn first
**Concepts:** JWT and JWKS, authorisation vs authentication, hashing high-entropy secrets, rate limiting

**Libraries:** PyJWT (with crypto), slowapi or a small limiter, pytest

**Documentation**
- [Supabase JWT signing keys](https://supabase.com/docs/guides/auth/signing-keys)
- [OWASP authorization cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [FastAPI security](https://fastapi.tiangolo.com/tutorial/security/)

**CertChain documents**
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/AUTHENTICATION_AND_RLS.md`
- `docs/plan/03_DATABASE_AND_API/API_SPECIFICATION.md`

## Implementation
**Files and components to create or change** (paths in the `certchain` repository)
- `apps/api/certchain/auth.py (verify_jwt, verify_api_key, Principal, require_role, require_scope)`
- `apps/api/certchain/modules/orgs/{router,service,repo}.py`
- `apps/api/certchain/modules/keys/{router,service,repo}.py`
- `apps/api/certchain/audit.py (record())`
- `apps/api/tests/test_authz_matrix.py`

**Endpoints**
- `GET /me`: Who am I, my organisations or key scopes
- `GET /organisations`: List my organisations
- `POST /organisations`: Create organisation; caller becomes owner
- `PATCH /organisations/{org_id}`: Update name and disclosure setting
- `GET /members`: List members
- `POST /invitations`: Invite a member; returns a one-time link
- `POST /invitations/accept`: Accept an invite
- `PATCH /members/{user_id}`: Change role
- `DELETE /members/{user_id}`: Remove member or leave
- `GET /api-keys`: List keys (never the secret)
- `POST /api-keys`: Create key; secret shown once
- `DELETE /api-keys/{key_id}`: Revoke a key

**Migrations:** none expected; a schema change needs a senior-reviewed pull request and an updated INTEGRATION_CONTRACTS entry

**Steps**
1. Verify JWT against JWKS with issuer, audience and expiry; cache keys and refetch on unknown kid.
2. Resolve API keys with app.resolve_api_key(sha256(key)).
3. Principal{kind,user_id,org_id,role,scopes}; X-Org-Id checked with app.membership_role.
4. Implement the endpoints below.
5. Write audit rows for member, key and organisation changes.
6. Table-driven test: every route x every role x other organisation.

## Deliverables
- Auth dependency reused by all later routes
- OpenAPI file exported to packages/api-client/openapi.json

## Acceptance criteria
- [ ] wrong org id gives 403 or 404 without leaking existence
- [ ] revoked or expired key gives 401
- [ ] key secret appears once and is never stored or logged
- [ ] last owner cannot be removed

## Testing
| Kind | What |
|---|---|
| Unit | role ordering, scope checks, key generation |
| Integration | invite and accept; key lifecycle |
| Security | expired, wrong-audience, wrong-signature and alg=none tokens rejected; authz matrix |
| Manual | curl with a revoked key |

## Git
- Branch: `phase/03-auth-api-and-tenant`
- Commits: small, `type(scope): summary`, for example `feat(api): add ...`, `test(db): cover ...`
- Pull request: what changed, screenshots or sample responses, test commands with output, migrations, contract changes, known limitations
- Update: README, `.env.example`, `docs/handoffs/PHASE_03.md`, tracker row

## Handoff
Write `docs/handoffs/PHASE_03.md` with these headings: Completed; Files changed; Decisions; API contracts; Database changes; Tests run and results; Not verified; Known limitations and issues; Instructions for Phase 04 (Junior 1); Phase 05 (Junior 2).
The next owner starts only after the pull request is merged and the tracker says Approved.
