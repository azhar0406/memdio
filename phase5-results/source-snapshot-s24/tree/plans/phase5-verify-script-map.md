# Phase 5 — `scripts/phase5_verify.sh` → exit-criteria map

**Date:** 2026-12-13 · **Mode:** QA/planning only — no source changes, no git operations.
**Inputs read (verbatim):** `scripts/phase5_verify.sh` (85 lines, 2,753 B) and
`plans/phase5-exit-criteria.md` (29 lines, 16 numbered criteria + a "May be deferred" list).
**Rule of record:** exit-criteria file L3 — "A CI criterion requires recorded workflow results,
not merely a local pass."

---

## 1. Script steps (as they are on disk)

The script runs `run_step` for **six** labelled steps from the repo root, stops on the first
failure (per-step `|| true` keeps `rc` in `$?` for the label / exit), and prints a PASS/FAIL
summary; the final `[ -z "$FAILED_STEP" ]` line carries the script's own exit code.

| Step | Label | Command (exact, from disk) | Parity-test files it would touch | Note |
|------|-------|----------------------------|----------------------------------|------|
| 1 | `golden-generator drift check` | `$PY memdio-rs/tests/gen_parity_goldens.py --check` | — | H1-owned generator; `--check` re-generates in memory and diffs `codec_vectors.json` + `parity_goldens.rs`. |
| 2 | `cargo test --locked (memdio-rs)` | `cargo test --locked --manifest-path memdio-rs/Cargo.toml` | runs `memdio-rs/tests/*` (incl. `byte_parity.rs`) | Whole-workspace `cargo test`, not scoped to `--test byte_parity`. |
| 3 | `maturin develop --locked (rebuild native wheel)` | `sh -c 'cd memdio-rs && ../.venv/bin/maturin develop --locked'` | — | Rebuilds the in-venv native wheel for the Python side. **No exit criterion names this as required proof.** |
| 4 | `parity pytest (5 files, MEMDIO_PARITY_REQUIRE=1)` | `env MEMDIO_PARITY_REQUIRE=1 $PY -m pytest -q tests/test_native_python_byte_parity.py tests/test_codec_determinism.py tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py tests/test_rust_dsp_cross_language.py` | all five | Runs the array `PARITY_TESTS` with `MEMDIO_PARITY_REQUIRE=1`. **No `-k` / C6 exclusion** (see §4 / §6 C-2). |
| 5 | `exit-criterion-9 tolerance grep gate` | `! grep -rnE 'pytest\.approx\|max_diff\s*<\|1e-[0-9]' tests/test_native_python_byte_parity.py tests/test_codec_determinism.py tests/test_codec_parity_matrix.py tests/test_loader_pipeline_parity.py tests/test_rust_dsp_cross_language.py memdio-rs/tests/byte_parity.rs` | 5 `.py` + `byte_parity.rs` | Tolerance grep expanded to the 5 parity files + the Rust golden test. |
| 6 | `parity.yml YAML parse` | `$PY -c "import yaml; yaml.safe_load(open('.github/workflows/parity.yml'))"` | — | YAML syntax check only; does **not** assert a green CI matrix run. |

---

## 2. Script step → exit criterion → owning chunk

| Script step | Exit criteria it covers | Owning chunk(s) |
|-------------|-------------------------|-----------------|
| Step 1 `gen_parity_goldens.py --check` | **S1** *Golden vectors are stable* | **H1** (golden generator + `tests/_parity_native.py`) |
| Step 2 `cargo test --locked --manifest-path memdio-rs/Cargo.toml` | **S2** *Rust byte parity passes* | **H2** (`memdio-rs/tests/byte_parity.rs`). Side coverage of **S5** Rust-side, partial **S12** (`cargo test --locked` only). |
| Step 3 `maturin develop --locked` | **No exit criterion names it as required proof** — it is the build the Python-side tests in criterion 3/5/6 depend on. | **H1** (wheel build infra) / general *test harness* pre-step. Treated as **auxiliary** below. |
| Step 4 `pytest -q` (5 files, `MEMDIO_PARITY_REQUIRE=1`) | **S3** Python/native byte parity + authority/ECC guards; **S4** codec matrix (normalization + MC3M); **S5** determinism; **S6** loader contract; **S7** opt-out/fallback leg (the `MEMDIO_USE_RUST=0` matrix cells, run as the fallback matrix run). Also *partial* **S10** (asserts no `_PyMC` inside the test-file set — the proof grep is separate, see §2 note below). | **H3** (byte/determinism loaders), **H4** (matrix + loader contract), **H5** (normalization pin `test_mem3_signal_normalization_pinned`), **H6** (cross-language DSP inside `test_rust_dsp_cross_language.py`). |
| Step 5 tolerance grep | **S9** *Parity acceptance has no numeric tolerance* | **H6** (zero-tolerance gate; the grep convention belongs to the harness/H6 chunk). |
| Step 6 `parity.yml` yaml parse | **S13** *CI parity matrix is green* — only the **YAML-syntactic** half. It does **not** verify a recorded green CI run. | **H6** (CI workflow). |

