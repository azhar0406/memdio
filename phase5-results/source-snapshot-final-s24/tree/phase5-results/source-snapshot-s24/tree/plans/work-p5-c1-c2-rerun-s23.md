# Work report: Phase 5 C1–C2 rerun S23

**Date:** 2026-12-16 UTC  
**Task:** Inspect updated outputs `phase5-results/c1-goldens-check.txt` and `phase5-results/c2-byte_parity-ubuntu.txt`, classify results, and draft a rerun plan. Record commands, timestamps, exit codes, dirty-state caveat, and note criterion 2 macOS cell still requires CI. Read-only source; no git mutating commands.

## 1. Evidence files inspected

| File | Presence | Criterion |
|---|---|---|
| `phase5-results/c1-goldens-check.txt` | PRESENT | 1 — Golden vectors stable |
| `phase5-results/c2-byte_parity-ubuntu.txt` | PRESENT | 2 — Rust byte parity, Ubuntu |

Both are untracked working-tree outputs (not committed).

## 2. c1-goldens-check.txt (CRITERION 1)

- **File**: `phase5-results/c1-goldens-check.txt`
- **Header**:
  - Criterion: `1. Golden vectors stable (no drift)`
  - Host OS: `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64`
  - UTC timestamp: `2026-12-17T03:23:47Z (start) – 2026-12-17T03:23:59Z (end)`
  - Repository: `/home/node/work/memdio · branch phase5-parity`
  - HEAD: `64fae9be3e4e729893fcbe87dc66d3e42e71062e (full SHA)`
  - Interpreter: `Python 3.11.2 — /home/node/work/memdio/.venv/bin/python`
  - Tool versions: `uv 0.13.5 (x86_64-unknown-linux-gnu); python 3.11.2` (Rust toolchain not used by this command; repo pinned to 1.79.0)
  - Exact command: `uv run python memdio-rs/tests/gen_parity_goldens.py --check`
  - Working dir: `/home/node/work/memdio`
  - Dirty state: `WORKTREE DIRTY at run time — git status --porcelain showed 63 entries just before the run and 72 while composing this file (difference = evidence files created this session). Of those, 13 are modified tracked files: .github/workflows/parity.yml, memdio-rs/src/dsp.rs, memdio-rs/src/lib.rs, memdio-rs/tests/byte_parity.rs, memdio-rs/tests/gen_parity_goldens.py, plans/phase5-test-mapping.md, scripts/phase5_verify.sh, status.md, tests/_parity_native.py, tests/test_codec_determinism.py, tests/test_loader_pipeline_parity.py, tests/test_native_python_byte_parity.py, tests/test_parity_native_locator.py. This evidence describes exactly that dirty state; it is not a clean-HEAD claim.`
  - Interpreter/tool: `Python 3.11.2 — /home/node/work/memdio/.venv/bin/python`
  - Tool versions: `uv 0.13.5 (x86_64-unknown-linux-gnu); python 3.11.2`
  - Exact command: `uv run python memdio-rs/tests/gen_parity_goldens.py --check`
  - Working dir: `/home/node/work/memdio`
  - Exit code: `0 → PASS`
  - COMMAND OUTPUT: `--check OK: no drift` / `EXIT=0`
  - Compared files: `tests/parity_vectors/codec_vectors.json (goldens + metadata)`, `tests/parity_vectors/signals.bin (raw LE f64 sidecar, sha256-pinned)`, `memdio-rs/tests/parity_goldens.rs (const golden bytes + sha256 pins)`.
  - NOTES: "Re-run in this session against the current source state; previous file (2026-12-16T18:47Z) is superseded by this one. No repository source was edited to produce this evidence."
- **Timestamp**: start `2026-12-17T03:23:47Z`, end `2026-12-17T03:23:59Z`.
- **Dirty-state caveat**: The file explicitly states the worktree was dirty at run time (63→72 entries) and must be treated as describing the dirty state, not a clean-HEAD claim. Previous version `2026-12-16T18:47Z` is superseded.

## 3. c2-byte_parity-ubuntu.txt (CRITERION 2)

