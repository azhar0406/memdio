# Phase 7 P7-5 — untracked scratch census (s40) — LIST-ONLY, no deletes

UTC 2026-12-20T20:33:24Z · developer 3d3fc688 · Authority: APPROVED plan `plans/phase7-plan-s40.md`
chunk **P7-5** (review r3 APPROVED) — census/list-only; **deletes remain U9-blocked and this file
authorizes none**. Only this new file was created; no other file was deleted, moved, or modified;
no commits/push/tag; no release or remote ops.

## 1. Method and count equality

- One same-minute dump: `git status --porcelain` at **20:33:24Z** →
  `/home/node/tmp/opencode/p75-porcelain-s40.txt` (41 lines: **34 `??`** + 7 ` M`).
- Every one of the 34 `??` lines is classified in §3 → **assert count equality: 34 raw = 34
  classified (12 proposed-deletion + 9 retain-for-review + 13 concurrently-owned + 0 out-of-scope)**.
- The 7 ` M` tracked modifications are out of census scope (tracked, not scratch) — they belong to
  the P7-4 commit-scope discussion (U8-shaped user approval) and to their owners (`decisions.md`,
  `status.md`, `plans/work-p5-master-evidence-index-s24.md`, four `phase5-results/*` files).

Classification rules: **proposed-deletion** = self-evident scratch with no evidentiary value;
**retain-for-review** = dated session/work evidence pending an owner's review before any delete go;
**concurrently-owned** = active-stream deliverables/reviews (owner files may NOT be deletion
candidates); **out-of-scope** = `??` entries belonging to neither (none found).

## 2. Classification table (raw order, `??` line numbers from the dump)