### Where the script is a superset / subset of a criterion

- **S2 vs Step 2:** the script runs the *whole* `cargo test --locked` workspace; criterion 2 asks *specifically* for `cargo test --locked --test byte_parity`. Superset coverage — passing the step implies the criterion. (Noted; not a gap.)
- **Step 5 vs S9:** criterion 9's inline proof uses `tests/test_*parity*.py` (a glob that drops `test_native_python_byte_parity.py` if it has no "parity" in the name — it does, so it stays) + `test_codec_parity_matrix.py` + `test_codec_determinism.py` + `byte_parity.rs`. The script names the five files *explicitly*, which is the wider and safer set. **Aligned** (script is the correct reading of S9).
- **S10 vs Step 5:** criterion 10 is a *separate* proof (`! grep -rn '_PyMC' … PARITY.md`). The script does **not** run the `_PyMC` grep at all. S10 is covered by **no script step** — see §3.

### "Owning chunk(s)" — how it was decided

The H1–H6 chunk split is inherited from `plans/phase5-harness-chunks.md` (the file that owns
`byte_parity.rs`, `gen_parity_goldens.py`, the four parity `.py` files, the cross-language DSP
test, and `parity.yml`). The exit-criteria file assigns owning chunks at the *exclusion* level
(H1 "no golden" for `parity.yml`), so each script step is mapped to the chunk whose *test file*
or *artifact* it exercises:

- Step 1 → H1 (generator is H1-owned).
- Step 2 → H2 (`byte_parity.rs` is H2-owned); side-covers H5's Rust-side pin and S12's Rust loop.
- Step 3 → H1 / harness (build for the Python leg).
- Step 4 → H3/H4/H5/H6 (the four files' owners; `test_rust_dsp_cross_language.py` is H6's DSP
  cross-language parity test).
