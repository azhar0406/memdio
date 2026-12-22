# REVIEW A2 — Phase 5 harness chunks citation audit (read-only)
Date: 2026-12-12 ~22:56 IST · Auditor: Reviewer Agent (Qwen4 Max)
Scope: `plans/phase5-harness-chunks.md` (mtime 22:42) vs working tree; cross-read
`plans/phase5-parity-test-matrix.md`, `plans/phase5-exit-criteria.md`, `backlog.md`.
`plans/phase5-module-map.md` does not exist (see item 5). No source modified, no
benchmarks run, no commits. All checks below are file/grep inspections only.

## Verdict: CHANGES_REQUESTED

## Critical context: the working tree is being implemented DURING this audit
Between 22:52 and 22:56 (while this review ran) a worker landed H5 items 3–5 and
H3/H4/H6 files as **uncommitted** changes:
- 22:52:50 `memdio/core/encoder.py` — both `except ImportError` skips removed (now 0 matches)
- 22:52:56 `memdio_rs/__init__.py` — `_encode_bytes` peak-normalized (L227–229, guard `peak > 0`)
- 22:53:20/22:54:43 `memdio-rs/src/lib.rs` — `encode_bytes` normalized (guard now L360); docstring corrected
- 22:53:41 `PARITY.md` created (H6 target)
- 22:54:47 `tests/test_codec_determinism.py` created (H3 target)
- 22:55:03 `tests/test_codec_parity_matrix.py` created (H4 target)
- ≤22:56:26 `tests/test_loader_pipeline_parity.py` created (H4 target)
Also modified, owned by NO chunk: `memdio-rs/src/dsp.rs`, `memdio-rs/src/multichannel.rs`
(101 lines), `memdio-rs/bench/benchmark.rs`, `memdio-rs/tests/codec_roundtrip.rs`,
`memdio-rs/tests/dsp_roundtrip.rs` (formatting-shaped diffs plus content in multichannel.rs).
Every "verified" statement below is timestamped against this moving tree.

## Required changes (numbered)

1. **H5 item 4 citations are stale — the edit is already applied.**
   Plan cites `memdio/core/encoder.py` "L111–116 encode; L149–158 decode, skips at
   L116 and L156". Those numbers match **HEAD**, not the working tree: at HEAD the
   `except ImportError` lines are exactly L116/L156 (verified via `git show HEAD:`),
   but in the working tree (since 22:52:50) there is **no `except ImportError`
   anywhere** in the file; L111–116 is now the "Apply ECC unconditionally" comment
   and L149–158 the CRC-error/unconditional-import block. The plan's own footer
   claims these were "re-verified against the working copy" at 22:42 — true then,
   false now. Action: mark H5 item 4 as already-landed (uncommitted) or re-cite to
   current lines; the exit-gate grep `! grep -n 'except ImportError'
   memdio/core/encoder.py` already passes, so the chunk can no longer be
   "proven" by a change it did not make.

