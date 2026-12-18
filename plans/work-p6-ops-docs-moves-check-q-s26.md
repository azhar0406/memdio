# P6-OPS-DOCS-MOVES-CHECK-Q-S26 — path-existence check of `plans/phase6-ops-docs.md`

**Capture cutoff: 2026-12-17 16:10:31Z** (tree is under heavy concurrent authoring; all counts are instant-dependent).
Read-only run: only this report file was written. No source/plan/evidence edits, no git mutations, no benchmarks.

## 1. Target doc identity

| Property | Value |
|---|---|
| Path | `plans/phase6-ops-docs.md` |
| Size / lines | 32,963 B / 252 L |
| mtime | 2026-12-16 **12:27:45Z** |
| Tracked / worktree | tracked, clean (`git status --porcelain` on it returns empty) |
| Self-dated | `**Date:** … 2026-12-11`, `verified read-only, 2026-12-11` (§2 heading, :21) |
| Review coverage | **no `review-*ops-docs*` file exists** in `plans/` → the doc has never been reviewed, so it carries no verdict (per census convention only `review-*` files carry verdicts) |
| Sibling check report | `plans/work-p6-ops-docs-check-b-s26.md` exists (different task, not this file) |

The doc's own git-state claims (§2.4, :70–72) are already obsolete at this capture: it records branch
`phase0-ci-verify` / `git log --oneline -3` → `62096dd` / `6f7ba48` / `16c6208`; the live repo is on
`phase5-parity` at `e1b9066412d4…` (16 commits later, tip commit 10:41:26Z). `62096dd` is an ancestor of
the tip, so the chain is real but the "HEAD" label is a 5-day-old snapshot.

## 2. Method

Every path-shaped token in the doc (extension-suffixed: `md py txt json jsonl sh toml yml yaml rs lock cfg ini html csv`,
with optional directory prefixes, left-boundary `(?<![-\w/])` so `legacy-plans/x.md` is not mis-tokenised) was
extracted with its mentioning line numbers, then tested with `os.path.exists()` relative to the repo root.
Result: **93 distinct path-shaped tokens, 222 mentions — 12 present, 81 absent as written.**

Because the doc is a *planning* document, "absent" splits into three very different kinds. Classification below
uses the doc's own section context.

## 3. PRESENT as written (12)

| Path | Mention lines | Live |
|---|---|---|
| `README.md` | 40,104,123,199,236 | 13,663 B / 353 L, tracked (doc claims 13,253 B → drift) |
| `backlog.md` | 3,6,44,104,150,186,188,229,236 | 9,272 B / 118 L (doc claims 48 L) |
| `decisions.md` | 5,44,104,146,150,187,236,244 | 30,585 B / 206 L (doc claims 35 L) |
| `status.md` | 44,104,150,189,229,236,246 | 421,228 B / 1,664 L (doc claims 179 L) |
| `rust-ai-tooling.md` | 43,45,104,236,238 | 6,369 B (doc claims 6,169 B) |
| `plans/phase-plan.md` | 6,12,25,68,126,186,188,230,236 | present, tracked |
| `plans/phase0-risk-register.md` | 17 | present |
| `plans/phase4-claims-audit.md` | 123 | present |
| `plans/phase6-ops-docs.md` | 5,252 | present (self-reference) |
| `plans/release-cut-workflow.md` | 17,91,236 | present |
| `plans/stale-claims-inventory.md` | 17,117,134,236 | present |
| `memdio-rs/bench/run_bench.py` | 238 | present |

Six of the twelve are root files, but **none matches the doc's recorded size or line count**: every number in
§2.1 was measured at 2026-12-11 and every one has since moved (worst case `status.md` 179 L → 1,664 L).
The doc also calls `status.md`/`backlog.md`/`decisions.md` "all untracked" (:44) — all three are **tracked** now.

## 4. ABSENT as written (81), classified

