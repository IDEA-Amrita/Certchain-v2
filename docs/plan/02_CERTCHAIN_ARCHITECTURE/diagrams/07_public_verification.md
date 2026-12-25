# Public verification
```mermaid
sequenceDiagram
  autonumber
  actor P as Verifier
  participant V as Verify page
  participant A as API
  participant D as Postgres
  P->>V: Scan QR, open /verify/{token}
  V->>A: GET /verify/{token}
  A->>A: rate limit, check token shape
  A->>D: app.verify_certificate(sha256(token))
  alt found
    A-->>V: valid or revoked
  else not found
    A-->>V: 404
  end
```
