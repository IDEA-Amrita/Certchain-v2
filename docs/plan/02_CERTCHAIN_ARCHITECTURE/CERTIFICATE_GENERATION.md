# Template engine, rendering and storage
## Layout contract
`Layout` in [schemas.py](../03_DATABASE_AND_API/schemas.py): percentages of page size, top-left origin, `font_size` as percent of page height (maximum; shrink to fit), alignment, colour, bundled font name. PDF page size equals the background's aspect ratio, 297 mm wide.

## Pipeline per certificate
1. Build the snapshot from approved data.
2. Token = base64url(HMAC-SHA256(`VERIFY_TOKEN_KEY[kid]`, certificate id)), 43 characters. Store only `sha256(token)` and `kid`; the server can rebuild the link, a database copy cannot.
3. Number = `CC-XXXX-XXXX` (random, readable, unique per organisation; for humans, not a secret).
4. QR (`qrcode`, error correction M) of `{PUBLIC_WEB_URL}/verify/{token}`.
5. HTML from a Jinja2 template with autoescape; images and fonts inlined.
6. A small script shrinks each text box until it fits; below the minimum size fail with `text_overflow`.
7. Playwright prints the PDF with all network requests blocked.
8. Upload to `certificates/<org_id>/<certificate_id>.pdf`, then set `issued`.

Retrying is safe: the certificate row is unique per participant, the token is derived from its id, and the upload overwrites the same path.

One browser per worker, one page per certificate, concurrency 2 to start; measure time and memory for 100 certificates in Phase 9 before promising numbers.

## Storage and e-mail
All buckets private. Downloads use 5-minute signed URLs created after a permission check. E-mail sends a link to the verify page (with download there only if the organiser enables it later), not attachments, through a provider behind `providers/email.py`; content is rendered on the server.