**A. Root session-scatter the doc *claims exists at root* (§2.1, :25–47) — 10 paths, all gone.**
`e3-decision-request-review.md` (:29,103), `e4-runbook-result-accuracy.md` (:30,103),
`macos-wheel-check-proposal-review.md` (:31), `release-handoff-review.md` (:32),
`release-handoff-review-2.md` (:33,103), `wheel-link-validation-execution-review-2.md` (:34),
`wheel-link-validation-execution-review-2-caveats.md` (:35), `dev-result.md` (:41,161,230,236),
`rust-analyzer-crash.md` (:42,230), `rust-toolchain.toml` (:42, the "related open fix" reference).
Each of these basenames was searched with `find` across the whole tree (excluding `.git`): **0 hits anywhere**,
including inside the `phase5-results/source-snapshot*` copies. So the doc's §2.1 table is not stale-by-move,
it is describing files that no longer exist in any form in this checkout.

**B. Agent pointers (:45,105) — `AGENTS.md`, `GEMINI.md`: absent from working tree *and* from `HEAD`.**
The doc states "Agent pointers remaining after D-010 … are `GEMINI.md` … and `AGENTS.md`". Live root has 8 `.md`
files (`PARITY README backlog decisions memdio-issues phase5-report rust-ai-tooling status`), and neither pointer
is in `HEAD` (`git cat-file` reports no such blob). **FALSE as of this capture**, and the doc's headline count
"19 `.md` files" (:23) is 8 live — capture-scoped-stale, not FALSE (they were 19 at 2026-12-11 per D-010).

**C. `.cao-tasks/20261205-phase0-resume/` task-archive inventory (§2.2, :49–64) — directory ABSENT entirely.**
`.cao-tasks/` now contains only `verification/`. Every path the doc cites inside it is therefore absent:
`root-doc-triage-20261211.md` (:27,236), `HANDOFF-2026-12-11-supervisor-restart.md` (:42,47,72,236),
`HANDOFF-2026-12-10.md`/`HANDOFF-2026-12-11.md`/`release-handoff.md`/`-fix-log.md`/`-review-3.md` (:51),
`d5-deletion-readiness-20261211.md` (:47,103), the four runbooks `e4-wheel-rebuild-runbook.md` (:57),
`e5-preflight-runbook.md` (:58), `e6-execution-runbook.md` (:59), `next-session-runbook.md` (:60),
`postfix-SOURCE_HASHES.txt` (:62,92,101,125,236), `DELIVERABLES-INDEX.md` (:64,88,124,196,236),
`c-refreeze-plan-20261211.md`/`__init__.py`/`_loader.py`/`run_bench.py` (:62),
`e4-a37-buildtree-md5.md` (:64,122,124,172), `gate-ledger-recheck-20261211.md` (:85,117,122,236),
`branch-state-recheck-20261211.md` (:85), `stale-line-ref-sweep-part1/2.md` (:117,141),
`postfix-preflight-{a37,mac}.txt` (:124,146). The §2.2 counts ("691 entries, 641 `.md`, 209 `*-review*`…") are
unverifiable live: **the container is gone.** Note the §4.2 drift examples the doc picked as seeds for its
future sweep are drawn from this now-missing directory, and from `.cao-tasks/20261204-benchmark-machines/`
(`a37.py` :158,236; `dev-result.md` :87,159) — also gone.

**D. Correctly-labelled *proposals* (the doc never claims these exist) — 9 paths, absence is expected.**
`docs/release/runbook.md`, `docs/release/release-state.md`, `docs/release/ops.md`, `docs/release/README.md`,
`docs/release/evidence-index.md`, `docs/release/sweep-manifest.json`, `scripts/doc_drift_sweep.py`,
`scripts/a37.py`, `plans/phase6-runbook-merge-plan.md`. §3.1 (:78) says "execution-phase proposal; nothing
created now"; `docs/` live contains only `history/` (4 files) and `releases/phase0/` (9 files).
`scripts/` live contains only `check_relative_links.py`, `phase5_verify.sh`, `test_mac_runner_refusals.sh` (+`__pycache__`).

