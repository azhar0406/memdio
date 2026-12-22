# Phase 5 CI evidence plan — per exit criterion: producer, retention path, file naming

Sources: `plans/phase5-exit-criteria.md` (criteria 1–16), `.github/workflows/ci.yml`
(the only workflow that exists today; `parity.yml` does not exist yet — H6 creates it).

## 0. Base conventions

- **Evidence root:** `phase5-results/` (new, mirrors the existing `phase4-results/`
  per-cell directory convention from decision v1797077669 → per-cell out dirs).
- **CI retention:** artifacts uploaded with `actions/upload-artifact@v4`,
  `if: failure()` for logs, `if: always()` for evidence files,
  `retention-days: 90` (parity evidence must outlive the default 90-day artifact
  window; nothing in ci.yml sets retention today — this is the first convention).
- **Local retention:** each criterion's command output (with command line, tool
  version, and date) redirected to its `phase5-results/` file, committed like the
  Phase 4 result bundles.
- **Name pattern:** `phase5-results/<criterion-id>-<short-name>.{txt,json}`
  plus `phase5-results/ci/<run-id>/<job>.log` for CI artifacts.

## 1. Per-criterion table

| # | Criterion | CI producer (workflow/job) | Local-only? | Evidence file under `phase5-results/` |
|---|---|---|---|---|
| 1 | Golden vectors stable (`gen_parity_goldens.py --check` → 0) | parity.yml, job `parity-python` (every cell) or a dedicated `goldens-check` step | **Local-only** per plan | `c1-goldens-check.txt` — command echo + exit 0 + regenerated-vs-golden diff (must be empty) |
| 2 | Rust byte parity (`cargo test --locked --test byte_parity`) | parity.yml, job `parity-rust` (ubuntu + macos) running `cargo test --locked --test byte_parity` | **Local-only** per plan | `c2-byte_parity-<os>.txt` (os ∈ ubuntu, macos); CI artifact `ci/<run-id>/byte_parity-<os>.log` |
| 3 | Python/native byte parity + authority/ECC guards (`MEMDIO_PARITY_REQUIRE=1 pytest tests/test_native_python_byte_parity.py`) | parity.yml `parity-python` job, cell `USE_RUST=1` only (the test asserts native import) | **Local-only** | `c3-native-python-byte-parity.txt`; CI artifact `ci/<run-id>/native-byte-parity-py3<minor>-<os>.log` |
| 4 | Codec matrix incl. normalization pin + MC3M framing | parity.yml `parity-python`, both `USE_RUST` values | **Local-only** | `c4-codec-matrix-USE_RUST{0,1}-py3<minor>-<os>.txt` — one file per matrix cell (16 total across criteria 4/5/6/7) |
| 5 | Determinism (fresh-process hashes + seed/order goldens) | parity.yml `parity-python`, both `USE_RUST` values (subprocess spawning works on runners) | **Local-only** | `c5-determinism-USE_RUST{0,1}-py3<minor>-<os>.txt` |
| 6 | Loader contract (`test_loader_pipeline_parity.py`) | parity.yml `parity-python`, both `USE_RUST` values | **Local-only** | `c6-loader-contract-USE_RUST{0,1}-py3<minor>-<os>.txt` |
| 7 | Opt-out leg parity (`USE_RUST=0` × matrix+determinism) | parity.yml — this is exactly the `USE_RUST=0` half of the matrix | **Local-only** | `c7-optout-leg-USE_RUST0-py3<minor>-<os>.txt` (same run as c4/c5 `USE_RUST=0` cells; one file, cross-referenced) |
| 8 | Native-required gate fails without wheel (scratch venv, nonzero exit) | parity.yml dedicated job `gate-red-leg` (ubuntu, single Python) — runs scratch venv after the wheel build, asserts `test $? -ne 0` | **Local-only** (needs a host without the wheel; CI always has one) | `c8-red-leg-scratch-venv.txt` — must show the pytest failure reason (native import absent) **and** exit ≠ 0; paired with c3 as the plan requires |
| 9 | No numeric tolerance in parity tests (inverted grep) | not CI-provable as a green check; run locally; could be added to parity.yml as a cheap lint step (H6 doesn't list it) | **Local-only** | `c9-no-tolerance-grep.txt` — full grep command + empty match set |
| 10 | No `_PyMC` framing authority (inverted grep) | same as 9 | **Local-only** | `c10-no-pymc-grep.txt` |
| 11 | No conditional ECC path (`! grep except ImportError`) + parity tests above | parity.yml green run implicitly proves the tests; the grep itself | **Local-only** | `c11-no-conditional-ecc-grep.txt` + pointer to c4 files |
| 12 | Rust verification loop (fmt --check, clippy -D warnings, test --locked, machete, deny) | rust.yml `rust-test` covers fmt+test only; **no clippy/machete/deny job exists today** | **Local-only** today | `c12-rust-verification-loop.txt` — all five command outputs; if ci.yml/rust.yml gains a lint job, split into `c12-{fmt,clippy,test,machete,deny}.txt` |
| 13 | CI parity matrix green on every claimed target | **parity.yml** — `gh run list --workflow=parity.yml --limit 1` success with all 16 jobs green; job list dump proves no silent target drop | **CI** (the one criterion CI produces) | `c13-parity-ci-run.json` — output of `gh run view <id> --json jobs,conclusion` saved; artifact `ci/<run-id>/matrix-jobs.json` |
| 14 | Phase 4 schema compatibility (`aggregate` fixture check) | none — Phase 4 harness runs locally/by runner | **Local-only** (fixture-based) | `c14-phase4-schema-fixture.json` — the fixture path, exact `run_repeats.py aggregate` invocation, and the asserted fields (`accuracy.*.status == PASS`, `wrong_fraction_max == 0.0`, `decode_errors_total == 0`, `known_divergences == []`) as key: value lines |
| 15 | PARITY.md ↔ test-suite filename set equality, no "approximate parity" | not CI-provable today (H6 could add a doc check step) | **Local-only** | `c15-parity-doc-set-equality.txt` — the comm-join output (must be empty both directions) + grep for the forbidden wording (must be empty) |
| 16 | No divergent shipped path / unapproved exception (manual review + decisions.md cross-check) | none — human review | **Local-only** | `c16-divergence-review.md` — list of reviewed code paths, each intentional deviation with its `decisions.md` entry id (e.g. S6/R3 exception per vote v1797096661 option B) |

## 2. Criteria only local runs can prove

1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16 — the plan explicitly marks
them "Local-only". CI (parity.yml) still runs 1–7 implicitly as green legs
(fresh subprocesses on hosted runners make determinism and red-leg 8 possible
in CI too, and running them there is cheap insurance), but the *evidence of
record* for these is the `phase5-results/` files, not CI artifacts. Only
**criterion 13** is genuinely CI-produced.

## 3. Naming summary (single source)

```
phase5-results/
  c1-goldens-check.txt
  c2-byte_parity-{ubuntu,macos}.txt
  c3-native-python-byte-parity.txt
  c4-codec-matrix-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt
  c5-determinism-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt
  c6-loader-contract-USE_RUST{0,1}-py3{11,12,13,14}-{ubuntu,macos}.txt
  c7-optout-leg-USE_RUST0-py3{11,12,13,14}-{ubuntu,macos}.txt
  c8-red-leg-scratch-venv.txt
  c9-no-tolerance-grep.txt
  c10-no-pymc-grep.txt
  c11-no-conditional-ecc-grep.txt
  c12-rust-verification-loop.txt        # or c12-{fmt,clippy,test,machete,deny}.txt
  c13-parity-ci-run.json
  c14-phase4-schema-fixture.json
  c15-parity-doc-set-equality.txt
  c16-divergence-review.md
  ci/<run-id>/*.log                      # raw CI logs, artifact-only, 90-day retention
```

Every evidence file must begin with: the exact command line, the tool version
(`python --version` / `cargo --version` / `rustc --version`), the host OS, and
the UTC timestamp — so a later reader can re-run it bit-for-bit.

## 4. Gaps in today's CI that the evidence plan exposes

1. `ci.yml` runs the whole suite without `MEMDIO_PARITY_REQUIRE`, so its green
   runs are *not* parity evidence; only parity.yml (H6) counts.
2. rust.yml has no clippy/machete/deny step — criterion 12 is local-only until
   a lint job is added.
3. No artifact retention convention exists in either workflow yet; parity.yml
   must establish it (90 days, `phase5-results/ci/<run-id>/` naming above).
4. Criterion 13's "no target silently dropped" proof needs the **job list**
   (`gh run view --json jobs`), not just the run conclusion — the JSON dump in
   `c13-parity-ci-run.json` is the evidence, not a green checkmark.
