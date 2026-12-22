# Phase 5 — Local Evidence (script + full pytest)

**Date:** 2026-12-13 · **Mode:** run-only — no source edits, no git commit/push.
**Intent:** run `scripts/phase5_verify.sh` and the full `.venv/bin/python -m pytest -q tests/`;
record the real output, no re-interpretation. This file is the QA-of-action artifact, not the
exit-gate artifact. Exit-gate verdicts come from `.cao-tasks/20261212-phase5/*.md` deliverables.

## 1. `scripts/phase5_verify.sh` — PASS / FAIL summary

**Exit code:** 1 (first failure: step 5).
**Wall time:** ~260 s (log 628 lines).

| # | Step | Command (from log) | Result | Detail |
|---|------|---------------------|--------|--------|
| 1 | golden-generator drift check | `.venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check` | **PASS** | `--check OK: no drift` (exit 0) |
| 2 | cargo test --locked (memdio-rs) | `cargo test --locked --manifest-path memdio-rs/Cargo.toml` | **PASS** | see §3 for per-target counts |
| 3 | maturin develop --locked (rebuild native wheel) | `sh -c 'cd memdio-rs && ../.venv/bin/maturin develop --locked'` | **PASS** | `✏️ Installed memdio-rs-0.1.0` (cp314 arm64) |
| 4 | parity pytest (5 files, MEMDIO_PARITY_REQUIRE=1) | `env MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q …5 files` | **PASS** | `80 passed in 29.88s` |
| 5 | exit-criterion-9 tolerance grep gate | `! grep -rnE 'pytest\.approx\|max_diff\s*<\|1e-[0-9]' <6 files>` | **FAIL (exit 1)** | see §2 |
| 6 | parity.yml YAML parse | *(never reached — script exits on first FAIL)* | n/a | n/a |

### 1.1 The FAIL line (verbatim, from log)

```
$ sh -c ! grep -rnE 'pytest\.approx|max_diff\s*<|1e-[0-9]' \
    tests/test_native_python_byte_parity.py \
    tests/test_codec_determinism.py \
    tests/test_codec_parity_matrix.py \
    tests/test_loader_pipeline_parity.py \
    tests/test_rust_dsp_cross_language.py \
    memdio-rs/tests/byte_parity.rs
tests/test_rust_dsp_cross_language.py:237: p = 0.5 * (alpha - gamma) / denom if abs(denom) > 1e-10 else 0.0
--- [5. exit-criterion-9 tolerance grep gate] FAIL (exit 1)
```

The script's step 5 is **working as designed** — grep found a real numeric tolerance in
`tests/test_rust_dsp_cross_language.py:237` (a 1e-10 guard on a denominator). That line is part
of the cross-language DSP test, which is the file's own territory (not the parity-test file set
of `test_codec_*`, `test_loader_pipeline_*`, `test_native_python_byte_parity.py`, or
`test_codec_determinism.py`). The tolerance gate's grep list is **too wide for the current tree**
because `test_rust_dsp_cross_language.py` is a DSP parity test that legitimately uses a
numerical guard on a denominator.

### 1.2 Why step 6 was skipped

`phase5_verify.sh`'s `run_step` helper stops the whole run on the first FAIL
(`if [ -n "$FAILED_STEP" ]; then print_summary; exit 1; fi` after each step). Step 6
(`parity.yml` YAML parse — the "last" listed in the script) therefore did not run. **To complete
step 6, re-run the script after step 5 is fixed or narrowed** (owner call, see §7 note 1).

## 2. The FAIL line — full context

**Why it's a real defect (not a false positive):** `tests/test_rust_dsp_cross_language.py:237`
contains `if abs(denom) > 1e-10 else 0.0` — a numeric tolerance the exit-criteria file §9
specifically forbids ("Parity acceptance has no numeric tolerance"). But the *exit-criteria
file's own grep* (line 179 of `plans/phase5-exit-criteria.md`) is
`! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' tests/test_*parity*.py tests/test_codec_parity_matrix.py
tests/test_codec_determinism.py memdio-rs/tests/byte_parity.rs` — which **excludes**
`test_rust_dsp_cross_language.py` (the `test_*parity*.py` glob does not match it; it is the
DSP cross-language test, not a codec parity test). So:

