# Phase 5 — C6 slow path (1 MiB row): nightly-only execution plan

Sources: `.cao-tasks/20261212-phase5/h4a-report2.md`, `tests/test_codec_parity_matrix.py`,
`plans/phase5-rust-parity-plan.md` (§2 input class C6, §2.2 note, OQ-4).

## 1. What the C6 row does today

`tests/test_codec_parity_matrix.py::test_p_c08_c6_1mib` (L436–449):

- builds a **deterministic** 1 MiB payload in-process:
  `bytes(((i * 31 + 7) & 0xFF) for i in range(1 << 20))` (`_deterministic_1mib`,
  L120–121) — no `os.urandom`, so it is reproducible on any host;
- asserts every per-surface byte layer (ruling B): zlib stream, CRC32, RS blocks,
  header/frame bytes (`_assert_rust_byte_layers`), against the live Python oracle;
- pins the framed bytes via `_require_golden_framed(goldens, "rt_c6_1mib", framed)`
  (missing golden = failure, never skip);
- round-trips the byte layer through the pure-Python codec
  (`memdio_rs._decode_bytes(memdio_rs._encode_bytes(framed)) == framed`);
- does **no signal-level comparison** at 1 MiB (§2.2: the largest signal-level case
  is 64 KiB, nightly; OQ-4: byte-layer only — an 8 GB-signal blow-up otherwise).

## 2. Expected runtime

Measured cost drivers: zlib compress/decompress of 1 MiB (≈10–30 ms), RS encode of
~1.07 MiB in ~4.7k blocks of 223 bytes (reedsolo, ≈0.5–2 s in pure Python), the
`memdio_rs._encode_bytes` round-trip of the framed ~1.07 MB payload
(≈1.14 M samples × 960-sample segments ≈ 1.1 M Python-level sine evaluations
plus a 1e9-element numpy signal — the dominant cost, ≈5–20 s), and the deterministic
payload construction (pure-Python byte loop, ≈1–2 s). Total expected wall time on a
laptop M-series core: **≈10–30 s for the whole test**; CI cell budget: **≤60 s**.
The other 15 matrix cells together run in ≈1 s (h4a-report2 measured 1.03 s for the
whole file with C6 red), so C6 dominates the module by two orders of magnitude.

## 3. Fixture size limits (hard caps)

| Item | Cap | Enforcement |
|---|---|---|
| C6 payload | exactly `1 << 20` bytes | asserted in-test (`assert len(payload) == 1 << 20`) |
| C6 signal level | **none produced** — byte layer only | by construction (no `_encode_bytes`-signal compare in C6); §2.2 |
| Largest signal-level vector | 64 KiB framed → ≈0.7 M samples | nightly only (§4) |
| Golden fixture file | `tests/parity_vectors/codec_vectors.json` must stay JSON-serializable; the 1 MiB payload is **derived, not stored** (deterministic formula), only the framed sha/bytes for `rt_c6_1mib` are pinned | H1 generator design |

## 4. Keeping C6 out of the PR gate

There is no pytest marker infrastructure today (no `markers` section in
`pyproject.toml`, no `pytest.ini`/`conftest.py` marker registration). Two-step fix,
zero test-body changes:

1. **Register the marker** (one change, in `pyproject.toml` under `[tool.pytest.ini_options]`):
   `markers = ["slow: long-running C6/64 KiB nightly rows"]` and tag the test with
   `@pytest.mark.slow` — a one-line decorator on `test_p_c08_c6_1mib` (marker only,
   assertions untouched, so the zero-tolerance guard and ruling B are unaffected).
2. **Selection commands:**

```bash
# PR gate (ci.yml, parity.yml PR legs) — deselects C6 and any other slow row:
.venv/bin/python -m pytest -q tests/ -m "not slow"

# Nightly job (scheduled workflow or nightly leg of parity.yml) — full suite:
.venv/bin/python -m pytest -q tests/          # or explicitly: -m "slow" for the C6 row alone
```

Exact single-test nightly invocation, for the evidence record:

```bash
MEMDIO_PARITY_REQUIRE=1 .venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py::test_p_c08_c6_1mib -v
```

Deselection proof for the PR gate (goes in the evidence file):

```bash
.venv/bin/python -m pytest -q tests/test_codec_parity_matrix.py -m "not slow" --collect-only -q | tail -5
# must NOT list test_p_c08_c6_1mib
```

Registered markers also silence `PytestUnknownMarkWarning`, and
`--strict-markers` (recommended in the CI invocation) fails fast if the marker is
ever misspelled:

```bash
python -m pytest -q -m "not slow" --strict-markers
```

## 5. Where each leg runs

| Leg | Command | C6 included? |
|---|---|---|
| PR gate (`ci.yml` test job) | `python -m pytest -q` → change to `python -m pytest -q -m "not slow" --strict-markers` | no |
| PR gate (`parity.yml`, H6) | per-matrix-cell pytest invocation with `-m "not slow"` | no |
| Nightly (scheduled `parity.yml` leg or `schedule:` workflow) | full suite, no `-m` filter | yes |
| Local full verification (exit criteria) | full suite | yes |