- Step 5 → H6 (the zero-tolerance grep gate is H6's).
- Step 6 → H6 (CI workflow).

---

## 3. Exit criteria with **no** script step (coverage gap)

| Crit | Heading (abridged) | Proof in exit-criteria | Status vs script |
|------|--------------------|------------------------|-------------------|
| **S7** (part) | Opt-out/fallback leg | script's Step 4 runs the matrix **without** `MEMDIO_USE_RUST=0` env | **PARTIAL** — criterion 7 explicitly asks for `MEMDIO_USE_RUST=0` on the matrix/determinism files; Step 4 omits that env. See §6. |
| **S10** | No `_PyMC` framing authority remains | `! grep -rn '_PyMC' tests/test_*parity*.py tests/test_codec_parity_matrix.py PARITY.md \| grep -v 'DSP'` exits 0 | **UNCOVERED** — the script has no `_PyMC` grep anywhere. |
| **S11** | No conditional ECC wire-format path remains | `! grep -n 'except ImportError' memdio/core/encoder.py` exits 0 | **UNCOVERED** — the script never greps `memdio/core/encoder.py`. The trailing "parity tests above pass" part is covered by Step 4, but the *proof grep* is not. |
| **S12** (Rust verify loop) | `cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo test --locked && cargo machete && cargo deny check` exits 0 | Step 2 covers `cargo test --locked` **only**; **fmt**, **clippy**, **machete**, **deny** are all absent | **PARTIAL** — 1 of 5 sub-gates. |
| **S13** | CI parity matrix is green for every claimed target | `gh run list --workflow=parity.yml --limit 1` — a *recorded* green CI run | **PARTIAL** — Step 6 only does YAML parse (L3's rule: CI criterion needs recorded workflow results, not a local parse). No `gh`/CI check in the script. |
| **S14** | Phase 4 schema remains compatible | `python memdio-rs/bench/run_repeats.py aggregate …` fixture check | **UNCOVERED** — bench/schema fixture check not in the script. |
| **S15** | Shipped parity documentation matches the test suite | set-equality of `PARITY.md`-listed files vs `tests/test_*parity*.py` + no "approximate parity" wording | **UNCOVERED** — no doc/test-file set comparison in the script. |
| **S16** | No divergent shipped path or unapproved exception remains | manual code-path review; every deviation has a `decisions.md` entry + Phase 5 evidence | **NOT SCRIPTABLE** — manual review; a script cannot satisfy this. Deliberately outside the script by design. |

### §4/§5: counts

- **Total criteria:** 16
- **Full (script step supplies the named proof):** S1, S2, S3, S4, S5, S6 = **6**
- **Partial (script step supplies the execution but not the complete named proof):** S7, S12, S13 = **3**
- **Uncovered / manual:** S10, S11, S14, S15, S16 = **5**

---

## 4. Where the script is *stricter* than a criterion (supersets / extras)

| Script behaviour | vs criterion | Verdict |
|------------------|--------------|---------|
| Step 4 runs **without** a `-k` / C6 exclusion | `plans/phase5-harness-chunks.md` H4 + `plans/phase5-golden-size-audit.md` C6 deferral: "signal-level 1 MiB cases are deferred; 1 MiB remains byte-layer only" → C6_1MIB is excluded from local signal-level nightlies | **Potential over-coverage**: if a `test_c6_1mib`-style case exists in `test_rust_dsp_cross_language.py` and tries to run at 1 MiB in Step 4, the script runs it where the plan says it should not. The script is *stricter* (fuller) than the exit criterion 4's language, which does not exclude C6. **Recommendation:** add `-k "not test_c6_1mib"` (or the actual C6 test id) to Step 4, *or* document that C6 is intentionally covered at the byte layer in `byte_parity.rs` (already H1/H2) and excluded from the Python DSP leg. *(Note for the owner; no change made here — QA only.)* |
| Step 5 greps **all five** parity `.py` files, not just the S9 glob | S9's inline glob `tests/test_*parity*.py` | **Alarmed (not a gap)** — the explicit 5-file list is the *correct* expansion of S9 (keeps `test_native_python_byte_parity.py` even if a future rename drops "parity"). No action. |
| Step 3 (`maturin develop --locked`) | No criterion requires it as proof. | **Extra / auxiliary** — safe; it is the build prerequisite. No criterion step exists for it. Documented here as *auxiliary*. |
| Step 2 is whole-workspace `cargo test --locked` | S2 = `--test byte_parity` only; S12 = one of five gates. | **Superset** — passing Step 2 satisfies S2's Rust-side execution. Combined with S12's missing 4 gates (fmt/clippy/machete/deny), the Rust verification loop is *incomplete* (see §3). |

---

## 5. Where the exit criteria are *stricter* than the script (gaps to fill)

These are the **uncovered or partially-covered** items from §3, restated as "script adds
nothing the criterion requires" — i.e. the criterion's proof is **not** matched by any script
step:

| Crit | Gap wording | Owning chunk (from §2 logic) |
|------|-------------|------------------------------|
| **S7** | Step 4 does not set `MEMDIO_USE_RUST=0`. Criterion explicitly requires the opt-out/fallback leg on the matrix + determinism files. | H4 (matrix contract) / H6 fallback split. |
| **S10** | No `_PyMC` grep anywhere in the script (criterion proof: `! grep -rn '_PyMC' … PARITY.md \| grep -v 'DSP'`). | H6 (DSP authority cleanup; `_PyMC` is the DSP naming authority). |
| **S11** | No `except ImportError` grep on `memdio/core/encoder.py`. | H5 / general encode-path (ECC always-on guard). |
| **S12** | `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, `cargo machete`, `cargo deny check` all absent. | H2/Rust tooling (rust-ai-tooling.md routing). |
| **S13** | No recorded-CI-run verification. Step 6 is only a YAML parse; L3 requires "recorded workflow results, not merely a local pass". | H6 (CI workflow). |
| **S14** | No `memdio-rs/bench/run_repeats.py aggregate` schema fixture check. | H6 / bench (Phase 4 aggregate schema). |
| **S15** | No doc-vs-test-file set-equality check, and no "approximate parity" wording check. | H6 (document ownership; PARITY.md). |
| **S16** | Manual; not scriptable by design. | Supervisor review. |

---

## 6. Consolidated gap list (the deliverable's "which criteria fail / are incomplete")

| # | Criterion | Script gap | Owning chunk | Severity |
|---|-----------|-----------|--------------|----------|
| **G-1** | **S7** opt-out/fallback leg | Step 4 omits `MEMDIO_USE_RUST=0` on the matrix/determinism files | H4 + H6 | MEDIUM (criterion explicitly named; script misses it) |
| **G-2** | **S10** `_PyMC` authority | No `_PyMC` grep anywhere in script | H6 | MEDIUM (proof grep simply missing) |
| **G-3** | **S11** `except ImportError` in `memdio/core/encoder.py` | No such grep | H5 / general | MEDIUM (proof grep simply missing) |
| **G-4** | **S12** Rust verify loop | 4 of 5 sub-gates missing (fmt, clippy, machete, deny) | H2 / Rust tooling | HIGH (S12 is 1-of-5 only as-is) |
| **G-5** | **S13** CI parity matrix | No `gh`/CI-run check; YAML parse ≠ recorded green run | H6 | CRITICAL (L3 rule: CI criterion needs CI evidence, not a local parse) |
| **G-6** | **S14** Phase 4 schema | No `run_repeats.py aggregate` fixture check | H6 / bench | MEDIUM (needs a fixture to be reproducible — requires recording, which the script does not carry) |
| **G-7** | **S15** doc matches test suite | No set-equality on `PARITY.md` ↔ `tests/test_*parity*.py`; no wording check | H6 | LOW (doc drift; no run-evidence impact) |
| **G-8** | **S16** divergent-path review | Manual; cannot be in a verify script | Supervisor | N/A (by design) |
| **C-1** | (stricter-than-criterion) Step 3 build | No criterion names it as proof — purely auxiliary | H1 build | N/A (documented here; not a gap) |
| **C-2** | (stricter-than-criterion) Step 4 has no C6 `-k` | Script may run a 1 MiB signal-level test on the DSP leg where the plan defers it | H6 (plan: "1 MiB remains byte-layer only") | LOW (possible over-coverage; confirm C6_1MIB scope in `test_rust_dsp_cross_language.py` vs `byte_parity.rs`) |

### Quick truth table (for reporting)

| Script step (1–6) | S1 S2 S3 S4 S5 S6 S7 S8 S9 S10 S11 S12 S13 S14 S15 S16 |
|--------------------|-------------------------------------------------------|
| 1 (gen_parity --check) | ✔ |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 2 (cargo test --locked) |  | ✔ |  |  |  |  |  |  |  |  |  | P |  |  |  |  |
| 3 (maturin develop) | aux (no criterion) |
| 4 (pytest 5 files, REQUIRE=1) |  |  | ✔ | ✔ | ✔ | ✔ | P |  |  |  |  |  |  |  |  |  |
| 5 (tolerance grep) |  |  |  |  |  |  |  |  | ✔ |  |  |  |  |  |  |  |
| 6 (yaml parse) |  |  |  |  |  |  |  |  |  |  |  |  | P |  |  |  |

Legend: ✔ = full; P = partial; blank = not covered; "aux" = no criterion.

(S8 is *not* in the script inventory: criterion 8 is "Native-required gate fails when native
extension is absent" — it asks for a *nonzero exit* in a scratch venv without the wheel. The
script's Step 4 runs in the `MEMDIO_PARITY_REQUIRE=1` sandbox *with* the wheel built by Step 3,
so it only proves the *green* path, not the *red* path. H6's already-shipped `parity.yml` carries
the red-leg (the `Native-required gate (red leg)` step), so S8 is covered by CI, not by this
local script.)

---

## 7. Notes & recommendations (no changes made — QA only)

1. **L3 rule (exit-criteria file L3):** "A CI criterion requires recorded workflow results,
   not merely a local pass." — Step 6's YAML parse is a *syntax* check, not a
   green-run proof. To close G-5 locally, record a CI run ref and assert it in evidence
   (`gh run list --workflow=parity.yml'); the script can surface it, but the *green run* needs a
   CI record per L3, not a local substitute.
2. **S8 (native-required red leg)** is intentionally in `parity.yml` (`if: ubuntu + 3.11 +
   rust==0`, wheel-less scratch venv), not in this script — the script's single sandbox always
   has the wheel (built by Step 3). That split is correct: green path here, red path in CI.
3. **Step 2 is a whole-workspace `cargo test --locked`.** Criterion 2 names `--test byte_parity`
   specifically. Keeping the whole workspace is acceptable (superset) and is what S12 wants for
   its `cargo test` leg, but it does not add the missing fmt/clippy/machete/deny (G-4).
4. **Additions the script would need to be complete** (left to the owner; not applied):
   S10 `_PyMC` grep; S11 `except ImportError` grep on `memdio/core/encoder.py`; S12
   `cargo fmt --check && cargo clippy --all-targets -- -D warnings && cargo machete && cargo deny check`;
   S7 a `MEMDIO_USE_RUST=0` run of `test_codec_parity_matrix.py` + `test_codec_determinism.py`;
   S13 a recorded `gh`/CI run check; S14 the `run_repeats.py aggregate` fixture check; S15 the
   `PARITY.md` ↔ test-file set-equality + "approximate parity" wording grep.