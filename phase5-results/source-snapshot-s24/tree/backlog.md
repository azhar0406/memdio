# Backlog — memdio

Updated: 2026-12-12 (session 8b — Phase 4 code work COMPLETE and reviewed; exit blocked on one user action)

Source of truth for ready work. `status.md` holds session state, `decisions.md` holds rulings.
Plan of record: `plans/phase-plan-r5.md` (supersedes r1–r4).

## Phase 4 — where it stands (read this first)

Local branch `phase4-repeats` tip **`d85980d`** (local only; nothing pushed, nothing merged). Chain: `ad91c42` → `7aa7bee` → `cdf908d` → `d85980d`.

Done and reviewed:
- All four review items closed: claims tool, manifest tooling (symlink escape), compose parity (incl. per-cell `--cell` mode), stats spec.
- Verdicts: claims r2 APPROVED · stats-spec r3 APPROVED · manifest r2 APPROVED · A37 runner r2 APPROVED · compose r4 APPROVED.
- Evidence at `cdf908d`: `pytest memdio-rs/bench` 2963 passed; `pytest tests` 398 passed / 1 skipped; ruff clean.
- Mac short + long artifacts present per-cell; Mac speedups reproduce bitwise-exactly; composed aggregates deterministic.

## BLOCKED ON THE USER (one action unblocks two items)

**`git push origin phase4-repeats`.** Both runners clone the public repo at a pinned commit, so:
1. the user-approved Agent37 repeat cell cannot start (`ad91c42`/`cdf908d` exist only locally), and
2. the long-cell `postfix-MANIFEST.txt` cannot be regenerated through the approved artifact process (ruling S8-1 in `decisions.md`).

Also still user-only: merge of `phase4-repeats` to `main`, tag, release, PyPI publish.

## Ready tasks (start here once the push is authorised)

0. **Mac runner hardening + wheel pins** (`plans/review-phase4-mac-run-20261212.md`, CHANGES_REQUESTED):
   - `mac_repeat_runner.sh:224` — `REPO_URL` is interpolated into a single-quoted heredoc; allowlist the public https GitHub URL and reject metacharacters (quote-breakout = arbitrary remote command execution).
   - Enforce the frozen wheel pins locally and on the host (the runner only prints `shasum` at `:260`); stage a `SOURCE_HASHES` manifest.
   - Correct the `phase4-results/mac/COMMAND.txt` wording: the wheels it lists (`884b3881…`, `5d08acd3…`) are **not** the frozen pins (`1b9f8aba…`, `48e58543…`); the pure wheel never executed. Measurements are still valid (native rebuilt from freeze-matching MD5s, Python paths byte-identical) but the provenance wording overstates.
   - Minors: cleanup failure should exit 1; kill the harness on timeout; `TMPDIR` under the cleaned tree; `SHA256SUMS` should cover attestation/COMMAND/archive/RELOCATION; unset `NO_PROXY`.

1. **Mac long-cell re-run** at the pushed pin (5 rounds, per-cell out dirs) to regenerate the long MANIFEST paths; then `verify_manifest` must be CLEAN for both cells.
2. **Agent37 cell**: one instance, `cao-ctl track add agent37 <id> ...` at creation, `--rounds 5 --workload both`, pull to `phase4-results/a37/<workload>/`, delete, verify 404, `track done`, `cleanup check` CLEAN. Preflight is green apart from the missing remote pin (`.cao-tasks/20261212-phase4/a37-preflight.md`).
3. **Phase 4 exit audit re-run** after 1 and 2 → expect 10 PASS / 0 PARTIAL / 0 PENDING.
4. **Phase 5 start** (harness chunks are planned): `plans/phase5-harness-chunks.md` (H1–H6, review items applied), `plans/phase5-parity-test-matrix.md` (21 concrete tests), `plans/phase5-exit-criteria.md`, `plans/phase5-module-map.md`.
5. **Phase 6 start**: `plans/phase6-execution-plan.md` + `plans/phase6-chunk-precheck.md` (C1/C3 runnable now, C2 user-gated), consolidation dry run approved with a must-not-automate list.

## Open non-blocking findings carried forward

- A37 runner parity gate ignores a backend `available` flag (r2 residual).
- `order.realised=null` while alternation is claimed (artifact schema check).
- Raw-gate dirs are absent from the manifests — producer/spec defect (ruling 2, S8-1).
- Phase 5 precheck had two citation defects; both fixed and re-verified.

## Current state

- **Phase 0** — released. E1–E6 complete; E5 GREEN 18/18 both hosts; E6 4/4 accepted under the ratified E3=B contract.
- **Phase 1** — complete. Release cut: annotated tag `v0.2.0` at `b2467ac`, both phase0 branches pushed, GitHub Release published (12 assets). `main` untouched at `c1c4848`. No PyPI publish.
- **Phase 2 (Python CI green-up)** — IN PROGRESS this session. Root causes found and fixed in the working tree (not committed):
  - `.github/workflows/ci.yml:24` installs `.[search,dev,benchmark]` (Option A) so `openai` is present.
  - `pyproject.toml` pins `mcp>=1.0.0,<2` (mcp 2.x removed the v1 `Server.list_tools` decorator API).
  - `benchmarks/longmemeval/*` import `openai`/`dotenv` lazily; `tests/test_llm.py` uses `pytest.importorskip("openai")` (Option B2 hardening).
  - Local suite: 408 collected, 407 passed, 1 skipped; openai-blocked simulation collects cleanly.
