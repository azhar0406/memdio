# Phase 5 — signal golden contract (sidecar consumption rules)

Governing decisions: **ruling B** (`decisions.md` L127–142 — per-surface exact
assertions; the normalized signal array is one of the asserted surfaces), review
b6794ce0 blocking 1 (no hex-inlined float signals; C6 carries no signal golden),
plan §2.2/OQ-4 (C6 1 MiB is byte-layer only).

Owner files: `tests/parity_vectors/signals.bin` (binary sidecar, generated),
`tests/parity_vectors/codec_vectors.json` (reference book), produced by
`memdio-rs/tests/gen_parity_goldens.py`. Consumers:
`tests/test_native_python_byte_parity.py`, `tests/test_codec_parity_matrix.py`,
`memdio-rs/tests/parity_goldens.rs` (via `include_bytes!`).

## 1. Sidecar layout

- `signals.bin` is the concatenation of every pinned signal, each stored as raw
  little-endian IEEE-754 f64 bytes (numpy float64 `.tobytes()` order), length =
  `samples × 8` bytes. Signals are **peak-normalized** (peak == 1.0 exactly,
  H5b formula) and byte-exact, so any consumer can reinterpret the slice as
  `struct.unpack(f"<{samples}d", ...)` and compare with `==`, never a tolerance.
- The JSON book carries a top-level `signal_refs` map:
  `signal_refs[<VECTOR-ID>] = {"offset": int, "length": int, "samples": int,
  "sha256": "<hex>"}` where `offset`/`length` are **byte** offsets into
  `signals.bin` and `sha256` is over exactly that byte slice.
- The JSON `metadata.signals_sha256` is the sha256 over the **whole**
  `signals.bin` file — the first integrity check any consumer performs.
- Current pins: `C1_B00` (960 samples, 7680 B) and `C1_BFF` (960 samples,
  7680 B). Sidecar total: 15360 B.

## 2. How a test must consume a signal golden

Exact recipe (this is the contract; both parity test modules must follow it):

```python
import hashlib, json, struct
from pathlib import Path

BOOK = Path("tests/parity_vectors/codec_vectors.json")
BIN  = Path("tests/parity_vectors/signals.bin")

def load_signal_golden(vector_id: str) -> list[float]:
    assert BOOK.exists(), f"{BOOK} missing — regenerate with gen_parity_goldens.py"
    assert BIN.exists(), f"{BIN} missing — regenerate with gen_parity_goldens.py"
    book = json.loads(BOOK.read_text())
    whole = BIN.read_bytes()
    # 1. Whole-file integrity first: fail hard on any sidecar drift.
    got = hashlib.sha256(whole).hexdigest()
    want = book["metadata"]["signals_sha256"]
    assert got == want, f"signals.bin drift: sha {got} != golden {want}"
    # 2. Per-signal slice: offset/length from the book, never recomputed.
    ref = book["signal_refs"][vector_id]        # KeyError = fail, never skip
    blob = whole[ref["offset"] : ref["offset"] + ref["length"]]
    # 3. Slice-level integrity: catches an offset/length bookkeeping bug.
    assert hashlib.sha256(blob).hexdigest() == ref["sha256"], (
        f"{vector_id}: signal slice sha mismatch"
    )
    assert len(blob) == ref["samples"] * 8
    # 4. Reinterpret as LE f64 and return the exact float list.
    return list(struct.unpack(f"<{ref['samples']}d", blob))
```

Rules embedded in that recipe:

1. **Whole-file hash first** (`metadata.signals_sha256`), then the
   **per-slice hash** (`signal_refs[id].sha256`). Both must pass before any
   comparison against a computed signal.
2. `offset`/`length`/`samples` come from the book verbatim; a test must never
   derive or "fix" them.
3. The comparison against a freshly computed signal is exact `==` on the float
   list (or on the raw bytes). No `pytest.approx`, no `allclose`, no ULP
   slack — consistent with exit criterion 9 and the zero-tolerance guard in
   `tests/test_codec_parity_matrix.py::test_no_numeric_tolerance_predicates`.
4. Rust consumers use the generated consts —
   `SIGNALS_BIN: &[u8] = include_bytes!("../../tests/parity_vectors/signals.bin")`,
   `GOLDEN_SIGNAL_<ID>_OFFSET/_LEN/_SAMPLES/_SHA256` — and must assert the same
   two hashes (whole file can be checked via a `GOLDEN_SIGNALS_BIN_SHA256`
   const if added; minimum is the per-signal `_SHA256` over
   `&SIGNALS_BIN[OFFSET..OFFSET+LEN]`).

## 3. C6 1 MiB has no signal golden — absolute rule

- `C6_1MIB` exposes **only** `bytes`, `HEADER`, `ZLIB`, `RS`, `FRAMED`
  (byte layer). There is no `SIGNAL_REF`, no signal slice, no signal sha for
  any 1 MiB-class vector — plan §2.2 ("no signal-level comparison at 1 MiB"),
  OQ-4, and review b6794ce0 blocking 1.
- A test must not attempt `signal_refs["C6_1MIB"]`; doing so is a test bug.
  The largest golden-pinned signal stays in the C1 vectors (960 samples each);
  larger signal comparisons (≤64 KiB nightly cap) are computed live, never
  pinned.
- The generator asserts this by construction (`pin_signal=False` default;
  `C6_1MIB` never passes `pin_signal=True`). A future edit that re-enables a
  C6 signal pin violates the plan and must be rejected in review.

## 4. Missing sidecar / drifted hash: fail, never skip

- A missing `signals.bin` or `codec_vectors.json` is a **hard failure**
  (`assert ... exists` / `pytest.fail`), never `pytest.skip`/`importorskip`.
  The zero-skip rule already fixed in the matrix tests (h4a-report2 change 1)
  applies to the sidecar too: golden absence means the golden contract is
  broken, which is exactly what the suite must report.
- A hash mismatch (whole file or per slice) is a **hard failure** with a
  message that names the remedy: regenerate with
  `memdio-rs/tests/gen_parity_goldens.py` — never hand-edit the sidecar or the
  book, and never regenerate *to make a failing host pass* (the
  golden-regeneration rule in the plan).
- The repo-wide guard stands: exit criterion 9's tolerance grep and the
  matrix's `test_no_numeric_tolerance_predicates` keep any tolerance from
  creeping into the signal comparison path.
- Recommended single assertion message shape:
  `f"<id>: signal golden unusable ({reason}); regenerate via gen_parity_goldens.py, do not edit"`.

## 5. Generator `--check` symmetry

`gen_parity_goldens.py --check` diffs **all three** artifacts (JSON, sidecar,
Rust consts) against an in-memory regeneration and exits 1 on any drift — so
CI (and the nightly job) can enforce the contract with one command; a local
`--check` failure is the same "golden unusable" state the tests detect.
