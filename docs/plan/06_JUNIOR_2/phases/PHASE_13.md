# Phase 13: AI project summaries (optional)

| | |
|---|---|
| Owner | Junior 2 |
| Support | Junior 1 |
| Depends on | Phase 09 Approved (Generation engine and certificate lifecycle, Junior 2), Phase 12 Approved (Verify frontend and final UI, Junior 1) |
| Duration (estimate) | 1.5 weeks |
| Complexity | Medium |
| Unblocks | release |

## Objective
Grounded summary drafts with mandatory human approval, behind a feature flag.

## Learn first
**Concepts:** structured output, prompt injection, grounding checks, evaluation

**Libraries:** google-genai (or OpenAI SDK), Pydantic

**Documentation**
- [Gemini structured output](https://ai.google.dev/gemini-api/docs/structured-output)
- [OWASP GenAI security](https://genai.owasp.org/)

**CertChain documents**
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/AI_PROJECT_INTELLIGENCE.md`
- `docs/plan/02_CERTCHAIN_ARCHITECTURE/diagrams/06_ai_summary_approval.md`

## Implementation
**Files and components to create or change** (paths in the `certchain` repository)
- `apps/api/certchain/providers/llm.py (SummaryProvider, Gemini, Fake)`
- `apps/api/certchain/modules/summaries/{router,service,grounding}.py`
- `apps/api/certchain/worker/summarise.py`
- `apps/web/src/features/summaries/ReviewQueue.tsx`
- `apps/api/evals/summaries.jsonl`

**Endpoints**
- `POST /batches/{batch_id}/summaries`: Queue summary drafts
- `GET /participants/{participant_id}/summary`: Read draft and state
- `POST /participants/{participant_id}/summary/review`: Approve (optionally edited) or reject

**Migrations:** none expected; a schema change needs a senior-reviewed pull request and an updated INTEGRATION_CONTRACTS entry

**Steps**
1. Fake provider first; tests never call the real model.
2. Grounding checks as pure functions.
3. Review queue: source fields beside the draft, edit, approve, reject.
4. Snapshot includes summary only if approved and input hash unchanged.
5. Run the 30-case evaluation and record results.

## Deliverables
- Feature-flagged summaries
- Evaluation report

## Acceptance criteria
- [ ] No unapproved text can reach a certificate
- [ ] Provider outage does not block generation
- [ ] Name and e-mail are never sent to the provider

## Testing
| Kind | What |
|---|---|
| Unit | grounding checks, hash reset |
| Integration | draft, edit, approve, generate |
| Security | injection text in description; output with markup rejected |
| Manual | review 30 outputs for unsupported claims |

## Git
- Branch: `phase/13-ai-project-summaries-optional`
- Commits: small, `type(scope): summary`, for example `feat(api): add ...`, `test(db): cover ...`
- Pull request: what changed, screenshots or sample responses, test commands with output, migrations, contract changes, known limitations
- Update: README, `.env.example`, `docs/handoffs/PHASE_13.md`, tracker row

## Handoff
Write `docs/handoffs/PHASE_13.md` with these headings: Completed; Files changed; Decisions; API contracts; Database changes; Tests run and results; Not verified; Known limitations and issues; Instructions for release.
The next owner starts only after the pull request is merged and the tracker says Approved.
