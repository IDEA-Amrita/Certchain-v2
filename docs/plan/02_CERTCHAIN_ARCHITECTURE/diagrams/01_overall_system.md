# Overall system
```mermaid
flowchart LR
  C["Studio and Verify (Next.js, Vercel)<br/>Integrations (scripts, Zapier, Make)"]
  A["CertChain API<br/>FastAPI"]
  SB[("Supabase<br/>Auth, Postgres + RLS,<br/>private Storage")]
  W["Worker<br/>Python + Playwright"]
  X["AI, e-mail,<br/>webhook targets"]
  C -- "HTTPS: JWT, API key or public" --> A
  A -- "SQL as app_api, signed URLs" --> SB
  W -- "jobs as app_worker, PDFs" --> SB
  W -- "HTTPS" --> X
```
Studio users sign in directly with Supabase Auth, then call the API with the token.