2. **H5 items 3 and 5 are likewise already applied (uncommitted).**
   `memdio_rs/__init__.py` `_encode_bytes` has the peak guard at L227–229;
   `memdio-rs/src/lib.rs` `encode_bytes` has the identical guard (now L355–362)
   and the L79 docstring is already corrected ("Returns the peak-normalized
   float64 signal … normalization is applied by `dsp_encode_bytes`") — the
   "false docstring at L79" the plan describes no longer exists at L79 (L79 is
   now the fixed text). Note the fix landed on `encode_to_signal`'s docstring;
   the plan/source-plan P5-L wording should say which function's docstring was
   false. Action: reconcile H5 items 3/5 status and citations with the tree, or
   have the worker commit and the plan reference the commit.

3. **"Create target absent" invariant is broken for 4 of 11 targets.**
   Present now: `PARITY.md` (H6), `tests/test_codec_determinism.py` (H3),
   `tests/test_codec_parity_matrix.py` (H4), `tests/test_loader_pipeline_parity.py`
   (H4). Still absent (verified 22:56): `memdio-rs/tests/gen_parity_goldens.py`,
   `tests/_parity_native.py`, `tests/parity_vectors/codec_vectors.json`,
   `memdio-rs/tests/parity_goldens.rs`, `memdio-rs/tests/byte_parity.rs`,
   `tests/test_native_python_byte_parity.py`, `.github/workflows/parity.yml`.
   Worse, H3/H4/H6 files landed **before their dependency H1** (generator +
   goldens + locator still absent), violating the plan's "H1 alone first"
   ordering. Action: sequence enforcement — either freeze implementation until
   the plan is re-baselined, or update the plan to record partial completion
   and re-order.

4. **Out-of-plan file edits break the file-disjointness guarantee.**
   `memdio-rs/src/dsp.rs`, `memdio-rs/src/multichannel.rs`,
   `memdio-rs/bench/benchmark.rs`, `memdio-rs/tests/codec_roundtrip.rs`,
   `memdio-rs/tests/dsp_roundtrip.rs` are modified but owned by no H1–H6 chunk
   (H5 owns only its five listed files). multichannel.rs carries ~101 changed
   lines including non-formatting content. Action: attribute these edits to a
   chunk/plan or revert them; the plan's "no two chunks share a file" claim is
   about ownership, but unowned edits invalidate the audit baseline.

5. **`plans/phase5-module-map.md` does not exist.**
   Referenced by `backlog.md` L37 (Phase 5 start list) and by this audit's task
   statement; no file matching `*module*map*` anywhere in the repo. Action:
   write it or remove the reference from backlog.md.

6. **H5 exit-gate grep contradicts H5 item 2's "keep metric diagnostic-only".**
   Gate: `! grep -rnE 'pytest\.approx|max_diff *<|1e-[0-9]' <parity test files…>`.
   Dry-run today matches, besides the to-be-removed acceptance lines:
   - `tests/test_rust_dsp_cross_language.py` **L237**: `abs(denom) > 1e-10`
     inside `_PyMC`'s parabolic-interpolation math — legitimate DSP numerics,
     not an acceptance tolerance, and NOT in the L327–340/L471 edit scope.
   - **L336** comment "claims <1e-9" — survives if only the assert is replaced.
   - Any retained `max_diff < …` diagnostic would also trip the gate.
   As written, the gate can never pass while item 2 keeps diagnostics verbatim.
   Action: scope the grep to acceptance predicates (or allowlist the `_PyMC`
   interpolation constant and diagnostic prints), and align
   `plans/phase5-exit-criteria.md` #9 (same pattern) accordingly.

7. **H1 locator citation under-covers the code it says to mirror.**
   "mirroring `tests/test_rust_dsp_cross_language.py` L105–145" — L105–139 is
   the `rust()` fixture (verified: L105 `@pytest.fixture`, L139 `return mod`),
   but the actual location logic is `_iter_candidates` (L62–86),
   `_find_extension` (L89–102) and `NEW_EXT_PKG` (L59), all outside the cited
   range; L142–145 is a section comment. A worker mirroring only L105–145 gets
   a fixture that calls an undefined `_find_extension`. Action: cite L59–139
   (or L62–139 plus the constant).

8. **H6 "existing `cargo test` job" is imprecise.**
   `.github/workflows/rust.yml` has two jobs: `rust-test` (L23, the cargo-test
   job, steps at L44–56) and `rust-wheel` (L58). The cited "matrix L64–65" is
   correct but belongs to **rust-wheel**, not the job receiving the new step —
   worth stating explicitly so the worker doesn't add the step to rust-wheel.
   Minor wording fix; line numbers themselves verified accurate.

## Verified correct (no change needed)
- All 6 edit targets exist; `memdio/core/multichannel.py` `_prepare_data` at L70.
- H5 item 1: `dsp_parity_and_ecc.rs` **L92** `assert!(max_diff < 1e-9 …)` and
  **L95** `assert!((rust_peak - 1.0).abs() < 1e-9)` — exact, still unedited.
- H5 item 2: cross-language **L327–340** is exactly
  `test_rust_and_python_signals_match_within_tolerance` (1e-6 assert at L338);
  **L471** is the second 1e-6 signal assert. Both still present.
- Footer bench citations: `run_repeats.py` `codec_order` **L161**,
  `derive_seed` **L171**, `shuffle_cells` **L181** — exact.
- rust.yml **L64–65** = `os: [ubuntu-latest, macos-latest]` /
  `python-version: ["3.11","3.12","3.13","3.14"]` — exact.
- File-disjointness across H1–H6 as written: no file appears in two chunks
  (H1 generator+locator+generated outputs; H2 byte_parity.rs; H3 two test
  files; H4 two test files; H5 five files; H6 parity.yml+rust.yml+PARITY.md).
  No chunk touches `docs/releases/phase0/*`, `memdio-rs/Cargo.toml`, `ci.yml`,
  or any benchmark host. `Cargo.lock` exists so `--locked` commands are valid;
  no `[[test]]`/autotests override, so `tests/byte_parity.rs` will auto-register.
- H6 proving-test four-module set matches the already-created `PARITY.md`
  L103–106 exactly (D2 fix holds).
- `decisions.md` exists at repo root (H6 pointer valid).
- Proving-test commands are syntactically runnable as written (not executed —
  read-only audit; targets mostly absent yet).

## Notes
- memdio memory used: searched prior notes (r2 APPROVED at 22:42 was correct
  for the tree at that time); encoded this audit's outcome tagged phase5-review.
- The r2 approval and this audit differ only because implementation started
  mid-audit; items 1–4 are baseline-drift findings, not authoring errors in the
  original plan. Items 5–8 are genuine plan defects that predate the drift.
