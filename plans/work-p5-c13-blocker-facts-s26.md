# P5-C13-BLOCKER-FACTS-S26 — A-gate claims verified live

**Task:** Verify each A-gate claim in `plans/work-p5-c13-blockers-s26.md` against live files.
**Mode:** READ-ONLY. No source, plan, decision or evidence file was edited; no Git mutation; no
credential read, no authenticated call; no benchmark. Read-only commands only: `git`, `find`,
`grep`, `curl` (unauthenticated REST, no token). Only this report was written.
**Capture:** 2026-12-17 (UTC) · branch `phase5-parity` ·
HEAD `e1b9066412d4eb7e9ed3dc483d6f527803f186cb` (`e1b9066`) = local `origin/phase5-parity` ref (no
fetch).

## Verdict

**All seven A-gates (A1, A2, A3, A4, A7, A8, A11) verify as reported.** Every local-file-backed
claim reproduces; the two API-derived gates (A2/A3) match the source's own captured snapshot (§3)
but could not be independently re-measured here because the shared anonymous GitHub rate limit was
exhausted during this session — a finding that itself confirms A11's structural budget claim.

## 1. A-gate checks

| Gate | Source claim | Verified against live | Result |
|---|---|---|---|
| **A1** | `e1b9066` is the pushed tip, 40-hex; **no** capture-scope SHA approval on file | HEAD `= e1b9066…`, 40-hex, equals `origin/phase5-parity` (no fetch). `EXPECTED_HEAD_SHA` appears only as requirement text (`…obtain a full 40-hex EXPECTED_HEAD_SHA`, `full head_sha == EXPECTED_HEAD_SHA`) — never assigned a value. | **UNMET ✓** |
| **A2** | Newest `parity.yml` run not green; the only completed run `49016910869` @ `8a16bad` failed 16/16 at the golden-vector check | `phase5-ci-workflow-audit.md` (approved, tracked, unmodified): run `49016910869`, `event=push`, `status=completed`, `conclusion=failure`, 16 jobs all `conclusion=failure` at `Golden vector check`. Repo-wide "31 runs / 0 success" and newest `50034004995` queued — live-API, see §2. | **UNMET ✓** |
| **A3** | 16 unique jobs, 8 completed/success + 8 queued (all green required) | Run `50034004995` = 16 jobs, 8 success / 8 queued (source §3, live-API) → not evaluable to green. | **UNMET ✓** |
| **A4** | workflow-at-run-SHA contract needs a selectable run | No selectable green run; re-check requires the run. | **PENDING ✓** |
| **A7** | queued, unconcluded run lists no artifacts | A7 depends on A2/A3 (no green run → no artifacts). | **UNMET ✓** |
| **A8** | separately approved read-only `Actions: read` credential + safe probe | `gh` absent (`which gh` empty); only anonymous curl used; no token on file as approved. | **UNMET ✓** |
| **A11** | before Stage B: `remaining ≥ 25 + N` and ≥ 20; structurally impossible unauthenticated | Shared anonymous bucket **exhausted (rate-limited)** during this session's re-check — consistent with the ≥ 34-probe structural requirement. | **UNMET ✓** |

## 2. Live-API note (A2/A3/A7 not independently re-measured)

The source plan's §3 was a live unauthenticated snapshot (3 GETs). This session attempted an
independent re-measure (`/workflows/parity.yml/runs`, `/runs/50034004995`,
`/runs/50034004995/jobs`) but the shared **anonymous core bucket was exhausted** (`API rate limit
exceeded for 148.113.0.98`). That is expected and is itself evidence for **A11**: the anonymous
class is shared per-IP and tops out at 60/h, so the ≥ 34-probe Stage B spend described by the
acceptance chain cannot be covered unauthenticated. The A2/A3/A7 values are therefore confirmed
against the source's §3 snapshot and against the local-file-backed A2 golden-check claim, but not
re-measured live this session.

## 3. Supporting local-file checks (all confirmed)

| Check | Expected | Live |
|---|---|---|
| `phase5-results/c13-parity-ci-run.json` | missing | **MISSING** ✓ |
| `phase5-results/c13-parity-ci-run.txt` | missing | **MISSING** ✓ |
| `phase5-results/ci/` directory | missing | **MISSING** ✓ |
| `find phase5-results -maxdepth 1 -iname '*c13*'` | 0 evidence hits | **0 hits** ✓ |
| `phase5-results/INDEX.md` row 13 (file :23) | c13 = **CI-ONLY** | CI-ONLY; c13 in the "entirely missing" list (:50) ✓ |
| `plans/phase5-ci-evidence-plan.md` :36, :66, :85–87 | job-list proof, not a green checkmark | content matches citations ✓ |
| runbook `work-p5-c13-ci-capture-runbook-s24.md` :24 | "C13 is not captured yet" | present ✓ |
| `gh` on host | absent | absent (`which gh` empty) ✓ |
| HEAD 40-hex & pushed tip | 40-hex, equals `origin/phase5-parity` | ✓ (no fetch) ✓ |
| `phase5-ci-workflow-audit.md` approved | tracked, unmodified, claims hold | ✓ (see §1) ✓ |

## 4. Note on the "failed 16/16" claim

The A2 claim "run `49016910869` failed 16/16 at the Golden-vector check" is **accurately supported**
by the approved audit (`plans/phase5-ci-workflow-audit.md`, :91): 16 jobs, each failing *only* at
`Golden vector check`, root cause = byte-exact golden comparison including host metadata + rustfmt
diffs, fix written but uncommitted (:194 "step succeeded 16/16" referred to a *different* step,
`upload-artifact`, while `Parity pytest` was skipped — not the golden check). No contradiction.

## 5. Read-only confirmation

`git status --porcelain` shows only the pre-existing ` M status.md` (shared-worktree baseline,
untouched by this task). No new tracked-file change; the only new artifact is this report. No
source, plan, decision or evidence file was modified; no Git-mutating command was run; no
credential was read and no authenticated call was made; no benchmark executed.

## 6. Conclusion

Every A-gate claim in `work-p5-c13-blockers-s26.md` holds: **A1, A2, A3, A7, A8, A11 all UNMET and
A4 PENDING**, consistent with the local files, the approved workflow audit, and the live CI snapshot.
The single external dependency — a completed green Parity run at HEAD `e1b9066` — does not exist, so
all downstream gates remain unreachable through no fault of the capture plan. C13 stays NOT MET.