| # | Path | Class | Basis (one line) |
|---|---|---|---|
| 1 | `.memq-batch2.sh` | proposed-deletion | 14-line memq helper snippet from the 2026-12-18 queue session; regenerable |
| 2 | `.memq-pending.sh` | proposed-deletion | same family as #1; queue state long consumed |
| 3 | `.pytest-tmp/` | proposed-deletion | pytest tmpdir scratch (baseline-venv runs); recreates on demand |
| 4 | `"2026-12-18 09:30:44"` | proposed-deletion | accidental-touch artifact named by a timestamp string; no readers found |
| 5 | `NEEDS_USER.md` | concurrently-owned | active user-facing asks file (P7-3 just rewrote it; its reviews #10/#12 pending disposition) |
| 6 | `memdio-rs-init-head.py` | proposed-deletion | head-version head-snippet captured for the 2517cb72 fixture diff; diff closed |
| 7 | `memdio-rs-lib-head.rs` | proposed-deletion | same capture family as #6 |
| 8 | `plans/phase6-c7-deferred-plan-fix5-s40.md` | concurrently-owned | my active P7-1 deliverable awaiting the fix5 r2 review disposition (#13) |
| 9 | `plans/phase7-plan-s40.md` | concurrently-owned | APPROVED Phase 7 plan (r3) — governing document, live |
| 10 | `plans/review-p7-3-needs-user-s40.md` | concurrently-owned | reviewer artifact (P7-3 stream) |
| 11 | `plans/review-p7-doc-drift-s40.md` | concurrently-owned | reviewer artifact (P7-2 stream) |
| 12 | `plans/review-p7-needs-user-s40.md` | concurrently-owned | reviewer artifact (P7-3 stream) |
| 13 | `plans/review-phase6-c7-deferred-plan-fix5-s40-r2.md` | concurrently-owned | NEW reviewer artifact on fix5 (appeared ~20:26Z); its verdict/action awaits a separate task, not this census |
| 14 | `plans/review-phase6-c7-deferred-plan-fix5-s40.md` | concurrently-owned | fix5 r1 review (CHANGES; corrections applied 20:26Z) — provenance retained |
| 15 | `plans/review-phase7-plan-s40-r2.md` | concurrently-owned | reviewer artifact (plan r2 cycle) |
| 16 | `plans/review-phase7-plan-s40-r3.md` | concurrently-owned | APPROVED plan review — governing authority, live |
| 17 | `plans/review-phase7-plan-s40.md` | concurrently-owned | reviewer artifact (plan r1 cycle) |
| 18 | `plans/s33-worker-test.txt` | retain-for-review | **reclassified per review §2**: `plans/c3-archive-manifest.json` marks it **KEEP LIVE**, approval **HOLD — PENDING USER SIGN-OFF**, 3 inbound refs from `status.md` (`:3908` creation record, `:3909` worker-dispatch diagnosis citation, `:3910` reviewer approval that it holds exactly one line `OK`) — retained diagnostic/approval provenance, pending owner/user disposition |
| 19 | `plans/work-p5-c15-rerun-s27.txt` | retain-for-review | Phase 5 C15 rerun capture — parity evidence pending owner review |
| 20 | `plans/work-p5-c16-probe-postfix.txt` | retain-for-review | Phase 5 C16 probe evidence (post-fix pair) |
| 21 | `plans/work-p5-c16-probe-prefix.txt` | retain-for-review | Phase 5 C16 probe evidence (pre-fix pair) |
| 22 | `plans/work-p5-c16-probe2-postfix.txt` | retain-for-review | Phase 5 C16 probe evidence (second pair) |
| 23 | `plans/work-p5-postfix-parity-run-s27.txt` | retain-for-review | parity run capture cited by gate 1b evidence chains |
| 24 | `plans/work-p6-c7-release-cut-read-s34.md` | retain-for-review | C7 release-cut read record — ops-docs provenance, keep until C7 closes |
| 25 | `plans/work-p6-c7-release-cut-task-s34.md` | retain-for-review | paired task record for #24 |
| 26 | `plans/work-p7-doc-drift-s40.md` | concurrently-owned | P7-2 drift report (active stream; its review is #11) |
| 27 | `scripts/doc_drift_sweep.py` | concurrently-owned | P7-2 deliverable under P7-2 ownership/handoff (fix-s27 §6 overlap documented in fix-s40 §6); not deletable, not P7-5-scope-editable |
| 28 | `tmp/` | proposed-deletion | scratch dir (C5 validator probes live in /home/node/tmp/opencode instead); stale |
| 29 | `tmp_c4_0.txt` | proposed-deletion | C4 wheel/verification scratch capture; C4 closed, conclusions committed elsewhere |
| 30 | `tmp_c4_1.txt` | proposed-deletion | same family |
| 31 | `tmp_c4_rust0.txt` | proposed-deletion | same family |
| 32 | `tmp_c4_rust1.txt` | proposed-deletion | same family |
| 33 | `tmp_c8_red_60.txt` | proposed-deletion | C8 red-leg scratch capture; red/green results committed in `phase5-results/` |
| 34 | `verdict-tally-s26.txt` | retain-for-review | vote-tally capture possibly consumed by the s26/s27 decisions register — verify consumption before deletion |

## 3. Rollup

| Class | Count |
|---|---|
| proposed-deletion | **12** (#1–4, #6, #7, #28–#33) |
| retain-for-review | **9** (#18–25, #34) |
| concurrently-owned | **13** (#5, #8–17, #26, #27) |
| out-of-scope | **0** |
| **Total = raw `??` count** | **34** (equality asserted, holds) |

- Proposed-deletion set ⊆ `??` minus concurrently-owned (**12** of 21 non-owned entries; the other **9**
  are held for review). **No deletes executed** — every removal needs the U9 per-path user go
  (`plans/phase6-user-gated-items.md:9-18`); destructive action is out of P7-5 scope by plan. The
  review confirmed no KEEP LIVE contradiction for the other 12 proposed paths either; every removal
  remains U9-blocked regardless of classification.
- Caveats: `verdict-tally-s26.txt` (#34) moves to proposed-deletion only after an owner confirms it
  was consumed; `NEEDS_USER.md` (#5) is a **user-facing** file — deletion is user-gated twice over.

## 4. Evidence (same-minute commands, UTC, rc)

| UTC | Command | Result |
|---|---|---|
| 20:33:24Z | `git status --porcelain > /home/node/tmp/opencode/p75-porcelain-s40.txt` | 41 lines; `grep -c '^??'` → 34; `grep -c '^ M'` → 7 |
| 20:33:24Z | `grep '^??' … \| nl -ba` | the 34 paths classified 1:1 in §2 |
| 20:34Z | `python3 scripts/check_relative_links.py --root . --strict` | rc 0 — `OK=556 WARN=0 FAIL=0` (gate green with this file present) |
| 20:34Z | `git diff --check` → `git diff --check`; `git status --porcelain -- plans/work-p7-scratch-inventory-s40.md` | rc 0; only `?? plans/work-p7-scratch-inventory-s40.md` added by this task. Re-count 20:34:18Z: 35 `??` — the single delta vs the 20:33:24Z dump **was then** the census file itself; §1/§3 equality stands unchanged |
| 20:37Z | `git status --porcelain` (re-count after edits; final addendum mtime 20:37:52Z) | **Corrected per review §3: 37 `??`, not 36** — 34 dump + my census (birth 20:34:05Z) + **two** r2 review artifacts: `plans/review-p7-doc-drift-s40-r2.md` (birth 20:34:21Z) and `plans/review-p7-needs-user-s40-r2.md` (birth 20:35:38Z, the omission in my first addendum). Both reviews are concurrently-owned, not deletion candidates. Reviewer's independent 20:39Z status: same **37 `??` + 7 ` M`**, no original path missing |
| 20:42:48Z | `git status --porcelain` (fresh re-count at correction time) | **38 `??` + 7 ` M`**: the 37 above + `plans/review-p7-scratch-inventory-s40.md` (this census' own review, born after the 20:37 recount, concurrently-owned). The original 20:33:24Z **34/34** snapshot stays untouched as the historical record; nothing was backdated into it |
