# Needs your decision — what's user-only right now

## Phase 6 — complete
- HEAD is `8b052b2` and is pushed to `origin/phase6-archive` (`origin/phase6-archive` == local).
- Absolute strict link gate passes: exit 0, `OK=556 WARN=0 FAIL=0`.
- C5 acceptance is MET (vote **v1797793091 A**; C5 review r3 APPROVED).
- All C6 streams are approved.

The earlier "C5/C6 blocked" and "dirty-tree hold" lines are removed — none apply to `8b052b2`.

## Phase 7 — approved plan (vote **v1797794409 A**; `plans/phase7-plan-s40.md`, review r3 APPROVED)
- Chunks **P7-1** (fix5 deferred plan), **P7-2** (doc-drift sweeper tooling), **P7-3** (this file), and **P7-5** (census/list-only) are now **done and approved** — planning/tooling/census only, no source edits.
- Approved by review: P7-1 = `plans/review-phase6-c7-deferred-plan-fix5-s40-r2.md` (APPROVED r2), P7-2 = `plans/review-p7-doc-drift-s40-r4.md` (APPROVED r4), P7-3 = `plans/review-p7-needs-user-s40-r2.md` (APPROVED r2), P7-5 census/list-only = `plans/review-p7-scratch-inventory-s40-r2.md` (APPROVED r2).
- **P7-4** stays blocked pending **U8** scope approval and remains unpushed (separately **U1**). **P7-5** deletion stays blocked on **U9**.
- The Phase 7 artifacts are currently uncommitted / untracked (not yet pushed); committing them is a **U8** action awaiting your authorization (outside the agent's current scope).

## User-only actions (U1–U10)
Each is user-only per `decisions.md` and `plans/phase6-user-gated-items.md`; the agent will not run these without your explicit approval. No secret values, tokens, credentials, or redaction patterns are stored here.

- U1 — Push commits to `origin` (publishing is local-only until you authorize).
- U2 — Merge to `main` / fast-forward (each promotion is a separate explicit instruction).
- U3 — Push an annotated release tag.
- U4 — Publish a GitHub Release.
- U5 — Publish to PyPI.
- U6 — Scrub/redact a secret-like token in untracked docs/evidence (deletion and redaction scope are your call).
- U7 — Reconcile intent of the rewritten `mac-rerun-record.md` (which copy is the intended record is your call).
- U8 — Authorized local commit of README/status fixes + untracked evidence (you choose the scope).
- U9 — Delete legacy docs / gate artifacts / `.cao-tasks/*` (default is archive, not delete).
- U10 — Remote/agent lifecycle: delete Agent37 instance, close stalled workers.

## Recommendation
Reply with the specific item(s) you authorize (e.g. `U1` or `U8 scope: README.md status.md`) and I'll run only those.
