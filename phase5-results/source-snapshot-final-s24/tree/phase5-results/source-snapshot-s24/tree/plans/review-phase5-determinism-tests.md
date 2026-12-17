# REVIEW — tests/test_codec_determinism.py (author ebfc8d8f)

Date: 2026-12-12. Read-only review against plans/phase5-parity-test-matrix.md R2/R6,
decisions.md ruling B, and the H1b locator contract (plans/phase5-locator-contract.md).

## Run result (real output)
```
$ MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_determinism.py
....                                                                     [100%]
4 passed in 0.41s
```
All four tests green: R2 ECC parity + `len==364`, R6 two-subprocess sha256, R6 bench
ordering, and the native-ECC parity extra.

## Verdict: CHANGES_REQUESTED (2 blocking; 1 non-blocking)

The core R2/R6 behaviour is correct and green, but two spec/contract deviations must be
fixed before this counts as the matrix R6 deliverable.

## Blocking item 1 — bench-ordering goldens are hardcoded, not read from goldens
`test_bench_ordering_matches_h1_goldens` asserts literal values
(`derive_seed(...) == 749717997`, `shuffle_cells(...) == ["local","agent37","mac"]`,
`codec_order(1)==["python","rust"]`, `codec_order(2)==["rust","python"]`).
Matrix P-B6 (row 13) requires comparison against the H1 golden file:
`derive_seed(gate_bytes) == goldens[bench_seed]`, `shuffle_cells(...) == goldens[bench_order]`,
`codec_order(...) == goldens[codec_order]` (§3.4). Hardcoding means a drift between this
test and `tests/parity_vectors/codec_vectors.json` (authoritative, owner `gen_parity_goldens.py`)
is silently invisible — the whole point of "== goldens[...]" is single-source-of-truth.
Fix: read `tests/parity_vectors/codec_vectors.json` and compare against its `bench_seed`/
`bench_order`/`codec_order` entries (fall back to a clear `pytest.fail` if the golden file
is absent once H1 has landed; a pre-H1 hardcoded guard is acceptable only as an explicit
interim, not the permanent assertion).

## Blocking item 2 — `_native_module()` bypasses the shared locator and uses exact `== "1"`
`_native_module()` re-implements the old `tests/test_rust_dsp_cross_language.py` locator
(`helper._find_extension()` + inline skip/fail) instead of the shared
`tests._parity_native.require_native()`. Two concrete consequences:
1. It violates the H1b locator contract (G1/G2): "H2/H3/H4 must use
   `tests._parity_native.require_native()`, not the old fixture, to inherit
   `MEMDIO_PARITY_REQUIRE` semantics."
2. Its flag check is `os.environ.get("MEMDIO_PARITY_REQUIRE") == "1"` — an exact `"1"`
   match — not the shared `_TRUTHY` vocabulary (`1/true/yes/on`). Under
   `MEMDIO_PARITY_REQUIRE=true` (or `yes`/`on`) with the extension absent, this test
   would `pytest.skip` instead of failing hard, breaking R5 red-leg semantics for those
   truthy spellings.
Fix: `from tests._parity_native import require_native` and use it (its `parity_required()`
handles the full `_TRUTHY` set). Also assert the full codec surface you need (e.g.
`hasattr(native, "ecc_encode")`) since `load_native` only guarantees `REQUIRED_ATTRS`.

## Non-blocking note 3 — determinism payload does not span C1/C2/C3 fixtures
`test_codec_fresh_processes_have_identical_sha256` hashes a single fixed payload
(`b"deterministic codec payload"`), while matrix P-B6 says "two fresh subprocesses on
**C1/C2/C3** fixtures". The determinism property is still demonstrated for one
representative input; adding the C1/C2/C3 fixtures would match the matrix exactly but is
not a correctness gap in the property itself.

## Correct as-is
- R2 input set matches P-B1 (`b""`, 1B, 223B, 224B, 300B, 1000B, seeded-rand) and asserts
  `reedsolo == handrolled == native` with `len(300B) == 364` on all three. ✓
- Two-fresh-subprocess sha256 equality is genuinely two `python -c` subprocesses. ✓
- No tolerance predicates; imports are side-effect-free (run_repeats import is gated by
  `sys.path.insert` + `noqa: E402`).
