# WORK — P5 C13 CI capture runbook, verify (session 24)

**Task:** read `plans/work-p5-c13-ci-capture-runbook-s24.md` (20,682 B, DRAFT) plus the acceptance fix2 and the workflow, and verify its read-only commands, budgets and artifact expectations; list drift.
**Mode:** READ-ONLY. No GitHub/API call, no CI dispatch, no credential use, no source/workflow/evidence edit, no Git mutation. This file is the only write.
**Date:** 2026-12-17T10:32Z · **Branch:** `phase5-parity` @ `0eb083c` (advances between agents) · **Host:** Debian GNU/Linux 12, x86_64.

## 1. Verdict

**The runbook is substantially accurate; 5 drifts, none changing its safety posture.** Every reference to a document, line anchor and workflow fact that can be checked read-only reproduces, and the request-budget formula matches fix2 exactly. Drifts: one stale line-range citation, one line count that moved, one stale worktree-hash note, two terminological imprecisions and one unresolved (already flagged) budget ambiguity.

## 2. Document and line-reference checks

| Runbook claim | Check | Result |
|---|---|---|
| fix2 is 137 lines | `wc -l` = 137 | **confirmed** |
| fix (governing acceptance) is 378 lines, A1–A14 | `wc -l` = 378; A11/A13/A14 at `:335/:337/:338` | **confirmed** |
| recipe is 141 lines | `wc -l` = 141 | **confirmed** |
| review-c13 is CHANGES_REQUESTED | 13 lines, verdict line says so | **confirmed** |
| fix2-verify is 110 lines, textual only | `wc -l` = 110; "not yet fully unambiguous as an executable capture contract" at `:103` | **confirmed** |
| A11 budget text is `remaining >= 25 + N` and `>= 20` | fix `:335` | **confirmed** |
| A13 recheck and A14 verifier | fix `:337`, `:338` | **confirmed** |
| N = 34 + S + R with both checkpoints | fix2 §3.1 `:81-99` | **confirmed** (same table and bounds) |
| JUnit algorithm is testcase-based, wrapper totals excluded | fix2 `:101-128` | **confirmed** |

## 3. Read-only commands

- All commands in the runbook are GETs against `api.github.com` or `raw.githubusercontent.com`, plus local `grep`/`sed`/`sha256sum`/`stat`/`python` reads. No POST, dispatch, upload or Git write appears. **Read-only: confirmed.**
- Stage B commands (`archive_download_url`, `/actions/jobs/<id>/logs`) are reads but require the `Actions: read` credential; the runbook gates them behind P4 and a probe (fix `:267-276`).
- The runbook correctly relies on the validated `select.py` rather than hand-copied selection (recipe `:65`).

## 4. Workflow facts (`.github/workflows/parity.yml`, 217 lines)

| Runbook claim | Live file | Result |
|---|---|---|
| Triggers `push`, `pull_request`, `workflow_dispatch` | `:3-6` | **confirmed** |
| 16 cells, `fail-fast: false` | `:34-37` | **confirmed** |
| `actions/checkout@v4` first step | `:40` | **confirmed** (no `with:` inputs) |
| toolchain `1.85.0` | `:47-50` | **confirmed** |
| red leg only ubuntu/py3.11/rust=0 | `:121` condition | **confirmed** |
| failure upload `if: failure()`, `parity-failure-…`, 7 days | `:200-207` | **confirmed** |
| always upload `if: always()`, `junit-…`, 7 days | `:210-217` | **confirmed** |
| local worktree copy is reference only | `sha256 .github/workflows/parity.yml` = `1f46e543…`, identical to `HEAD` copy | **confirmed** (the runbook's "differed from HEAD in the fix2 observation" is historical; it matches now) |

The 7-day retention is confirmed twice; the evidence plan's 90-day requirement (`plans/phase5-ci-evidence-plan.md:10-13,83-84`) remains an open policy gap, as the runbook says.

## 5. Evidence-path state

`phase5-results/c13-parity-ci-run.json`, `.txt` and `phase5-results/ci/` are all absent at 10:32Z (`ls` exit 2). The runbook's "C13 is not captured yet" holds; nothing has been published.

## 6. Drift list

1. **Line-range citation, fix2 four-module rule.** Runbook §5 cites fix2 `:124-128` for the four-module requirement; the four-module text is exactly `:124-128`, but the final expected-skip explanation sentence runs to `:129`. Minor boundary note only.
2. **Line counts that move.** The runbook quotes fix2 at 137 lines: correct now, but fix2/verify documents are living files; re-count at execution.
3. **Stale worktree-hash note (§3, A7).** It says the local copy "differed from `HEAD` in the fix2 observation"; at 10:32Z the worktree file equals `HEAD` (`1f46e543…`). Historical note, not an error, but not a current fact.
4. **Terminology.** The runbook calls the attempt endpoint's response "all pages" while also requiring "one complete raw page" (it inherits fix2's wording); and `P_passed` was renamed per fix2-verify RC3.10 but §5 still says "executed count equals the pytest passed count", which is fine only if the reader knows it is `P_passed`.
5. **Budget ambiguity (already flagged in §6).** N includes the two probes, yet checkpoint 1 is evaluated after them; whether N counts from before the probes is unresolved. The runbook's conservative rule (subtract probes if spent) is sound, but fix2 does not decide it.

No drift found in: the N formula and both checkpoints, A11/A13/A14 anchors, the JUnit algorithm, the 16-cell names, the artifact names/retention, the red-leg condition, or the read-only nature of every command.

## 7. Files

| Path | Status |
|---|---|
| `plans/work-p5-c13-ci-capture-runbook-verify-s24.md` | This verify (new) |
| `plans/work-p5-c13-ci-capture-runbook-s24.md`, `plans/work-p5-c13-capture-acceptance-fix-s24.md`, `plans/work-p5-c13-capture-acceptance-fix2-s24.md`, `plans/work-p5-c13-capture-recipe-s24.md`, `plans/work-p5-c13-acceptance-fix2-verify-s24.md`, `plans/review-c13-capture-acceptance-fix-s24.md`, `.github/workflows/parity.yml`, `plans/phase5-ci-evidence-plan.md` | Read only |

Read-only. No GitHub/API call, no credential use, no workflow or evidence edit, no Git mutation.
