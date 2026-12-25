# Webhooks (Phase 11)
Events: `job.completed`, `certificate.issued`, `certificate.revoked`. The delivery row is inserted in the same transaction as the change (outbox), so an event is neither lost nor sent for a rolled-back change. Delivery is at-least-once; receivers deduplicate on `X-CertChain-Event-Id`.

Signature, retry schedule and payload: end of [API_SPECIFICATION.md](../03_DATABASE_AND_API/API_SPECIFICATION.md). Secrets are stored AES-256-GCM encrypted with `WEBHOOK_SECRET_KEY` because the worker needs the plaintext to sign.

**SSRF defence:** https only, port 443, resolve the host and refuse private, loopback, link-local and metadata addresses at send time, connect to the checked address, no redirects, 5 s timeout, never store the response body.
