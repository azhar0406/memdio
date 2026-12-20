# Review — Phase 5 non-cN citation audit (developer 8c863443), s24

**Verdict: CHANGES_REQUESTED.** Every row the audit *does* contain verifies verbatim, and both
directory listings match live exactly — but the task's own headline example ("four named PARITY
test files") is unmet: two of the four appear nowhere in the document, and the other two plus
`byte_parity.rs` have no rows of their own.

## What verifies

- **Every marker in the table reproduces verbatim:**
  - `.github/workflows/parity.yml` → the red-leg `echo "red-leg pytest exit code: $rc"` line ✓
    (L197 area of the workflow).
  - `PARITY.md` → the bullet `` `MEMDIO_PARITY_REQUIRE=1 pytest -q tests/test_codec_parity_matrix.py`
    → exit 0 `` at L183 ✓, and §3.1 documents the env var ✓.
  - `decisions.md` → the criterion-9 scoping quote (verbatim file set, `test_rust_dsp_cross_language.py`
    out of scope, "never scanned", A2 finding 6) matches L162 of decisions.md ✓.
  - `memdio-rs/bench/run_repeats.py` → the "pure functions (statistics, seeding, ordering,
    aggregation, exit-code…)" docstring line ✓ (L7).
  - All four phase-4 fixture JSONs carry `"exit_code": 1` ✓ (a37 long/short, mac2 long/short).
  - `source-snapshot-final-s24/manifest.json` sha256 = `b3944c7e…` ✓.
- **Both directory listings are exact:** `memdio-rs/bench` (18 entries incl. `__pycache__`) and
  `phase5-results/` (45 entries) diff clean against live — the c12-raw dirs and snapshot paths the
  task asked about are covered by these listings ✓.
- The ❌/✅ convention (❌ = flag list / glob / `r01..r05` range, i.e. non-literal items) is
  coherent, even though unstated.

## The defect

- **The task's example is unmet.** Exit criteria cite four named PARITY test files:
  `tests/test_native_python_byte_parity.py` (criterion 3 and 8), `tests/test_codec_parity_matrix.py`
  (4, 7, 9, 10), `tests/test_codec_determinism.py` (5, 7, 9), `tests/test_loader_pipeline_parity.py`
  (6); plus `memdio-rs/tests/byte_parity.rs` (9). The audit has own rows only for the glob and
  `test_rust_dsp_cross_language.py`. `test_native_python_byte_parity.py` and
  `test_loader_pipeline_parity.py` appear **nowhere** in the document; the other two named files and
  `byte_parity.rs` are visible only inside the decisions.md / exit-criteria marker quotes, not as
  listed items.
- **Fix:** add rows for the four named test files (and `byte_parity.rs`) with existence + marker, or
  state the scoping rule explicitly (e.g. "named test files are covered via the c9 file-set quote in
  the decisions.md row") so the omission is deliberate rather than accidental.

## Notes (non-blocking)

- The audit says "exit criteria and gap table" without naming which of the three gap-table files
  (s24 / fix / fix2) it audited; all three cite the same paths, so the result is unaffected.
- The ❌ legend could be stated once above the table for the reader.

*Read-only review: exit criteria, all three gap tables, PARITY.md, decisions.md, parity.yml,
run_repeats.py, both directory listings diffed live, four fixture JSONs re-grepped, snapshot sha
re-hashed; no edits, no git mutations.*