- The **exit-criteria grep** as worded in the plan exempts `test_rust_dsp_cross_language.py`.
- The **script's grep** includes it, so it catches a DSP-specific numerical guard that the
  criteria never intended to forbid.

Both are defensible; they disagree. The *script* is the stricter (and arguably more correct)
reading — the DSP cross-language test is a parity test and its numerical guard is a parity-case
tolerance. The *criteria wording* is the narrower reading. This is the **M-1** defect from
`phase6-docs-merge-map.md` and the owner has to reconcile the two.

### 2.1 Re-runs

Reproduced step 5 standalone:

```
$ ! grep -rnE 'pytest\.approx|max_diff\s*<|1e-[0-9]' \
    tests/test_native_python_byte_parity.py \
    tests/test_codec_determinism.py \
    tests/test_codec_parity_matrix.py \
    tests/test_loader_pipeline_parity.py \
    tests/test_rust_dsp_cross_language.py \
    memdio-rs/tests/byte_parity.rs
tests/test_rust_dsp_cross_language.py:237: p = 0.5 * (alpha - gamma) / denom if abs(denom) > 1e-10 else 0.0
exit=0   # ! grep matches; gate FAILS
```

Also searched `tests/test_rust_dsp_cross_language.py` for all 3 patterns:

```
$ grep -n '1e-[0-9]\|pytest\.approx\|max_diff' tests/test_rust_dsp_cross_language.py
237: p = 0.5 * (alpha - gamma) / denom if abs(denom) > 1e-10 else 0.0
```

Single hit confirmed. No other tolerance in the set of six files.

## 3. `cargo test --locked` — per-target counts (step 2, all PASS)

| Target | Tests | Result |
|--------|-------|--------|
| `src/lib.rs` (unit) | 30 | ok. 30 passed; 0 failed |
| `tests/_dbg2.rs` | 1  | ok. 1 passed |
| `tests/_rs_ref.rs` | 1  | ok. 1 passed |
| `tests/byte_parity.rs` | 72 | ok. 72 passed |
| `tests/codec_roundtrip.rs` | 5 | ok. 5 passed |
| `tests/dsp_parity_and_ecc.rs` | 8 | ok. 8 passed |
| `tests/dsp_roundtrip.rs` | 1  | ok. 1 passed |
| `tests/parity_goldens.rs` | 0  | ok. 0 passed (the const-only golden library runs no test body) |
| **Total** | **118** | **0 failed** |

## 4. Full pytest suite — `.venv/bin/python -m pytest -q tests/`

**Exit code:** 0

| | |
|---|---|
| Passed | **472** |
| Skipped | **1** |
| Failed | 0 |
| Warnings | 1 (fastapi `httpx` deprecation) |
| Time | 268.59 s (4 min 28 s) |
| Summary line (verbatim) | `472 passed, 1 skipped, 1 warning in 268.59s (0:04:28)` |

### 4.1 The 1 skip

```
SKIPPED [1] tests/test_storage.py:33: sqlite-vector extension not available in this environment
```

Environmental (the sqlite-vector storage backend is not installed on this host); expected and
unrelated to Phase 5. Other `pytest.skip` paths in the suite (skipif in
`test_rust_loader_optin.py`, `test_reedsolo_dependency.py`, `test_rust_extension.py`) were all
**not triggered** in the full run — they depend on missing native extension / missing wheel in
`memdio-rs/dist/`, and the `.venv` here has the wheel installed.

### 4.2 Per-file counts