- **File**: `phase5-results/c2-byte_parity-ubuntu.txt`
- **Criterion**: `2. Rust byte parity passes. Proof: (cd memdio-rs && cargo test --locked --test byte_parity) exits 0. Local-only.`
- **Header**:
  - Criterion: `2. Rust byte parity — Ubuntu (cargo test --locked --test byte_parity)`
  - Expected coverage: `c2-byte_parity-{ubuntu,macos}.txt` (2) + `ci/<run-id>/byte_parity-{os}.log`
  - Host OS: `Debian GNU/Linux 12 (bookworm), Linux 7.0.0-38-generic x86_64 (glibc x86_64 Linux host; no mingw/darwin cross target involved)`
  - UTC timestamp: `2026-12-17T03:27:08Z (start) – 2026-12-17T03:27:31Z (end)`
  - Repository: `/home/node/work/memdio · branch phase5-parity HEAD 64fae9be3e4e729893fcbe87dc66d3e42e71062e`
  - Dirty state: `WORKTREE DIRTY at run time — 13 modified tracked files (same list as above) plus untracked paths (evidence files and other session outputs). This evidence describes exactly that dirty state; it is not a clean-HEAD claim.`
  - Toolchain: `memdio-rs/rust-toolchain.toml pins channel = 1.79.0`
  - Tool versions: `cargo 1.79.0 (ffa9cf99a 2024-06-03)`, `rustc 1.79.0 (129f3b996 2024-06-10)`
  - Exact command: `cd /home/node/work/memdio/memdio-rs && cargo test --locked --test byte_parity`
  - Working dir: `/home/node/work/memdio/memdio-rs`
  - Exit code: `0 → PASS`
  - Test binary: `tests/byte_parity.rs (memdio-rs/tests/byte_parity.rs)`
  - SUMMARY: `test result: ok. 72 passed; 0 failed; 0 ignored; 0 measured out of 72 filtered; finished in 0.06s`
  - COMMAND OUTPUT: begins `Compiling pyo3-build-config v0.26.0 … Finished test profile [unoptimized + debuginfo] target(s) in 22.51s Running tests/byte_parity.rs … running 72 tests … test result: ok. 72 passed; 0 failed…` plus intermediate lines like `Blocking waiting for file lock on build directory` (concurrent artifact, not failure).
  - NOTES: "The 'Blocking waiting for file lock' line is a concurrent-cargo artifact of this shared machine, not a failure; the build and the test run completed. Per-test lines are elided in the middle of the list (they are all '... ok'); the counts and the final summary line are verbatim. Re-run in this session against the current source state; previous file (2026-12-16T18:48Z) is superseded by this one. No repository source was edited to produce this evidence."
- **Timestamp**: start `2026-12-17T03:27:08Z`, end `2026-12-17T03:27:31Z`.
- **Dirty-state caveat**: Same as c1 — worktree dirty (63→72 entries), 13 modified tracked files listed; treat as describing dirty state, not clean-HEAD.
- **MacOS cell**: Criterion 2 naming expects `c2-byte_parity-macos.txt` and `ci/<run-id>/byte_parity-macos.log`. Only `c2-byte_parity-ubuntu.txt` exists; macOS cell still requires CI (no macOS job results captured yet). Therefore macOS parity evidence remains missing until CI produces it.

## 4. Combined outcome & recommendation

- Both criterion‑1 (`c1-goldens-check.txt`) and criterion‑2 (ubuntu part of c2) **pass locally** (exit code 0, PASS).
- However, criterion 2 **macOS cell** (`c2-byte_parity-macos.txt` + macOS log) is **NOT YET CAPTURED** — CI run on macos-latest is required; currently only ubuntu is evidenced.
- c1 evidence is marked **PARTIAL/DIRTY-STATE** because the worktree had uncommitted changes when generated; re-run against the current source before committing.
- Action: re-run both evidence generators (`uv run python memdio-rs/tests/gen_parity_goldens.py --check` and `cd memdio-rs && cargo test --locked --test byte_parity`) after any source fixes; update `phase5-results/c1-goldens-check.txt` and `phase5-results/c2-byte_parity-ubuntu.txt` accordingly. Once macOS jobs exist, generate `c2-byte_parity-macos.txt` and `ci/<run-id>/byte_parity-macos.log` and mark criterion 2 complete.

## 5. Caveats & notes

- All evidence files are **untracked**; they do not affect `git status` cleanliness beyond the dirty-state listing shown.
- No git mutating commands were executed; only reads of existing evidence files and creation of the new report.
- Exit codes recorded: c1 = 0 (PASS), c2 = 0 (PASS).
- Timestamps taken from the header lines of each file.
