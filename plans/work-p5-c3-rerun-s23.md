# P5-C3-RERUN — report (session 23, 2026-12-17)

## Task
Regenerate `phase5-results/c3-native-python-byte-parity.txt` against the
current source state (reapplied fixes present) with required headers —
exact command, tool versions, host OS, UTC timestamp, FULL commit SHA and a
dirty-state disclosure listing modified files — using the active extension
built from current source; run the native/Python byte parity tests with
`MEMDIO_PARITY_REQUIRE=1` and report pass/fail. Allowed edits: the c3
evidence file + this report. Read `plans/phase5-ci-evidence-plan.md` and
`plans/work-p5-evidence-c123-s23.md` first (also
`plans/review-p5-evidence-c123-s23.md`, whose item 2 asks for exactly:
identifiable source state, full SHA, recoverable/clean status, rebuild of the
extension from the same snapshot, the locator-selected extension path with
provenance, full outputs).

## What was done
1. Snapshot: full commit SHA `64fae9be3e4e729893fcbe87dc66d3e42e71062e`
   (branch `phase5-parity`, ahead 1 of origin) + `git status --porcelain`
   before/after the capture (read-only git only; no mutating commands).
2. Rebuild from that exact source: `cd memdio-rs && ../.venv/bin/maturin
   develop --locked` -> exit 0 ("Built wheel for CPython 3.11 ... Installed
   memdio-rs-0.1.0"), pinned toolchain rustc/cargo 1.79.0.
3. Locator-selected extension (tests._parity_native.find_extension()):
   `.venv/lib/python3.11/site-packages/memdio_rs_native/memdio_rs_native.cpython-311-x86_64-linux-gnu.so`
   — sha256 `9db3e0596a52c9b1815061acbc41d8a2c94c009f9d2bb25c8a46bb7d73b78ce3`
   (recorded so the evidence cannot attest a stale binary).
   ABI tag matches the active interpreter (CPython 3.11 x86_64 Linux).
4. Ran the exact criterion-3 command with `MEMDIO_PARITY_REQUIRE=1`;
   captured full stdout/stderr and exit code.

## Result
**PASS — exit 0, `11 passed in 68.27s`** (full output in the regenerated
evidence file). The stderr contains only the benign pytest-asyncio
deprecation warning, reproduced verbatim.

## Disclosure quality (review item 2)
- Tracked modified files at capture start are listed in full in the header
  (parity.yml, dsp.rs, lib.rs, byte_parity.rs, gen_parity_goldens.py,
  phase5-test-mapping.md, phase6-docs-merge-map.md, phase5_verify.sh,
  status.md, _parity_native.py, three parity test files).
- Stability: the tracked-modified set changed during the window ONLY by
  `M plans/phase6-execution-plan.md` appearing (a Phase 6 docs edit by a
  concurrent session, not an input to c3). All c3-relevant source files kept
  identical blob identities (recorded `git hash-object` values for
  tests/_parity_native.py, test_native_python_byte_parity.py, dsp.rs, lib.rs,
  byte_parity.rs, gen_parity_goldens.py, encoder.py, codec_vectors.json,
  signals.bin). The diffs are recoverable via `git diff` against the recorded
  full SHA; untracked inputs relevant to c3: none.
- A concurrent `scripts/phase5_verify.sh` run (steps 1-11) shared the host
  and wrote evidence files during the window; disclosed, source-stable.

## Files touched by this task
- `phase5-results/c3-native-python-byte-parity.txt` (regenerated)
- `plans/work-p5-c3-rerun-s23.md` (this report)
No source edits, no git-mutating commands, no benchmarks.
