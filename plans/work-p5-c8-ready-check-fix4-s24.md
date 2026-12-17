# WORK (fix 4) — P5-C8-READY-CHECK (session 24)

**Task:** address the two required changes in `plans/review-p5-c8-ready-check-fix3-s24.md` (CHANGES_REQUESTED) on top of `plans/work-p5-c8-ready-check-fix3-s24.md`, keeping all earlier corrections. **Scope:** documentation only; no source edits, tests, benchmarks, or Git-mutating commands. **Date:** 2026-12-17 · **Branch:** `phase5-parity` @ `64fae9b`.

## Result

Both items corrected: the snapshot identity is now described as a snapshot/historical identity only (§1), and the historical C8 red run is separated from the current helper script (§2). Prior corrections are kept (§3–§5).

---

## 1. Snapshot identity is historical, not "the current tree"

**Correction to `plans/work-p5-c8-ready-check-fix3-s24.md:29`:** the statement that snapshot `07a76158` provides "a content-addressed identity for the current tree" is **wrong and withdrawn**. It identifies the preserved snapshot captured at 2026-12-17T04:34Z.

Verified now (read-only, `verify_snapshot.py`):

- Default mode: **PASS** — `manifest.json` sha256 `dbaf5a1d…cd91`, identity digest `07a76158…15a55`, 691/691 files, 18,850,739 bytes. The archived snapshot is internally consistent.
- `--repo /home/node/work/memdio`: **drift reported** in 15 tracked paths (including `memdio-rs/src/lib.rs`, `memdio-rs/src/multichannel.rs`, `memdio-rs/tests/byte_parity.rs`, `memdio-rs/Cargo.toml`, `memdio-rs/Cargo.lock`, `memdio-rs/build.rs`, `memdio-rs/rust-toolchain.toml`, `.github/workflows/parity.yml`, `.github/workflows/rust.yml`, `status.md`, `decisions.md`, `rust-ai-tooling.md`, `phase5-results/INDEX.md`, `phase5-results/c12-rust-verification-loop.txt`) and a changed native extension: expected `9db3e059…`, got `d70bd1e9…`.

Consequences:

- The manifest digest and the `9db3e059…` `.so` hash are **snapshot/historical identities only**. They do **not** identify the current tree and do **not** establish what the C3 evidence executed against.
- The 06:51 C3 evidence (`phase5-results/c3-native-python-byte-parity-s24.txt`) ran in the **live worktree** and merely cites the snapshot; it does not prove its source bytes matched it. Its `.so` hash was `9db3e059…` at 06:51Z, but the live `.so` is now `d70bd1e9…`, so even the extension changed afterwards.
- Final-acceptance hold **preserved**: final paired evidence requires contemporaneous source and build/binary provenance for **both** legs (c8 and c3) from the same verified state.

## 2. Historical C8 red run vs. the current helper script (row B split)

`plans/work-p5-c8-ready-check-fix3-s24.md` §1 row B attributed the historical full-file observation to `scripts/phase5_verify.sh:127–154`. That attribution is **unsupported** and is corrected:

| Leg | What it is | Scratch setup | Test set | Native 1 MiB case |
|---|---|---|---|---|
| B1 — **historical C8 red run** (observed, `phase5-results/c8-red-leg-scratch-venv.txt`, `plans/work-p5-c8-rerun-s23.md`) | recorded run of 2026-12-17T03:39–03:44Z: `MEMDIO_PARITY_REQUIRE=1 /tmp/opencode/p5-c8-rerun-venv/bin/python -m pytest -q tests/test_native_python_byte_parity.py` (full file) plus a single-test red leg and controls | isolated copied repo `/tmp/opencode/p5-c8-rerun-repo`, venv `/tmp/opencode/p5-c8-rerun-venv`, HOME `/tmp/opencode/p5-c8-rerun-home` | **complete** native test file | **included** |
| B2 — **current helper script** `scripts/phase5_verify.sh:127–154` (`run_criterion8_red`) | a different, current implementation | `.venv-scratch-crit8` from repo `$PY`, installs only `pytest numpy` (no reedsolo, no repo-`.venv`/target isolation) | **complete** native test file (same `pytest -q tests/test_native_python_byte_parity.py`) | **included** if it ran, but no recorded run is tied to it |
| A — **CI red-leg step** (`parity.yml:121–155`) | single test in isolated venv | workflow venv | only `::test_zlib_stream_c0_c5` | **neither** |
| C — **CI parity step** (`parity.yml:105–119`) | both parity files | repo venv | both files, `-k "not test_c6_1mib"` | **both** (selector matches neither ID) |

- Both full-file invocations (B1 and B2) would include `test_zlib_stream_c6_1mib`; the historical transcript is B1, and **no evidence shows it was produced by B2**.
- B2's `run_criterion8_red` still accepts any nonzero pytest exit without asserting the `NativeExtensionRequired` diagnostic or rejecting unrelated collection/import failures (open concern, unchanged).
- B1's scratch paths no longer exist on disk (`/tmp/opencode/p5-c8-rerun-venv`, `-repo` both absent), so the transcript is the only record; it is not a reproduction specification.

## 3. Reproduction requirements (retained)

No fixed-path deletion/reuse recipe is given. Any future authorized rerun must use newly allocated unique scratch paths (`mktemp`), never delete/overwrite historical or shared paths, preserve stdout/stderr plus every command's exit code, and record the locator checks (`sys.path` exclusion, `find_spec`/`find_extension` absence, `load_native()` raising `NativeExtensionRequired`), the exact missing-extension diagnostic, collection/import-error rejection, and the flag-unset negative control and native-present positive control.

## 4. Stable paired snapshot requirement (retained)

Regenerated paired evidence requires a content-addressed manifest with preserved exact contents, or a committed/archived complete snapshot, plus native binary hash and build provenance (maturin command, locked deps, ABI tag, build inputs), tied to **both** c8 and c3 records. The existing s24 snapshot does not satisfy this for the current state (§1).

## 5. Qualifications retained

- Review readiness is not acceptance: criterion 8 is not certified, the Phase 5 gate and `scripts/phase5_verify.sh` are not approved.
- c8/c3 pairing remains observed/partial; shared-snapshot identity and binary identity are unverified for final acceptance.
- Historical transcript observations remain observations only, not independently reproduced.

## 6. Files

| Path | Status |
|---|---|
| `plans/work-p5-c8-ready-check-fix4-s24.md` | This document (new) |
| `plans/review-p5-c8-ready-check-fix3-s24.md`, `plans/work-p5-c8-ready-check-fix3-s24.md` | Read only |
| `phase5-results/source-snapshot-s24/`, `scripts/phase5_verify.sh`, workflows, tests | Read only; not modified |

Documentation-only work. No tests, benchmarks, source edits, or Git-mutating commands were run.
