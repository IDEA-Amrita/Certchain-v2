# QR and verification
- QR encodes a URL with a 256-bit token. The database holds only its hash.
- `GET /verify/{token}` returns the snapshot's public fields. Never e-mail, ids or storage paths.
- `valid` or `revoked`; anything else is 404 with one generic message.
- Recipient name and project are hidden when the organisation turns disclosure off.
- 30 requests per minute per address; `Cache-Control: no-store` so revocation shows at once.
- Revocation is permanent. A correction is a reissue: the old one shows revoked, the new one has its own token. The PDF already downloaded by someone cannot be recalled, which is why the page is authoritative.
- A copied QR on a forged PDF still verifies the **original** data, so the page tells the reader to compare name, event and rank with the document.
- Lost or leaked `VERIFY_TOKEN_KEY`: existing links keep working (hash lookup); rotate by adding a new key id.
