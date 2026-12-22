# PHASE5-COMMIT-PLAN — commit/push plan for reviewed Phase 5 fixes (session 23, 2026-12-17)

Read-only plan; no `git add`/`commit`/`push` was run by this task.
Branch: `phase5-parity` — currently **ahead 1** of `origin/phase5-parity`
(one unpushed docs commit `64fae9b`). Full working-tree baseline captured at
03:4x UTC: 15 tracked modified files, 97 untracked paths, all under
`deny.toml`, `phase5-results/` and `plans/` (`.venv/`, `memdio-rs/target/`
are git-ignored; no stray artifacts, no `*.tmp` leftovers).

## 1. Tracked modified files to stage (all are reviewed Phase 5 or Phase 6 work)

Phase 5 fix surface (Commit A):
- `.github/workflows/parity.yml` — CI matrix workflow changes (s23 audit fixes)
- `memdio-rs/src/dsp.rs` — unused `MC3M_CHANNELS` import removed (warning fix)
- `memdio-rs/src/lib.rs` — `mut ang` / unused `n` removed (warning fix)
- `memdio-rs/tests/byte_parity.rs` — `dead_code` + `non_snake_case` allowances
- `memdio-rs/tests/gen_parity_goldens.py` — `stable_document()` + Rust-token
  drift comparison (metadata provenance no longer causes host-pinned drift)
- `tests/_parity_native.py`, `tests/test_parity_native_locator.py` — active
  interpreter locator + ABI validation + 7 discovery tests
- `tests/test_codec_determinism.py`, `tests/test_native_python_byte_parity.py`,
  `tests/test_loader_pipeline_parity.py` — unused-import cleanup / loader test
- `scripts/phase5_verify.sh` — scope-honest verify gates (c12 chain, c14
  fixture gate, c16 evidence gate, c8 evidence retention, NOT PROVEN RESULT)
- `phase5-results/` (all 16 files) — regenerated evidence bundle with
  command/version/host/UTC/SHA headers (commit like the Phase 4 bundles)
- `plans/phase5-test-mapping.md`, `status.md` — docs consistent with the fixes
- `deny.toml` (new file — stage it!) with the one correction below

Phase 6 prep (Commit C, separate commit):
- modified: `plans/phase6-docs-merge-map.md`, `plans/phase6-execution-plan.md`
- untracked: all `plans/*phase6*.md`, `plans/archive/`

## 2. Untracked files to INCLUDE
- `deny.toml`
- everything under `phase5-results/` (INDEX.md, c1-, c2-, c3-, c8-, c9-, c10-,
  c11-, c12-*, c14-, c15- files, local-evidence.md already tracked)
- all `plans/work-p5-*-s23.md`, `plans/review-p5-*-s23.md`,
  `plans/review-phase5-*-s23.md`, `plans/review-phase5-verify-scope-session21.md`,
  `plans/phase5-ci-capture-recipe.md`, `plans/phase5-ci-workflow-audit.md`,
  `plans/phase5-index-task-report.md`, `plans/work-c12-audit.md`,
  `plans/work-golden-drift-fix.md`, `plans/work-ruff-fix.md`,
  `plans/work-link-check-session21.md`, `plans/work-p5-*` reports (Commit B)

## 3. Exclude
- `memdio-rs/target/`, `.venv/` (ignored), `.venv-scratch-crit8*` (deleted)
- any `phase5-results/*.tmp` if a verify run is interrupted mid-step 12
  (none present now)
- `/tmp/opencode/*` capture scratch (outside repo)
- do NOT stage `bench-results/`, `phase4-results/` — unchanged

## 4. Correction to include in Commit A (one-line, verified locally)
`deny.toml` `[licenses] allow` contains `"MIT/Apache-2.0"` — cargo-deny
0.22.3 rejects it (`error[custom]: invalid character(s)`; `/` is not valid in
an SPDX identifier). Verified: removing that single entry makes
`cargo deny check licenses bans sources` exit 0 (only
`license-not-encountered` warnings), and `MIT`/`Apache-2.0` are already
listed. Also recommend (optional Commit D): add `pyyaml` to the dev
dependency group in `pyproject.toml` (steps 6/13 of the verify script need
it; this host needed an undeclared `uv pip install pyyaml`).

## 5. Proposed commit messages
- A: `fix(parity): phase5 gate fixes — clippy/deny-clean sources, ABI-aware native locator, metadata-stable goldens, evidence headers, scoped verify script`
  body: cite review files (s21 verify-scope, s23 ci-workflow audit, c123
  evidence review), c3 re-run (11 passed @ SHA 64fae9b+dirty), deny.toml
  license-list fix, pyyaml env note.
- B: `docs(plans): session-23 phase5 work/review records and evidence audit trail`
- C: `docs(plans): phase6 prep, execution-plan sync and archive consolidation`

## 6. Verification before push (in order, all local, no benchmarks)
1. `sed -i` fix applied to deny.toml, then
   `cd memdio-rs && cargo deny check` (add advisories once the RustSec DB is
   reachable — needs network; licenses/bans/sources verified offline-clean).
2. `cd memdio-rs && cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked`
   — rerun clippy (its run3 failure was a transient kache daemon "Broken
   pipe", not a lint finding; expect clean).
3. `bash -n scripts/phase5_verify.sh && bash scripts/phase5_verify.sh`
   — expected: steps 1-8,10,11,13(supporting),14,15 PASS; 12 green after the
   deny fix + clippy rerun; RESULT PASS with explicit NOT PROVEN: criterion
   13 (recorded CI run), criterion 16 (manual divergence review artifact).
4. `MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_*parity*.py
   tests/test_codec_determinism.py tests/test_codec_parity_matrix.py` — green.
5. Re-capture any evidence whose header timestamp would be invalidated by the
   deny.toml edit (c12 transcript regenerates on the next verify run
   anyway).

## 7. Push boundary (explicit)
Authorized: `git push origin phase5-parity` (branch push only, fast-forward
of the ahead-1 plus new commits; **no force**).
NOT authorized: merging phase5-parity to main, tags, GitHub releases, PR
merge, branch deletion, and any CI re-trigger beyond the push itself (the
push will start a parity.yml run — that run's recorded success is exactly
the still-pending criterion 13 evidence; do not claim c13 until
`gh run list --workflow=parity.yml --limit 1` shows a successful
all-matrix-jobs run and is captured as
`phase5-results/c13-parity-ci-run.json`).
