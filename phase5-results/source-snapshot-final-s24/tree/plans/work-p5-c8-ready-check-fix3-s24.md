# WORK (fix 3) — P5-C8-READY-CHECK (session 24)

**Task:** address the one remaining required change in `plans/review-p5-c8-ready-check-fix2-s24.md` (CHANGES_REQUESTED) on top of `plans/work-p5-c8-ready-check-fix2-s24.md`, keeping all prior corrections. **Scope:** documentation only; no source edits, tests, benchmarks, or Git-mutating commands. **Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b`.

## Result

The only outstanding item was the explicit test-set distinction. This revision states it directly (§1) and keeps every earlier correction: the unsafe reproduction recipe stays removed, and the content-preserved snapshot + binary-provenance requirement stays (§2–§3). Prior qualifications are retained (§4).

---

## 1. G6 — three distinct test sets (explicit)

The workflow selector `-k "not test_c6_1mib"` is a **no-op** for the relevant IDs: neither `tests/test_native_python_byte_parity.py::test_zlib_stream_c6_1mib` (defined at `tests/test_native_python_byte_parity.py:257`) nor `tests/test_codec_parity_matrix.py::test_p_c08_c6_1mib` (defined at `tests/test_codec_parity_matrix.py:397`) contains the contiguous substring `test_c6_1mib` (verified programmatically, both `False`).

Three different invocations must not be conflated:

| # | Invocation | What it runs | 1 MiB coverage |
|---|---|---|---|
| A | **CI red-leg step** — `Native-required gate (red leg)`, `.github/workflows/parity.yml:121–155` | **only** `tests/test_native_python_byte_parity.py::test_zlib_stream_c0_c5` in an isolated venv without the native extension | **neither** 1 MiB case; it is a single test ID, not the whole native file |
| B | **Historical C8 red run** (`scripts/phase5_verify.sh` `run_criterion8_red`, `:127–154`) | the **complete** `tests/test_native_python_byte_parity.py` file in a scratch venv without the native wheel | **includes** the native-file 1 MiB case `test_zlib_stream_c6_1mib` |
| C | **CI parity step** — `Parity pytest`, `.github/workflows/parity.yml:105–119` | **both** `tests/test_native_python_byte_parity.py` and `tests/test_codec_parity_matrix.py` (plus determinism/loader files), `-k "not test_c6_1mib"` | **both** 1 MiB cases, since the selector matches neither ID |

Consequences:

- The **full-file observation applies to the historical C8 red run (B)**, not to the CI red-leg step (A).
- The **separate CI parity step (C) selects both 1 MiB cases**; the selector is not the cause of any file-set difference.
- No selector-caused exclusion is shown. The matrix-file test is outside (A) simply because that file is not invoked there.
- The earlier collect-only observation of 39 tests across four files may remain as context, but does not establish equal CI and red-leg test sets.

Red-leg assertion detail (verified): the workflow red leg (A) does assert `test "$rc" -eq 1` and greps for `NativeExtensionRequired`, the missing-extension diagnostic, the setup error, and the absence of collection/`ModuleNotFoundError` errors, plus flag-unset and native-present controls. The separate concern about `scripts/phase5_verify.sh:127–154` stands: `run_criterion8_red` accepts any nonzero pytest exit without asserting the specific diagnostic or rejecting unrelated collection/import failures.

## 2. Reproduction — unsafe/incomplete recipe stays removed

Unchanged from fix2: no fixed-path deletion/reuse recipe is given. The `rm -rf` of `/tmp/opencode/p5-c8-rerun-repo`, the venv, home, and log directory could destroy evidence or interfere with concurrent work, and the old recipe captured no per-command exit status and omitted the actual `sys.path` assertion and log checks. The transcript alone is **insufficient for bit-for-bit reproduction**; no rerun is known to fail identically.

Requirements for any future authorized rerun (not omitted historical details): newly allocated unique scratch paths (for example a fresh `mktemp` run directory); never delete, overwrite, or reuse historical/shared paths; preserve stdout/stderr plus the individual exit code of every setup, probe, red-leg, and control command; record the locator checks (`sys.path` exclusion, `find_spec`/`find_extension` absence, `load_native()` raising `NativeExtensionRequired`), the exact missing-extension diagnostic, checks rejecting unrelated collection/import errors, and the flag-unset negative-control and native-present positive-control outputs and exit codes.

## 3. Stable paired snapshot — content identity and preservation (retained)

A dirty-state path inventory alone is not a stable snapshot. Regenerated paired evidence requires one of:

1. a **content-addressed manifest** covering the complete source/input state (tracked, modified, untracked, relevant submodule contents) with the exact contents preserved alongside it; or
2. a **committed or archived complete snapshot** whose identity can be independently verified.

Either form must preserve and record the exact native extension binary's hash and build provenance (maturin build command, locked dependencies, interpreter ABI tag, relevant build inputs), and tie both c8 and c3 records to the same snapshot and binary identity. As of the C3 evidence captured this session, the s24 snapshot (`phase5-results/source-snapshot-s24/`, identity digest `07a76158…15a55`, manifest sha256 `dbaf5a1d…cd91`) and the native `.so` sha256 `9db3e059…` provide a content-addressed identity for the current tree; whether c8's historical record is tied to that same identity remains **unverified**. Until it is, shared-snapshot pairing and native-binary hash/build identity remain unverified for final acceptance, and the current c8/c3 artifacts remain historical observations.

## 4. Qualifications retained

- Review readiness is not acceptance: this document does not certify criterion 8, approve the Phase 5 gate, or approve `scripts/phase5_verify.sh`.
- The `run_criterion8_red` concern remains open: arbitrary nonzero pytest exits are accepted without asserting the expected `NativeExtensionRequired` diagnostic or rejecting unrelated collection/import failures.
- The c8/c3 pairing remains observed/partial; a common HEAD, filenames, environment, test count, or partial hash corroboration does not establish identical complete source contents or identical binary.
- Historical transcript observations (red nonzero exit with missing-extension diagnostic, flag-unset skip control, native-present green control) remain observations only; this revision does not claim they were rerun or independently reproduced.

## 5. Files and verification

| Path | Status |
|---|---|
| `plans/work-p5-c8-ready-check-fix3-s24.md` | This document (new) |
| `plans/review-p5-c8-ready-check-fix2-s24.md` | Read only |
| `plans/work-p5-c8-ready-check-fix2-s24.md` | Read only; prior work record |
| `plans/review-p5-c8-ready-check-fix-s23.md` | Read only |
| `.github/workflows/parity.yml`, `scripts/phase5_verify.sh`, test files | Read only; not modified |

Documentation-only work. No tests, benchmarks, source edits, or Git-mutating commands were run.