**E. Generated / evidence artefacts cited as existing (§4.2, §5.1) — absent.**
`phase3-wheel-matrix.md`-class generated outputs and the host-lifecycle artefacts: `mac-retry-result.md` (:161,236),
`c-e5-a37-upload.py`, `pull_a37_file.py`, `pull_mac_file.py` (:160), `c-capture-transfer.py` (:160,176),
`_file.py` (:176 — the doc's own `--file` example, a false positive), `file.md` (:141, prose example),
`drift-report.json` (:146, output of the not-yet-written sweep), `secrets-scan.md`, `stale-claims-sweep.md`.

**F. Prose fragments mis-tokenised as paths (false positives of my scanner, not doc errors).**
`-review.md` (:14), `-fix-log.md` (:51), `-review-3.md` (:51) — these are the doc's glob suffixes `e*-review.md`
etc.; `ops.md` (:100,176,178,187,244) is the doc's shorthand for the proposed `docs/release/ops.md`;
`release-state.md` (:100,140,210) likewise; `20261204-benchmark-machines/dev-result.md` (:87) and
`cao-tasks/...` forms are the same artefacts written without the leading dot. Counting these separately so the
headline stays honest: **of the 81 absent, ~14 are prose/shorthand fragments; ~9 are declared proposals; ~58 are
real repo paths the doc cites as existing that do not exist.**

## 5. Doc's quantitative claims checked

| Claim (line) | Doc value | Live at capture | Verdict |
|---|---|---|---|
| §2.1 root `.md` count (:23) | 19 (`ls -1 *.md \| wc -l`) | **8** | capture-scoped-stale (D-010 purge happened later) |
| §2.1 "7 files, 201 lines total" scatter (:25) | 7 root files | 0 of the 7 exist | **FALSE now** (they were there at capture date) |
| §2.2 task archive 691 entries / 641 `.md` (:51) | 691/641 | `.cao-tasks/20261205-phase0-resume` **absent**; `.cao-tasks` holds only `verification/` | unverifiable / gone |
| §2.3 `docs/` = `history/` + 4 files (:68) | 4 files | **VERIFIED** 4 files | ✓ |
| §2.3 `IMPLEMENTATION_PLAN.md` 2,080 B | 2,080 | 2,080 | ✓ exact |
| §2.3 `memdio-complete-plan.md` 37,024 B | 37,024 | **37,284** | stale by 260 B |
| §2.3 `MVP_PLAN.md` 2,051 B / `progress-checklist.md` 2,798 B | — | 2,051 / 2,798 | ✓ exact |
| §2.4 branch/HEAD | `phase0-ci-verify` / `62096dd` | `phase5-parity` / `e1b9066412d4` | capture-scoped-stale |
| §1d `docs/releases/phase0/*` canonical | 9 files | 9 files | ✓ |

## 6. Verdict summary

- **12 / 93** paths exist as written; **81** do not. Of the 81, only **~9** are honest forward-proposals; the rest
  are either (a) the `.cao-tasks/20261205-phase0-resume/` + `.cao-tasks/20261204-benchmark-machines/` artefacts —
  the whole task archive the doc treats as the durable home has been deleted, or (b) root-level session
  artefacts removed by the D-010/D5 clean-ups, or (c) prose fragments.
- **Load-bearing defect:** §2 "Current-state inventory (verified read-only, 2026-12-11)" is the doc's evidence
  base, and 3 of its 4 sub-inventories (§2.1 scatter, §2.2 task archive, §2.4 git state) no longer describe the
  live tree. Any execution chunk that acts on §5.1's "existing assets" (`a37.py`, `dev-result.md`,
  `pull_*_file.py`, `c-capture-transfer.py`) would fail on a missing source — the promote-to-`scripts/a37.py`
  design in §5.2 has lost its input.
- **Never reviewed:** no `review-*ops-docs*` file exists; the doc has no verdict on record, and `decisions.md`
  carries no entry for the ops-docs disposition (its §5 "Blocked on user decisions" set is unrecorded in
  `decisions.md`, the same pattern as C2-Q2/C4-D5/C13/C15/C16).
- **Nothing of the doc is executed:** `docs/release/`, `docs/README.md`, `scripts/doc_drift_sweep.py`,
  `scripts/a37.py`, `plans/phase6-runbook-merge-plan.md` all absent → Phase 6 ops-docs work is still plan-only.
