# Plans — Phase 6 Archive Index

Lean index for the `plans/` directory. This is not a full listing of ~6,000 files; it is a map of what is here, what is alive, and what is pending.

## Status

- The C3 archive manifest, [`plans/c3-archive-manifest.json`](./c3-archive-manifest.json), is a **draft pending user signature** (`status: PENDING USER SIGN-OFF`). Its row counts and snapshot are provisional and must be refreshed before signature; see [Link gate](#link-gate--acceptance).
- **No files have been moved yet.** Nothing has been renamed, staged, committed, or deleted.
- After sign-off, non-live, non-deferred files move flat to [`plans/archive/`](./archive/) as `archive/<filename>` (filename preserved) via `git mv`. Only files in that classification move.
- Live docs are never moved; cited evidence stays in place.

## Classification legend

| Class | Meaning | Action |
| --- | --- | --- |
| KEEP LIVE | Cited evidence and approved live Phase 6 control docs | Stay in `plans/` |
| ARCHIVE CANDIDATE | Everything else (`KEEP LIVE`-excluded scratch/verification docs) | Flat move to `plans/archive/<filename>` post-signature |
| DEFER/USER-GATED | Active-phase tracking/verification, C7 release gating, or other user gate (prep §5) | Held in place for that separate resolution; signing this manifest alone never authorizes their move |

The manifest is a draft: its row counts (KEEP LIVE / ARCHIVE CANDIDATE / DEFER) are a snapshot that changes as parallel reports land and must be refreshed before signature. Cited evidence (KEEP LIVE rows) stays in place and is never an archive destination.

## How to find things

Root docs (live, link-gate FAIL=0):

- [README.md](../README.md)
- [docs/README.md](../docs/README.md)
- [status.md](../status.md)
- [backlog.md](../backlog.md)
- [decisions.md](../decisions.md)
- [memdio-issues.md](../memdio-issues.md)
- [rust-ai-tooling.md](../rust-ai-tooling.md)

Approved live Phase 6 control entry points:

- [phase6-docs-consolidation-plan.md](./phase6-docs-consolidation-plan.md)
- [phase6-c3-prep-fix-s24.md](./phase6-c3-prep-fix-s24.md)
- [phase6-execution-plan.md](./phase6-execution-plan.md)

Archive destination (post-signature, only for ARCHIVE CANDIDATE files):

- [`plans/archive/`](./archive/) — currently holds only [`CONSOLIDATION-SUMMARY.md`](./archive/CONSOLIDATION-SUMMARY.md); no candidate files have been moved yet.

Manifest (draft, pending signature):

- [`plans/c3-archive-manifest.json`](./c3-archive-manifest.json)

## Link gate / acceptance

Two distinct checks:

- **(a) README-local 0-FAIL check — PASSES.** Zero FAIL/WARN originate from `plans/README.md`. Verify with:
  `python3 scripts/check_relative_links.py --root .` filtered for `plans/README.md` (0 hits).
- **(b) Overall live/archive gate (`FAIL=0` on live docs) — NOT established under this draft.** KEEP LIVE
  records carry unresolved FAILs (e.g. `plans/work-p5-master-evidence-index-s24.md`,
  `plans/phase3-linux-targets.md`, `plans/phase3-wheel-matrix.md`), plus uncensused `.pytest-tmp` and
  `phase5-results` source-snapshot failures. The overall gate stays pending/blocked until those are
  resolved; this README task does not reclassify files (coordinate with the classifier/link-gate owners).

The overall run (`python3 scripts/check_relative_links.py --root .`) reports a nonzero FAIL count with
WARN=0; exact scanned-file/record figures drift as parallel reports land and are captured in the manifest's
`link_check` block. The stricter `scripts/c3_link_gate.py` (`python3 scripts/c3_link_gate.py --mode strict`,
and `python3 scripts/c3_link_gate.py --mode archive-warn --manifest plans/c3-archive-manifest.json`) is
pending (parallel dev B) and is not present at draft time.

## Ownership and next steps

- C3 owner: `C3-archivist (Q6=A lean index)`. C1/C3 ownership reconciliation is governed by `plans/work-p6-c3-lean-archive-prep-s31.md` (§3), `plans/phase6-c3-execution-plan-draft-fix-s27.md`, and `plans/phase6-c3-prep-fix-s24.md` (§2.1/§2.5). See manifest `governance` for the full list.
- **Before any `git mv`:** the manifest must be refreshed and **signed by the user**. The current manifest has `approval_date: null`, `status: PENDING USER SIGN-OFF`, `reviewers: []`. No move happens without that signature.
- Deferred C7 dependency: `release-cut-workflow.md` is DEFER/USER-GATED (no move even after signature). It is referenced here by name and is **not** an approved live entry point; do not link it as live.
- Manifest-signature workflow: (1) refresh full census/reference data; (2) run the gates and independent review; (3) user signs the exact final detached hash/revision; (4) execute only if the artifact and tree still match. Any later change to the manifest or tree requires a refresh and renewed approval. (Deferred rows are excluded — see [Classification legend](#classification-legend).)

## Out of scope

- No `git mv`, rename, delete, stage, commit, or push.
- No archive candidate files have been moved into `plans/archive/`.
- This file is a draft index; it does not itself assert anything that the signed manifest would not back.