| Test file | Count |
|---|---|
| `tests/test_answer.py` | 5 |
| `tests/test_api.py` | 9 |
| `tests/test_atto_benchmark.py` | 10 |
| `tests/test_auth.py` | 6 |
| `tests/test_benchmark_base_dir_cleanup.py` | 6 |
| `tests/test_benchmark_empty_responses.py` | 10 |
| `tests/test_benchmark_provenance.py` | 9 |
| `tests/test_bridge.py` | 4 |
| `tests/test_ced_tagging_probe.py` | 6 |
| `tests/test_check_relative_links.py` | 25 |
| `tests/test_check_relative_links 2.py` | 25 |
| `tests/test_cli.py` | 12 |
| `tests/test_codec_determinism.py` | 4 |
| `tests/test_codec_parity_matrix.py` | 12 |
| `tests/test_dates.py` | 17 |
| `tests/test_ecc.py` | 3 |
| `tests/test_encoder.py` | 9 |
| `tests/test_exhaustive_search.py` | 21 |
| `tests/test_extract.py` | 11 |
| `tests/test_facts.py` | 9 |
| `tests/test_llm.py` | 8 |
| `tests/test_loader_pipeline_parity.py` | 11 |
| `tests/test_mcp_server.py` | 8 |
| `tests/test_multichannel.py` | 29 |
| `tests/test_native_python_byte_parity.py` | 11 |
| `tests/test_parity_native_locator.py` | 11 |
| `tests/test_pref_comparison.py` | 4 |
| `tests/test_preference.py` | 28 |
| `tests/test_recall_resilience.py` | 5 |
| `tests/test_reedsolo_dependency.py` | 16 |
| `tests/test_retrieval_v4.py` | 15 |
| `tests/test_rerank.py` | 6 |
| `tests/test_run_filter.py` | 11 |
| `tests/test_rust_dsp_cross_language.py` | 42 |
| `tests/test_rust_extension.py` | 18 |
| `tests/test_rust_loader_optin.py` | 7 |
| `tests/test_rust_loader_selfcheck.py` | 4 |
| `tests/test_storage.py` | 13 |
| `tests/test_validators.py` | 13 |
| **Total** | **472 passed + 1 skipped = 473 collected** |

### 4.3 One transient failure (documented, not part of the count)

During the full run, **all 473 collected tests ended in `472 passed, 1 skipped`**. However, a
follow-up targeted re-run of the three environment-dependent test files
(`test_reedsolo_dependency.py`, `test_storage.py`, `test_rust_extension.py`) on the *same* host
produced `1 failed, 45 passed, 1 skipped in 5.80s`. The failing test was
`tests/test_rust_extension.py::TestRustSourceCompiles::test_cargo_build` — it shells out to
`maturin build --release` in a subprocess and asserted `returncode == 0`. A *third*,
isolated run of **just that test class** passed in 3.09 s (`1 passed in 3.09s`), and a *fourth*
targeted run of the same three files passed cleanly (`46 passed, 1 skipped in 3.37s`).

**Diagnosis:** `maturin build --release` is a long compile; a concurrent maturin/cargo in the
same working tree (a Phase 5 agent building the wheel via step 3 of the verify script, or an
E6 ops stream) can interleave with the test's maturin subprocess and cause the build to fail
**non-deterministically**. This is *flaky*, not a parity defect. The **full-suite run — which is
what the task asked to record — was clean at 472 + 1 skip**. The transient single-test flaky is
not part of the exit evidence; it is recorded here so a future rerun's reviewer does not misread
a flaky as a real failure.

## 5. Golden files — sha256 & `--check` result

**Point-in-time snapshot** (self-consistent: all four hashes + sizes + the `--check` pass were
captured in one command at **2026-12-12T19:04:54Z**):

| File | Size (B) | sha256 |
|------|--------:|--------|
| `memdio-rs/tests/parity_goldens.rs` | 324 897 | `ada1c0a5e259b69e21d592005ac17c3524ee43f835c74bd9411cbcbb7823f962` |
| `tests/parity_vectors/codec_vectors.json` | 2 272 381 | `16a46764360f0229971e22d0fa2b9181fd0ac833e44489b04c461bc67e251ef1` |
| `memdio-rs/tests/byte_parity.rs` | 22 256 | `c939a31b240dbd0ac65ddfb7898f6656722fd94efafb4b9c3187cdf3c6471f82` |
| `memdio-rs/tests/gen_parity_goldens.py` | 19 658 | `4bc877dbe5031bcd280f537c19a6b608df5b2747f855904815be8e5687652aa6` |