- **Claude docs removed** 2026-12-12 (D-010): `CLAUDE.md`, `WARP.md`, `CLAUDE_INTEGRATION.md`, `.claude/`.

## Ready tasks — session 5 (IN PROGRESS)

| ID | Task | Owner | Output | State |
|---|---|---|---|---|
| V | Final Phase 2 verification | d7c96077 | `.cao-tasks/20261212-phase2/final-verify-report.md` | DONE — all checks pass |
| FIX-R2 | Fix `phase1-gate-execution.md` stale status + encode E3=B pass criteria | 39ec0cd2 | edits that file | DONE |
| FIX-R3 | Repoint `phase3-wheel-matrix.md` citations to phase-plan-r5 | 4f401110 | edits that file | DONE |
| FIX-D10a | Remove deleted-Claude refs from `phase6-ops-docs.md` | 027e2a31 | edits that file | DONE |
| FIX-D10b | Supersession banners on `phase-plan.md`, `phase-plan-r4.md` | b0dd3b63 | edits those files | DONE |
| P2-REV-C | Review Phase 2 CI fix diff | 21c40abb | same | DONE — APPROVED |
| P2-REV-D | Review D-13 lazy-import diff | 756eb74f | same | DONE — APPROVED |

## Delivered this session

- `plans/phase1-exit-audit-20261212.md` — PASS 7/7 (3 caveats).
- `.cao-tasks/20261212-phase2/d2-list-tools-report.md` — mcp 2.x root cause + pin.
- `.cao-tasks/20261212-phase2/d4-ci-extras-vs-guard.md` — decision analysis (Option A vs B2).
- `.cao-tasks/20261212-phase2/d13-lazy-import-report.md` — B2 hardening.
- `.cao-tasks/20261212-phase2/d1-ci-extras-report.md` — Option A report.
- `plans/phase2-failure-inventory.md`, `plans/phase3-ci-matrix-analysis.md` (reviewed APPROVED),
- `plans/phase4-repeat-protocol.md`, `plans/phase5-harness-verify.md`,
- `plans/phase6-stale-claims-20261212.md`, `plans/phase6-docs-consolidation-plan.md`, `plans/readme-link-check-20261212.md`, `plans/phase-plan-r5.md`.
- Reviews: R-1 (phase2 plan, CHANGES_REQUESTED), R-2b (phase1 gate execution, CHANGES_REQUESTED), R-3 (phase3 wheel matrix, CHANGES_REQUESTED — 1 blocking), R-3c (phase3 matrix analysis, APPROVED), R-4 (phase-plan-r4 staleness, CHANGES_REQUESTED).

## Phase 2 result

Pushed to `origin/phase2-python-ci` (`ceced5f`), user-authorized. GitHub Actions **GREEN**: CI 3.11/3.12/3.13 success + Rust success — Phase 2 exit criterion met. `openai` ceiling `<3` added to benchmark and dev extras (llm extra unchanged).

## Phase 3 — wheel/target matrix (MERGED to main a10e43e; reviews closed)

Delivered and green: rust.yml interpreter guard + wheel-tag assertion (8 distinct wheels), release matrix 6 native + 1 pure, all docs/reviews. Remaining review items being closed.

## Phase 4 — repeat/parity program (IN PROGRESS; harness APPROVED; Mac short run COMPLETE)

Implement `run_repeats.py` + tests, orchestration spec, stats spec, Mac/Agent37 repeat runbooks, requirements map; review the harness. Execution on remote hosts awaits explicit user allow.

## Next after this round

1. Fix the four open Phase 4 review items and the 3 red tests in `memdio-rs/bench` (see `status.md` §Session 7 plan).
2. Run the Agent37 repeat cell on ONE approved instance (track -> run -> delete -> track done -> cleanup check CLEAN).
3. Then Phase 4 exit audit re-run, results commit, and the (user-gated) push/merge.

## Blocked on the user

1. Whether to merge `phase2-python-ci` into a release line / `main`.
3. `main` promotion, new tags/releases, PyPI publish.
4. Agent37/Mac remote sessions (none needed for Phase 2).

## Explicitly forbidden right now

- Benchmarks on the local machine.
- Remote host access or credentials without authorization.
- Push/tag/release.
## Ready tasks — start of Phase 5 (after the user says go)
Phase 4 is complete and pushed at `27976d7`; evidence of record is `phase4-results/mac2`, `phase4-results/a37`, `phase4-results/composed2`, and the R6 audit in `plans/phase4-exit-audit.md`.
1. H1 harness chunk per `plans/phase5-harness-chunks.md` + `.cao-tasks/20261212-phase5/h1-h6-checklist.md` (one developer per chunk, no shared files).
2. H2–H6 the same way, chunk by chunk; each chunk gets its own test file.
3. Parity test matrix: implement the 21 tests in `plans/phase5-parity-test-matrix.md` against the current postfix parity schema.
4. Reviewer pass over each chunk as it lands; Phase 5 exit per `plans/phase5-exit-criteria.md` (`.cao-tasks/20261212-phase5/exit-criteria-checklist.md`).
5. Phase 6 items first: deferred residuals F3a/b/c, N1–N3 (`.cao-tasks/20261212-phase4/residual-disposition.md`), must-not-automate checklist already APPROVED.
User-only: merge `phase4-repeats` → `main`, tag, release, PyPI publish.
