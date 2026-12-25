# Webhook delivery
```mermaid
sequenceDiagram
  autonumber
  participant W as Worker
  participant D as Postgres
  participant H as Organiser endpoint
  W->>D: app.claim_webhook_delivery
  W->>W: resolve host, refuse private addresses
  W->>H: POST + HMAC signature
  alt 2xx within 5 s
    W->>D: delivered
  else error
    W->>D: pending, next_attempt_at (backoff)
  end
  Note over W,D: failed after the 5th retry
```