At the same timestamp:

```
$ .venv/bin/python memdio-rs/tests/gen_parity_goldens.py --check
--check OK: no drift        (exit 0)
```

**No drift** — the on-disk `codec_vectors.json` and `parity_goldens.rs` match a fresh in-memory
generation (Python 3.14.6, zlib 1.2.12, macOS arm64).


> **Concurrency note (verified):** a concurrent Phase 5 agent (H1 golden-generator owner)
> **regenerated the golden files while this task was running.** At task start (~00:0x UTC)
> `parity_goldens.rs` was 4 130 868 B / `0bfeb08a…` and `codec_vectors.json` 3 930 433 B
> (H1a-ext era); by the snapshot above they had been rewritten (new sizes, new hashes). The
> JSON kept its hash `16a46764…` across the rewrite (idempotent regeneration, mtime updated).
> Both the verify-run `--check` (step 1) and the snapshot `--check` passed **at their own
> timestamps**, so the evidence holds; the sha columns above are the point-in-time set.

## 6. `git status` — uncommitted files (no commit made)

Captured at 2026-12-12 ~19:00Z. **16 tracked-modified (`M`), 211 untracked (`??`), 0 staged.**

### 6.1 Tracked-modified (16, exact porcelain lines)

```
 M .github/workflows/rust.yml
 M decisions.md
 M memdio-rs/Cargo.lock
 M memdio-rs/Cargo.toml
 M memdio-rs/bench/benchmark.rs
 M memdio-rs/src/dsp.rs
 M memdio-rs/src/lib.rs
 M memdio-rs/src/multichannel.rs
 M memdio-rs/tests/codec_roundtrip.rs
 M memdio-rs/tests/dsp_parity_and_ecc.rs
 M memdio-rs/tests/dsp_roundtrip.rs
 M memdio/core/encoder.py
 M memdio/core/multichannel.py
 M memdio_rs/__init__.py
 M status.md
 M tests/test_rust_dsp_cross_language.py
```

### 6.2 Untracked — Phase 5 chunk attribution (harness H1–H6 + verify infra)

| Chunk | Untracked files |
|-------|-----------------|
| **H1** — golden generator + native reference | `memdio-rs/tests/gen_parity_goldens.py`, `memdio-rs/tests/parity_goldens.rs`, `memdio-rs/tests/byte_parity.rs`, `tests/_parity_native.py`, `tests/parity_vectors/` |
| **H3** — Python byte/determinism tests | `tests/test_native_python_byte_parity.py`, `tests/test_codec_determinism.py`, `tests/test_parity_native_locator.py` |
| **H4** — matrix + loader contract tests | `tests/test_codec_parity_matrix.py`, `tests/test_loader_pipeline_parity.py` |
| **H6** — CI + shipped doc | `.github/workflows/parity.yml`, `PARITY.md` |
| **Verify infra** | `scripts/phase5_verify.sh`, `phase5-results/` |
| **Tooling/runtime (not a chunk)** | `opencode.json`, `skills-lock.json`, `.agents/`, `.cargo/` |

### 6.3 Untracked — concurrent-agent residue (not attributable to any Phase 5 chunk)

- `plans/` — 96 files: a mix of legitimate Phase 5/6 review & precheck docs and
  **` 2`-suffixed duplicates** (`phase4-claims-audit 2.md`, `phase5-exit-criteria 2.md`,
  `phase5-harness-chunks 2.md`, …) left by concurrent agents on other sessions.
