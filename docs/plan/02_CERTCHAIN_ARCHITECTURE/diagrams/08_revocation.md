# Revocation
```mermaid
sequenceDiagram
  autonumber
  actor O as Admin
  participant A as API
  participant D as Postgres
  participant W as Worker
  participant H as Webhook target
  O->>A: POST /certificates/{id}/revoke (reason)
  A->>D: issued to revoked, audit log, delivery row (one transaction)
  A-->>O: certificate revoked
  W->>D: claim delivery
  W->>H: signed certificate.revoked
```
