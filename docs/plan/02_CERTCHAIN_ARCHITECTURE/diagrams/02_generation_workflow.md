# Internal generation workflow
```mermaid
flowchart TB
  R["CSV / XLSX / JSON rows"] --> N["Normalise (pandas, openpyxl)"]
  N --> C["Validate + duplicates (Pydantic)"]
  C --> H["Human approval"]
  H --> J["Job row (Postgres)"]
  J --> P["Snapshot data per certificate"]
  P --> T["HTML from layout (Jinja2) + QR (qrcode)"]
  T --> F["PDF (Playwright Chromium)"]
  F --> U["Upload (Supabase Storage)"]
  U --> K["Mark issued, record usage"]
```