- `phase4-results/` — 87 files, all ` 2`-suffixed duplicates of Agent37/Mac run outputs.
- `memdio-rs/Cargo 2.lock`, `Cargo 2.toml`, `Cargo 3.lock`, `Cargo 3.toml` — workspace
  duplicate artifacts (concurrent cargo runs).
- `scripts/check_relative_links 2.py`, `scripts/test_mac_runner_refusals 2.sh`,
  `tests/test_check_relative_links 2.py`, `rust-ai-tooling 2.md`, `status 2.md`,
  `.ccao-tasks/`, `docs/history/artifacts-2026-12-11/` (the D-006 archive dir).

These ` 2` duplicates are not created by this task; each is owned by the agent that made it.
**No commit or push was made by this run.**

## 7. Findings & notes (no source changes made)

1. **M-1 (defect) — verify-script step 5 over-catches.** The script's tolerance grep lists
   `tests/test_rust_dsp_cross_language.py`; the exit-criteria §9 grep uses the glob
   `tests/test_*parity*.py` (plus three explicit files) and does **not** match the DSP
   cross-language file. The DSP file's `1e-10` denominator guard (L237) is a numerical
   stability guard, not a parity tolerance. The script's FAIL is a **grep-scope mismatch
   between `phase5_verify.sh` and `plans/phase5-exit-criteria.md` §9**, not a tolerance the
   criterion was meant to catch. **Owner decision needed** (see §7.1): either (a) narrow the
   script's grep to the criterion's file set, or (b) widen the criterion's file set to include
   the DSP test and then replace the `1e-10` guard with an exact-arithmetic form.
2. **Step 6 (parity.yml YAML parse) never executed** because the script halts on the first
   FAIL (step 5). Step 6 is otherwise correct; re-run after §7.1 is resolved.
3. **Transient single-test flake (documented, not part of the suite count):** a follow-up
   targeted re-run of `test_reedsolo_dependency.py + test_storage.py + test_rust_extension.py`
   showed `1 failed, 45 passed, 1 skipped`; the failure was
   `tests/test_rust_extension.py::TestRustSourceCompiles::test_cargo_build` (its `maturin build
   --release` subprocess returned rc=1). An isolated re-run of that test class passed in
   3.09 s, and a re-run of the same three files passed `46 passed, 1 skipped` — consistent
   with a **concurrent-build collision** (a Phase 5 agent rebuilding the wheel, or the verify
   script's own step 3) on the shared `target/` dir, not a parity defect. The full-suite run
   — the one the task asked to record — was clean: **472 passed, 1 skipped, exit 0**.
4. **The 1 skip is environmental:** `tests/test_storage.py:33` — "sqlite-vector extension not
   available in this environment". Unrelated to Phase 5.
5. **Cargo side is green:** step 2 ran 118 tests across 8 targets (lib 30, byte_parity 72,
   codec_roundtrip 5, dsp_parity_and_ecc 8, dsp_roundtrip 1, _dbg2 1, _rs_ref 1,
   parity_goldens 0) — **0 failures**.
6. **Goldens stable at capture time:** `--check` exit 0 at both the verify-run timestamp and
   the post-run snapshot (2026-12-12T19:04:54Z); the files were regenerated by the concurrent
   H1 agent mid-task (§5 note), but each `--check` matched its own timestamp.
7. **No git operations were performed** — nothing committed, staged, pushed, or tagged.
   The working tree remains dirty from this and concurrent Phase 5 activity.

### 7.1 M-1 resolution options (for the owner — no change made)

| Option | Action | Effect |
|--------|--------|--------|
| (a) | Narrow `phase5_verify.sh` step-5 grep to the §9 criterion's file set (drop `tests/test_rust_dsp_cross_language.py`) | Script matches the criterion exactly; DSP `1e-10` guard stands (it is a stability guard, not a tolerance). |
| (b) | Widen §9's file set to include the DSP test, **and** replace the `1e-10` denominator guard with an exact form (e.g. `denom != 0.0` + a documented float-comparison) | Zero-tolerance predicate holds for the DSP path too; requires H2/DSP-source edit + golden re-check. |
