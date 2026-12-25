# Phase 11: Verification, webhooks, e-mail and usage API

| | |
|---|---|
| Owner | Junior 2 |
| Support | Junior 1 |
| Depends on | Phase 09 Approved (Generation engine and certificate lifecycle, Junior 2) |
| Duration (estimate) | 2 weeks |
| Complexity | High |
| Unblocks | Phase 12 (Junior 1); Phase 14 (Junior 1) |

## Objective
Part A (P0): public verification with rate limiting. Part B (P1): signed webhooks, e-mail, usage.

## Learn first
**Concepts:** rate limiting behind proxies, outbox pattern, HMAC, SSRF

**Libraries:** cryptography (AES-GCM), httpx, e-mail provider SDK

**Documentation**
- [OWASP SSRF prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html)
- [Python hmac](https://docs.python.org/3/library/hmac.html)
- [OWASP API4: unrestricted resource consumption](https://owasp.org/API-Security/editions/2023/en/0xa4-unrestricted-resource-consumption/)

**CertChain documents**
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/VERIFICATION_ARCHITECTURE.md`
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/WEBHOOK_ARCHITECTURE.md`
- `docs/plan/03_DATABASE_AND_API/API_SPECIFICATION.md`

## Implementation
**Files and components to create or change** (paths in the `certchain` repository)
- `apps/api/certchain/modules/verify/router.py`
- `apps/api/certchain/modules/webhooks/{router,service,repo,deliver}.py`
- `apps/api/certchain/providers/email.py`
- `apps/api/certchain/modules/usage/router.py`

**Endpoints**
- `GET /verify/{token}`: Public verification
- `POST /batches/{batch_id}/emails`: Queue certificate emails
- `GET /webhooks`: List webhooks
- `POST /webhooks`: Register webhook; secret shown once
- `DELETE /webhooks/{webhook_id}`: Remove webhook
- `GET /webhooks/{webhook_id}/deliveries`: Delivery attempts
- `GET /usage`: Issuance counts for a month

**Migrations:** none expected; a schema change needs a senior-reviewed pull request and an updated INTEGRATION_CONTRACTS entry

**Steps**
1. Verify endpoint and limit using the real client address from the trusted proxy only.
2. Ship part A in its own pull request.
3. Outbox insert inside revoke, issue and job-complete transactions.
4. Delivery loop with signature, retries and SSRF checks.
5. E-mail job with server-built content and per-certificate status.
6. Usage endpoint from usage_records.

## Deliverables
- Verify API
- Webhook delivery
- E-mail job

## Acceptance criteria
- [ ] Token not found and malformed give the same 404
- [ ] 31st request in a minute gives 429
- [ ] Receiver sample script validates the signature
- [ ] Private-address webhook is refused

## Testing
| Kind | What |
|---|---|
| Unit | signature, backoff schedule, address blocklist |
| Integration | revoke then delivery to a local fake receiver (test-only allow flag) |
| Security | token enumeration, spoofed X-Forwarded-For, DNS rebinding case |
| Manual | send one real e-mail to yourselves |

## Git
- Branch: `phase/11-verification-webhooks-e-mail`
- Commits: small, `type(scope): summary`, for example `feat(api): add ...`, `test(db): cover ...`
- Pull request: what changed, screenshots or sample responses, test commands with output, migrations, contract changes, known limitations
- Update: README, `.env.example`, `docs/handoffs/PHASE_11.md`, tracker row

## Handoff
Write `docs/handoffs/PHASE_11.md` with these headings: Completed; Files changed; Decisions; API contracts; Database changes; Tests run and results; Not verified; Known limitations and issues; Instructions for Phase 12 (Junior 1); Phase 14 (Junior 1).
The next owner starts only after the pull request is merged and the tracker says Approved.
